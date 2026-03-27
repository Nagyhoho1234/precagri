#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Question bank generator for the Precision Agriculture e-book.

Reads chapter markdown files and generates quiz questions in three formats:
  - MCQ (multiple choice, 4 options)
  - True/False
  - Fill-in-the-blank

Output: one JSON file per chapter in the question bank directory.

Adapted from the Hidroinformatics gen_questions.py approach.

Usage:
    python generate_questions.py                     # generate for all chapters
    python generate_questions.py --chapters 1 5 10   # specific chapters only
    python generate_questions.py --lang hu            # from Hungarian chapters
    python generate_questions.py --llm                # use LLM for generation
"""
import json
import os
import re
import sys
import argparse
import random
from pathlib import Path

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)

# Chapter titles for the 20-chapter PA book
CHAPTER_TITLES = {
    1: "Introduction to Precision Agriculture",
    2: "History and Evolution of Precision Agriculture",
    3: "Principles of Spatial Variability",
    4: "Coordinate Systems and GIS Fundamentals",
    5: "Global Navigation Satellite Systems (GNSS)",
    6: "Remote Sensing for Agriculture",
    7: "Proximal Soil Sensing",
    8: "UAVs and Aerial Imaging",
    9: "Yield Mapping and Analysis",
    10: "Soil Sampling and Nutrient Management",
    11: "Geostatistics and Spatial Interpolation",
    12: "Management Zone Delineation",
    13: "Variable Rate Technology",
    14: "Precision Irrigation",
    15: "Precision Crop Protection",
    16: "Precision Seeding and Tillage",
    17: "ISOBUS and Farm Machinery Standards",
    18: "Farm Management Information Systems",
    19: "Economics of Precision Agriculture",
    20: "Future Directions: AI, Robotics, and Digital Twins",
}


def read_chapter(chapter_dir, ch_num):
    """Read a chapter file using multiple naming patterns."""
    import glob as globmod

    patterns = [
        f"ch{ch_num:02d}.md",
        f"ch{ch_num:02d}_*.md",
        f"chapter{ch_num:02d}.md",
        f"chapter{ch_num:02d}_*.md",
    ]
    for pattern in patterns:
        if "*" in pattern:
            matches = globmod.glob(os.path.join(chapter_dir, pattern))
            if matches:
                matches.sort()
                with open(matches[0], "r", encoding="utf-8") as f:
                    return f.read()
        else:
            path = os.path.join(chapter_dir, pattern)
            if os.path.exists(path):
                with open(path, "r", encoding="utf-8") as f:
                    return f.read()
    return None


def extract_sections(md_text):
    """Extract sections with their headings and content from markdown."""
    sections = []
    current_heading = "Introduction"
    current_content = []

    for line in md_text.split("\n"):
        heading_match = re.match(r"^(#{1,3})\s+(.+)", line)
        if heading_match:
            if current_content:
                sections.append({
                    "heading": current_heading,
                    "content": "\n".join(current_content).strip(),
                })
            current_heading = heading_match.group(2).strip()
            current_content = []
        else:
            current_content.append(line)

    if current_content:
        sections.append({
            "heading": current_heading,
            "content": "\n".join(current_content).strip(),
        })

    return sections


def extract_key_facts(text):
    """Extract sentences that contain numbers, definitions, or key facts."""
    sentences = re.split(r"(?<=[.!?])\s+", text)
    facts = []
    for s in sentences:
        s = s.strip()
        if len(s) < 20 or len(s) > 300:
            continue
        # Skip markdown artifacts
        if s.startswith(("![", "[", "|", "```", "---", ">")):
            continue
        # Prefer sentences with numbers, percentages, or definition patterns
        has_number = bool(re.search(r"\d+", s))
        has_definition = bool(
            re.search(r"\b(is defined as|refers to|is the|means|known as)\b", s, re.I)
        )
        has_keyword = bool(
            re.search(
                r"\b(important|key|critical|essential|primary|main|"
                r"advantage|disadvantage|benefit|limitation)\b",
                s, re.I,
            )
        )
        if has_number or has_definition or has_keyword:
            facts.append(s)
    return facts


def generate_mcq_from_fact(fact, section_heading, ch_num):
    """Generate an MCQ question from a factual sentence. Returns dict or None."""
    # Try to find a number in the fact for a numeric MCQ
    num_match = re.search(r"(\d+(?:[.,]\d+)?)\s*(%|percent|km|m|cm|mm|ha|kg|t|°)", fact)
    if num_match:
        number = num_match.group(1)
        unit = num_match.group(2)
        # Create a fill-the-number question
        question_text = fact.replace(num_match.group(0), f"_______ {unit}")
        question_text = re.sub(r"^[A-Z]", lambda m: m.group(0), question_text)

        # Generate plausible wrong answers
        try:
            val = float(number.replace(",", ""))
            distractors = []
            for mult in [0.5, 1.5, 2.0, 3.0, 0.25, 0.75]:
                d = val * mult
                if d != val and d > 0:
                    distractors.append(d)
            random.shuffle(distractors)
            distractors = distractors[:3]

            options_raw = [val] + distractors
            random.shuffle(options_raw)

            # Format options
            fmt = ".0f" if val == int(val) else ".1f"
            options = [
                f"{chr(65+i)}) {v:{fmt}} {unit}"
                for i, v in enumerate(options_raw)
            ]
            correct_letter = chr(65 + options_raw.index(val))

            return {
                "type": "mcq",
                "question": f"According to Chapter {ch_num} ({section_heading}): {question_text}",
                "options": options,
                "correct": correct_letter,
                "explanation": fact,
            }
        except (ValueError, ZeroDivisionError):
            pass

    return None


def generate_true_false_from_fact(fact, section_heading, ch_num):
    """Generate a True/False question from a factual sentence."""
    return {
        "type": "true_false",
        "question": fact,
        "correct": True,
        "explanation": f"This statement is directly from Chapter {ch_num}, section '{section_heading}'.",
    }


def generate_fill_blank_from_fact(fact, section_heading, ch_num):
    """Generate a fill-in-the-blank question from a factual sentence."""
    # Try to blank out a technical term
    # Find capitalized multi-word terms or single technical words
    term_match = re.search(
        r"\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)+)\b", fact
    )
    if not term_match:
        # Try single important word (longer words are more likely to be technical)
        words = fact.split()
        candidates = [
            w for w in words
            if len(w) > 6
            and w[0].isupper()
            and not w.startswith(("The", "This", "That", "These", "When", "Where"))
        ]
        if candidates:
            term_match = re.search(re.escape(candidates[0]), fact)

    if not term_match:
        return None

    answer = term_match.group(0)
    question_text = fact.replace(answer, "___", 1)

    return {
        "type": "fill_blank",
        "question": question_text,
        "correct": answer,
        "explanation": fact,
    }


def generate_questions_for_chapter(md_text, ch_num, target_per_type=10):
    """Generate questions from a chapter's markdown content."""
    sections = extract_sections(md_text)
    all_facts = []

    for section in sections:
        facts = extract_key_facts(section["content"])
        for f in facts:
            all_facts.append((f, section["heading"]))

    if not all_facts:
        print(f"    WARNING: No extractable facts found in chapter {ch_num}")
        return []

    questions = []
    used_facts = set()

    # Generate MCQs
    random.shuffle(all_facts)
    mcq_count = 0
    for fact, heading in all_facts:
        if mcq_count >= target_per_type:
            break
        if fact in used_facts:
            continue
        q = generate_mcq_from_fact(fact, heading, ch_num)
        if q:
            questions.append(q)
            used_facts.add(fact)
            mcq_count += 1

    # Generate True/False
    random.shuffle(all_facts)
    tf_count = 0
    for fact, heading in all_facts:
        if tf_count >= target_per_type:
            break
        if fact in used_facts:
            continue
        q = generate_true_false_from_fact(fact, heading, ch_num)
        questions.append(q)
        used_facts.add(fact)
        tf_count += 1

    # Generate Fill-in-the-blank
    random.shuffle(all_facts)
    fb_count = 0
    for fact, heading in all_facts:
        if fb_count >= target_per_type:
            break
        if fact in used_facts:
            continue
        q = generate_fill_blank_from_fact(fact, heading, ch_num)
        if q:
            questions.append(q)
            used_facts.add(fact)
            fb_count += 1

    return questions


