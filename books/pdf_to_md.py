"""
Extract PDF books into chapter-by-chapter markdown files.
Uses PyMuPDF (fitz) for text extraction.
Runs all 4 books in parallel using ThreadPoolExecutor.
"""
import fitz  # PyMuPDF
import re
import os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

BOOKS = [
    {
        "pdf": r"c:\precagri\books\Artificial Intelligence and Data Sciences for Precision Agriculture (Sajid Fiaz, Muhammad Azhar Nadeem etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf",
        "outdir": r"c:\precagri\books\md\AI_and_Data_Sciences_for_Precision_Agriculture",
        "short": "AI & Data Sciences for PA",
    },
    {
        "pdf": r"c:\precagri\books\Current Research on Hyperspectral and Multispectral Imaging and Their Applications in Precision Agriculture II (Jinling Zhao, Chuanjian Wang) (z-library.sk, 1lib.sk, z-lib.sk).pdf",
        "outdir": r"c:\precagri\books\md\Hyperspectral_Multispectral_Imaging_Precision_Agriculture",
        "short": "Hyperspectral & Multispectral Imaging for PA",
    },
    {
        "pdf": r"c:\precagri\books\Precision Agriculture (J. Stafford A. Werner) (z-library.sk, 1lib.sk, z-lib.sk).pdf",
        "outdir": r"c:\precagri\books\md\Precision_Agriculture_Stafford_Werner",
        "short": "Precision Agriculture (Stafford & Werner)",
    },
    {
        "pdf": r"c:\precagri\books\Precision agriculture technology for crop farming (Zhang, Qin) (z-library.sk, 1lib.sk, z-lib.sk).pdf",
        "outdir": r"c:\precagri\books\md\Precision_Agriculture_Technology_Crop_Farming",
        "short": "PA Technology for Crop Farming",
    },
]


def find_chapters_in_toc(doc):
    """Extract chapter structure from PDF table of contents (bookmarks)."""
    toc = doc.get_toc(simple=True)  # list of [level, title, page]
    if not toc:
        return None

    chapters = []
    for level, title, page in toc:
        # Keep top-level and second-level entries
        if level <= 2:
            chapters.append({
                "level": level,
                "title": title.strip(),
                "page": page - 1,  # fitz uses 0-based pages
            })
    return chapters if chapters else None


def find_chapters_by_scanning(doc):
    """Fallback: scan pages for chapter headings using font size heuristics."""
    chapters = []
    for page_num in range(min(len(doc), 30)):  # scan first 30 pages for structure
        page = doc[page_num]
        blocks = page.get_text("dict")["blocks"]
        for block in blocks:
            if "lines" not in block:
                continue
            for line in block["lines"]:
                for span in line["spans"]:
                    text = span["text"].strip()
                    size = span["size"]
                    # Look for large font chapter headings
                    if size > 14 and re.match(r"^(Chapter|CHAPTER)\s+\d+", text, re.I):
                        chapters.append({
                            "level": 1,
                            "title": text,
                            "page": page_num,
                        })
    return chapters if chapters else None


def sanitize_filename(title):
    """Make a safe filename from a chapter title."""
    # Remove all non-ASCII and problematic characters
    s = re.sub(r'[^\x20-\x7E]', '', title)
    s = re.sub(r'[<>:"/\\|?*\[\](){}]', '', s)
    s = re.sub(r'\s+', '_', s.strip())
    s = re.sub(r'_+', '_', s)
    s = s.strip('_')
    s = s[:80]  # truncate
    return s if s else "untitled"


def extract_page_text(doc, page_num):
    """Extract text from a single page with basic formatting."""
    page = doc[page_num]
    return page.get_text("text")


def process_book(book_info):
    """Process a single book: extract chapters to markdown files."""
    pdf_path = book_info["pdf"]
    outdir = Path(book_info["outdir"])
    short_name = book_info["short"]

    print(f"[START] {short_name}")

    os.makedirs(outdir, exist_ok=True)

    doc = fitz.open(pdf_path)
    total_pages = len(doc)
    print(f"  {short_name}: {total_pages} pages")

    # Try to get chapter structure from TOC
    chapters = find_chapters_in_toc(doc)

    if not chapters:
        chapters = find_chapters_by_scanning(doc)

    if not chapters:
        # Last resort: split into chunks of ~20 pages
        print(f"  {short_name}: No TOC or chapter headings found, splitting by page ranges")
        chunk_size = 20
        chapters = []
        for i in range(0, total_pages, chunk_size):
            chapters.append({
                "level": 1,
                "title": f"Pages {i+1}-{min(i+chunk_size, total_pages)}",
                "page": i,
            })

    # Build chapter ranges (each chapter runs until the next one starts)
    # First, get only level-1 entries for main chapter splits
    main_chapters = [c for c in chapters if c["level"] == 1]

    if not main_chapters:
        # If no level-1, use level-2
        main_chapters = [c for c in chapters if c["level"] == 2]

    if not main_chapters:
        main_chapters = chapters

    # Assign end pages
    for i, ch in enumerate(main_chapters):
        if i + 1 < len(main_chapters):
            ch["end_page"] = main_chapters[i + 1]["page"]
        else:
            ch["end_page"] = total_pages

    print(f"  {short_name}: {len(main_chapters)} chapters found")

    # Extract each chapter
    index_entries = []
    for i, ch in enumerate(main_chapters):
        chapter_num = i + 1
        safe_title = sanitize_filename(ch["title"])
        filename = f"Chapter_{chapter_num:02d}_{safe_title}.md"
        filepath = outdir / filename

        # Extract text for all pages in this chapter
        text_parts = []
        for pg in range(ch["page"], ch["end_page"]):
            page_text = extract_page_text(doc, pg)
            if page_text.strip():
                text_parts.append(page_text)

        full_text = "\n\n---\n\n".join(text_parts)

        # Write markdown file
        md_content = f"# {ch['title']}\n\n"
        md_content += f"*Source: {short_name}, pages {ch['page']+1}-{ch['end_page']}*\n\n"
        md_content += full_text

        filepath.write_text(md_content, encoding="utf-8")
        index_entries.append((filename, ch["title"]))

        if chapter_num % 5 == 0:
            print(f"  {short_name}: {chapter_num}/{len(main_chapters)} chapters done")

    # Write index file
    index_md = f"# {short_name}\n\n"
    index_md += f"*{total_pages} pages, {len(main_chapters)} chapters*\n\n"
    index_md += "## Table of Contents\n\n"
    for filename, title in index_entries:
        index_md += f"- [{title}]({filename})\n"

    (outdir / "index.md").write_text(index_md, encoding="utf-8")

    doc.close()
    print(f"[DONE] {short_name}: {len(main_chapters)} chapters extracted to {outdir}")
    return short_name, len(main_chapters)


def main():
    print("=" * 60)
    print("PDF to Markdown Converter - 4 books in parallel")
    print("=" * 60)

    results = {}
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = {executor.submit(process_book, book): book["short"] for book in BOOKS}
        for future in as_completed(futures):
            name = futures[future]
            try:
                short, n_chapters = future.result()
                results[short] = n_chapters
                print(f"\n>>> {short}: SUCCESS ({n_chapters} chapters)")
            except Exception as e:
                print(f"\n>>> {name}: FAILED - {e}")
                import traceback
                traceback.print_exc()
                results[name] = f"ERROR: {e}"

    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    for name, result in results.items():
        print(f"  {name}: {result}")


if __name__ == "__main__":
    main()
