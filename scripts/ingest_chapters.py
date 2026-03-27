#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RAG ingestion pipeline for the Precision Agriculture e-book.

Reads chapter markdown files, chunks them by section, generates embeddings,
and stores everything in a ChromaDB vector database for retrieval-augmented
generation (RAG) in the precagri-tutor chatbot.

Works for both English (chapters_en/) and Hungarian (chapters_hu/) content.

Requirements:
    pip install chromadb sentence-transformers

Usage:
    python ingest_chapters.py                   # ingest English chapters
    python ingest_chapters.py --lang hu         # ingest Hungarian chapters
    python ingest_chapters.py --lang en --reset # wipe and re-ingest
"""
import os
import re
import sys
import json
import hashlib
import argparse
import glob
from pathlib import Path

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)

# Default embedding model — multilingual model works for both EN and HU
DEFAULT_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
MULTILINGUAL_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

# Chunking parameters
MAX_CHUNK_TOKENS = 512  # approximate token limit per chunk
CHUNK_OVERLAP_SENTENCES = 2  # sentence overlap between chunks
MIN_CHUNK_LENGTH = 50  # minimum characters for a valid chunk


def read_chapter(chapter_dir, ch_num):
    """Read a chapter file using multiple naming patterns."""
    patterns = [
        f"ch{ch_num:02d}.md",
        f"ch{ch_num:02d}_*.md",
        f"chapter{ch_num:02d}.md",
        f"chapter{ch_num:02d}_*.md",
    ]
    for pattern in patterns:
        if "*" in pattern:
            matches = glob.glob(os.path.join(chapter_dir, pattern))
            if matches:
                matches.sort()
                with open(matches[0], "r", encoding="utf-8") as f:
                    return f.read(), matches[0]
        else:
            path = os.path.join(chapter_dir, pattern)
            if os.path.exists(path):
                with open(path, "r", encoding="utf-8") as f:
                    return f.read(), path
    return None, None


def clean_markdown(text):
    """Remove markdown formatting artifacts for better embedding."""
    # Remove code blocks
    text = re.sub(r"```.*?```", "[code block]", text, flags=re.DOTALL)
    # Remove images
    text = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"[Figure: \1]", text)
    # Simplify links
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    # Remove HTML tags
    text = re.sub(r"<[^>]+>", "", text)
    # Remove excessive formatting
    text = re.sub(r"[*_]{2,}", "", text)
    # Collapse whitespace
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def extract_sections(md_text):
    """Split markdown into sections based on headings."""
    sections = []
    current_heading = ""
    current_level = 0
    current_lines = []

    for line in md_text.split("\n"):
        heading_match = re.match(r"^(#{1,4})\s+(.+)", line)
        if heading_match:
            # Save previous section
            if current_lines:
                content = "\n".join(current_lines).strip()
                if len(content) >= MIN_CHUNK_LENGTH:
                    sections.append({
                        "heading": current_heading,
                        "level": current_level,
                        "content": content,
                    })
            current_level = len(heading_match.group(1))
            current_heading = heading_match.group(2).strip()
            current_lines = []
        else:
            current_lines.append(line)

    # Don't forget the last section
    if current_lines:
        content = "\n".join(current_lines).strip()
        if len(content) >= MIN_CHUNK_LENGTH:
            sections.append({
                "heading": current_heading,
                "level": current_level,
                "content": content,
            })

    return sections


def split_into_sentences(text):
    """Split text into sentences."""
    # Simple sentence splitter that handles abbreviations reasonably
    sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z])", text)
    return [s.strip() for s in sentences if s.strip()]


def chunk_section(section, max_tokens=MAX_CHUNK_TOKENS):
    """Split a section into chunks of approximately max_tokens tokens."""
    text = clean_markdown(section["content"])
    sentences = split_into_sentences(text)

    if not sentences:
        return []

    chunks = []
    current_chunk_sentences = []
    current_token_count = 0

    for sentence in sentences:
        # Approximate token count (words * 1.3 is a rough estimate)
        sentence_tokens = int(len(sentence.split()) * 1.3)

        if current_token_count + sentence_tokens > max_tokens and current_chunk_sentences:
            # Save current chunk
            chunk_text = " ".join(current_chunk_sentences)
            chunks.append(chunk_text)

            # Start new chunk with overlap
            overlap = current_chunk_sentences[-CHUNK_OVERLAP_SENTENCES:]
            current_chunk_sentences = overlap
            current_token_count = sum(
                int(len(s.split()) * 1.3) for s in overlap
            )

        current_chunk_sentences.append(sentence)
        current_token_count += sentence_tokens

    # Don't forget the last chunk
    if current_chunk_sentences:
        chunk_text = " ".join(current_chunk_sentences)
        if len(chunk_text) >= MIN_CHUNK_LENGTH:
            chunks.append(chunk_text)

    return chunks


def make_chunk_id(ch_num, section_idx, chunk_idx, lang):
    """Create a deterministic ID for a chunk."""
    key = f"{lang}_ch{ch_num:02d}_s{section_idx:03d}_c{chunk_idx:03d}"
    return key


def process_chapter(chapter_dir, ch_num, lang, max_tokens=MAX_CHUNK_TOKENS):
    """Process a single chapter into chunks with metadata."""
    md_text, filepath = read_chapter(chapter_dir, ch_num)
    if md_text is None:
        return []

    sections = extract_sections(md_text)
    all_chunks = []

    for s_idx, section in enumerate(sections):
        chunks = chunk_section(section, max_tokens=max_tokens)
        for c_idx, chunk_text in enumerate(chunks):
            chunk_id = make_chunk_id(ch_num, s_idx, c_idx, lang)
            content_hash = hashlib.md5(chunk_text.encode()).hexdigest()[:8]

            all_chunks.append({
                "id": chunk_id,
                "text": chunk_text,
                "metadata": {
                    "chapter": ch_num,
                    "section": section["heading"],
                    "section_level": section["level"],
                    "language": lang,
                    "source_file": os.path.basename(filepath) if filepath else "",
                    "content_hash": content_hash,
                    "chunk_index": c_idx,
                    "char_count": len(chunk_text),
                    "word_count": len(chunk_text.split()),
                },
            })

    return all_chunks


def ingest_to_chromadb(all_chunks, collection_name, db_path, model_name):
    """Embed chunks and store in ChromaDB."""
    try:
        import chromadb
        from chromadb.config import Settings
    except ImportError:
        print("ERROR: chromadb not installed. Run: pip install chromadb")
        sys.exit(1)

    try:
        from sentence_transformers import SentenceTransformer
    except ImportError:
        print("ERROR: sentence-transformers not installed. Run: pip install sentence-transformers")
        sys.exit(1)

    print(f"\nLoading embedding model: {model_name}")
    model = SentenceTransformer(model_name)

    print(f"Connecting to ChromaDB at: {db_path}")
    client = chromadb.PersistentClient(path=db_path)

    # Get or create collection
    collection = client.get_or_create_collection(
        name=collection_name,
        metadata={"description": f"Precision Agriculture e-book chunks ({collection_name})"},
    )

    # Check existing documents
    existing_count = collection.count()
    print(f"Collection '{collection_name}': {existing_count} existing documents")

    # Prepare batches (ChromaDB has batch size limits)
    batch_size = 100
    total = len(all_chunks)

    ids = [c["id"] for c in all_chunks]
    texts = [c["text"] for c in all_chunks]
    metadatas = [c["metadata"] for c in all_chunks]

    print(f"Embedding {total} chunks...")
    embeddings = model.encode(texts, show_progress_bar=True, batch_size=32)
    embeddings_list = [emb.tolist() for emb in embeddings]

    print(f"Upserting {total} chunks into ChromaDB...")
    for i in range(0, total, batch_size):
        end = min(i + batch_size, total)
        collection.upsert(
            ids=ids[i:end],
            documents=texts[i:end],
            embeddings=embeddings_list[i:end],
            metadatas=metadatas[i:end],
        )
        print(f"  Upserted {end}/{total}")

    final_count = collection.count()
    print(f"Collection '{collection_name}' now has {final_count} documents")

    return final_count


def export_chunks_json(all_chunks, output_path):
    """Export chunks to a JSON file (useful for debugging or alternative backends)."""
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(all_chunks, f, ensure_ascii=False, indent=2)
    print(f"Exported {len(all_chunks)} chunks to {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Ingest PA chapters into ChromaDB for RAG"
    )
    parser.add_argument(
        "--lang",
        choices=["en", "hu"],
        default="en",
        help="Language to ingest (default: en)",
    )
    parser.add_argument(
        "--chapters",
        nargs="+",
        type=int,
        default=list(range(1, 21)),
        help="Chapter numbers to ingest (default: 1-20)",
    )
    parser.add_argument(
        "--db-path",
        default=None,
        help="ChromaDB storage path (default: precagri-tutor/data/chromadb)",
    )
    parser.add_argument(
        "--collection",
        default=None,
        help="Collection name (default: precagri_en or precagri_hu)",
    )
    parser.add_argument(
        "--model",
        default=None,
        help="Sentence-transformer model name (auto-selected based on language)",
    )
    parser.add_argument(
        "--reset",
        action="store_true",
        help="Delete existing collection before ingesting",
    )
    parser.add_argument(
        "--export-json",
        action="store_true",
        help="Also export chunks as JSON (no ChromaDB needed)",
    )
    parser.add_argument(
        "--json-only",
        action="store_true",
        help="Only export JSON, skip ChromaDB ingestion",
    )
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=MAX_CHUNK_TOKENS,
        help=f"Max tokens per chunk (default: {MAX_CHUNK_TOKENS})",
    )
    args = parser.parse_args()

    # Set defaults based on language
    chapter_dir = os.path.join(PROJECT_DIR, f"chapters_{args.lang}")
    collection_name = args.collection or f"precagri_{args.lang}"
    db_path = args.db_path or os.path.join(
        PROJECT_DIR, "precagri-tutor", "data", "chromadb"
    )

    # Choose model: multilingual for Hungarian, standard for English
    if args.model:
        model_name = args.model
    elif args.lang == "hu":
        model_name = MULTILINGUAL_MODEL
    else:
        model_name = DEFAULT_MODEL

    if not os.path.isdir(chapter_dir):
        print(f"ERROR: Chapter directory not found: {chapter_dir}")
        sys.exit(1)

    print(f"Precision Agriculture RAG Ingestion Pipeline")
    print(f"{'=' * 60}")
    print(f"Language:    {args.lang}")
    print(f"Source:      {chapter_dir}")
    print(f"Chapters:    {args.chapters}")
    print(f"Collection:  {collection_name}")
    print(f"DB path:     {db_path}")
    print(f"Model:       {model_name}")
    print(f"Max tokens:  {args.max_tokens}")
    print(f"{'=' * 60}")

    # Update chunking parameter
    chunk_tokens = args.max_tokens

    # Process all chapters
    all_chunks = []
    for ch_num in args.chapters:
        chunks = process_chapter(chapter_dir, ch_num, args.lang, max_tokens=chunk_tokens)
        if chunks:
            print(f"  Ch {ch_num:2d}: {len(chunks):4d} chunks")
            all_chunks.extend(chunks)
        else:
            print(f"  Ch {ch_num:2d}: SKIPPED (not found)")

    print(f"\nTotal chunks: {len(all_chunks)}")

    if not all_chunks:
        print("No chunks generated. Check that chapter files exist.")
        sys.exit(1)

    # Export JSON if requested
    if args.export_json or args.json_only:
        json_path = os.path.join(
            PROJECT_DIR,
            "precagri-tutor",
            "data",
            f"chunks_{args.lang}.json",
        )
        os.makedirs(os.path.dirname(json_path), exist_ok=True)
        export_chunks_json(all_chunks, json_path)

    if args.json_only:
        print("\nJSON-only mode: skipping ChromaDB ingestion.")
        return

    # Reset collection if requested
    if args.reset:
        try:
            import chromadb

            client = chromadb.PersistentClient(path=db_path)
            try:
                client.delete_collection(collection_name)
                print(f"Deleted existing collection: {collection_name}")
            except Exception:
                pass
        except ImportError:
            pass

    # Ingest into ChromaDB
    os.makedirs(db_path, exist_ok=True)
    final_count = ingest_to_chromadb(all_chunks, collection_name, db_path, model_name)

    print(f"\n{'=' * 60}")
    print(f"Ingestion complete!")
    print(f"Collection: {collection_name}")
    print(f"Documents:  {final_count}")
    print(f"DB path:    {db_path}")
    print(f"{'=' * 60}")


if __name__ == "__main__":
    main()