def generate_with_llm(md_text, ch_num, ch_title):
    """
    Generate questions using an LLM via subprocess call.
    Falls back to rule-based generation if LLM is not available.
    """
    prompt = f"""You are a university-level quiz question generator for a Precision Agriculture textbook.

Given the following chapter content from Chapter {ch_num}: "{ch_title}", generate exactly:
- 15 multiple choice questions (type: "mcq") with 4 options (A-D), correct answer letter, and explanation
- 10 true/false questions (type: "true_false") with correct boolean and explanation
- 10 fill-in-the-blank questions (type: "fill_blank") with correct answer and explanation

Output valid JSON array. Each question object must have these fields:
- mcq: {{"type":"mcq","question":"...","options":["A) ...","B) ...","C) ...","D) ..."],"correct":"A","explanation":"..."}}
- true_false: {{"type":"true_false","question":"...","correct":true,"explanation":"..."}}
- fill_blank: {{"type":"fill_blank","question":"... ___ ...","correct":"answer","explanation":"..."}}

Focus on key concepts, practical applications, and technical details.
Questions should test understanding, not just memorization.

CHAPTER CONTENT (first 8000 chars):
{md_text[:8000]}

OUTPUT (JSON array only, no markdown fences):"""

    # Try Claude CLI
    try:
        import subprocess

        result = subprocess.run(
            ["claude", "-p", prompt],
            capture_output=True,
            text=True,
            timeout=120,
        )
        if result.returncode == 0 and result.stdout.strip():
            # Parse JSON from output
            output = result.stdout.strip()
            # Remove markdown fences if present
            output = re.sub(r"^```json?\s*\n?", "", output)
            output = re.sub(r"\n?```\s*$", "", output)
            questions = json.loads(output)
            if isinstance(questions, list) and len(questions) > 0:
                return questions
    except (FileNotFoundError, subprocess.TimeoutExpired, json.JSONDecodeError) as e:
        print(f"    LLM generation failed: {e}")

    # Fallback to rule-based
    print(f"    Falling back to rule-based generation for ch{ch_num:02d}")
    return generate_questions_for_chapter(md_text, ch_num)


def main():
    parser = argparse.ArgumentParser(
        description="Generate quiz questions for Precision Agriculture chapters"
    )
    parser.add_argument(
        "--chapters",
        nargs="+",
        type=int,
        default=list(range(1, 21)),
        help="Chapter numbers (default: 1-20)",
    )
    parser.add_argument(
        "--lang",
        choices=["en", "hu"],
        default="en",
        help="Source language (default: en)",
    )
    parser.add_argument(
        "--output-dir",
        default=None,
        help="Output directory (default: precagri-tutor/data/qbank_parts[_hu])",
    )
    parser.add_argument(
        "--llm",
        action="store_true",
        help="Use LLM (Claude CLI) for question generation",
    )
    parser.add_argument(
        "--target",
        type=int,
        default=10,
        help="Target questions per type per chapter (default: 10)",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed for reproducibility (default: 42)",
    )
    args = parser.parse_args()

    random.seed(args.seed)

    chapter_dir = os.path.join(PROJECT_DIR, f"chapters_{args.lang}")
    if args.output_dir:
        output_dir = args.output_dir
    else:
        suffix = "_hu" if args.lang == "hu" else ""
        output_dir = os.path.join(
            PROJECT_DIR, "precagri-tutor", "data", f"qbank_parts{suffix}"
        )

    os.makedirs(output_dir, exist_ok=True)

    if not os.path.isdir(chapter_dir):
        print(f"ERROR: Chapter directory not found: {chapter_dir}")
        sys.exit(1)

    print(f"Source:  {chapter_dir}")
    print(f"Output:  {output_dir}")
    print(f"Method:  {'LLM-assisted' if args.llm else 'Rule-based extraction'}")
    print(f"Target:  {args.target} questions per type per chapter")
    print(f"{'=' * 60}")

    total_questions = 0
    summary = []

    for ch_num in args.chapters:
        title = CHAPTER_TITLES.get(ch_num, f"Chapter {ch_num}")
        md_text = read_chapter(chapter_dir, ch_num)

        if md_text is None:
            print(f"\n  Ch {ch_num:2d}: SKIPPED (no source file found)")
            summary.append((ch_num, title, 0, 0, 0))
            continue

        print(f"\n  Ch {ch_num:2d}: {title}")

        if args.llm:
            questions = generate_with_llm(md_text, ch_num, title)
        else:
            questions = generate_questions_for_chapter(
                md_text, ch_num, target_per_type=args.target
            )

        # Count by type
        mcq = sum(1 for q in questions if q["type"] == "mcq")
        tf = sum(1 for q in questions if q["type"] == "true_false")
        fb = sum(1 for q in questions if q["type"] == "fill_blank")

        # Save
        outfile = os.path.join(output_dir, f"ch{ch_num:02d}.json")
        with open(outfile, "w", encoding="utf-8") as f:
            json.dump(questions, f, ensure_ascii=False, indent=2)

        total = len(questions)
        total_questions += total
        summary.append((ch_num, title, mcq, tf, fb))
        print(f"         {mcq} MCQ, {tf} T/F, {fb} fill-blank = {total} total -> {outfile}")

    # Print summary
    print(f"\n{'=' * 60}")
    print(f"SUMMARY")
    print(f"{'=' * 60}")
    print(f"{'Ch':>4}  {'MCQ':>5}  {'T/F':>5}  {'Fill':>5}  {'Total':>6}  Title")
    print(f"{'-'*4}  {'-'*5}  {'-'*5}  {'-'*5}  {'-'*6}  {'-'*30}")
    grand_mcq = grand_tf = grand_fb = 0
    for ch_num, title, mcq, tf, fb in summary:
        total = mcq + tf + fb
        grand_mcq += mcq
        grand_tf += tf
        grand_fb += fb
        status = f"{mcq:5d}  {tf:5d}  {fb:5d}  {total:6d}" if total > 0 else "  ---    ---    ---     ---"
        print(f"{ch_num:4d}  {status}  {title[:40]}")

    print(f"{'-'*4}  {'-'*5}  {'-'*5}  {'-'*5}  {'-'*6}")
    print(f"{'SUM':>4}  {grand_mcq:5d}  {grand_tf:5d}  {grand_fb:5d}  {total_questions:6d}")
    print(f"\nAll question banks saved to: {output_dir}")


if __name__ == "__main__":
    main()
