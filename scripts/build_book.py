#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build the final book markdown from chapters_en/ (or chapters_hu/) into a single
full_book.md with YAML front matter suitable for pandoc PDF generation.

Adapted from the Hidroinformatics build_book.py for the Precision Agriculture project.

Usage:
    python build_book.py              # build from chapters_en/
    python build_book.py --lang hu    # build from chapters_hu/
"""
import os
import re
import sys
import glob
import argparse

# --- Configuration (all paths relative to project root) ---
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)

YAML_FRONT_MATTER = r"""---
title: "Precision Agriculture: A Comprehensive Guide"
author: "[Author Name — to be filled]"
date: "2026"
geometry: "a4paper,margin=2.5cm"
fontsize: 11pt
mainfont: "Times New Roman"
sansfont: "Arial"
monofont: "Courier New"
lang: {lang}
toc: true
toc-depth: 2
numbersections: true
header-includes:
  - \usepackage{{fancyhdr}}
  - \pagestyle{{fancy}}
  - \fancyhead[L]{{\small\leftmark}}
  - \fancyhead[R]{{}}
  - \fancyfoot[L]{{\small\textit{{Precision Agriculture: A Comprehensive Guide}}}}
  - \fancyfoot[R]{{\small [Author]}}
  - \fancyfoot[C]{{\thepage}}
  - \setlength{{headheight}}{{14pt}}
  - \usepackage{{float}}
  - \floatplacement{{figure}}{{H}}
  - \usepackage{{longtable}}
  - \usepackage{{booktabs}}
  - \usepackage{{tabularx}}
  - \widowpenalty=10000
  - \clubpenalty=10000
  - \brokenpenalty=10000
  - \predisplaypenalty=10000
  - \postdisplaypenalty=150
---
"""

# 20 chapters organized into logical parts
PARTS = [
    ("Part I: Foundations of Precision Agriculture", [1, 2, 3, 4]),
    ("Part II: Sensing and Data Acquisition", [5, 6, 7, 8]),
    ("Part III: Data Analysis and Decision Support", [9, 10, 11, 12]),
    ("Part IV: Variable Rate Technology and Implementation", [13, 14, 15, 16]),
    ("Part V: Integration, Economics, and Future Directions", [17, 18, 19, 20]),
]

PREFACE = "ch00_preface.md"


def read_chapter(chapter_dir, ch_num):
    """Read a chapter file, trying multiple naming patterns."""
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
                    return f.read()
        else:
            path = os.path.join(chapter_dir, pattern)
            if os.path.exists(path):
                with open(path, "r", encoding="utf-8") as f:
                    return f.read()
    return None


def fix_content(text):
    """Apply standard fixes to chapter content."""
    # Remove any duplicate YAML front matter
    text = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.DOTALL)
    # Ensure proper newlines before headings
    text = re.sub(r"([^\n])\n(#{1,4} )", r"\1\n\n\2", text)
    # Fix excessive blank lines
    text = re.sub(r"\n{4,}", "\n\n\n", text)
    return text.strip()


def count_words(text):
    """Count words in text, ignoring markdown syntax."""
    # Strip markdown images, links, code blocks
    clean = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    clean = re.sub(r"!\[.*?\]\(.*?\)", "", clean)
    clean = re.sub(r"\[([^\]]+)\]\(.*?\)", r"\1", clean)
    clean = re.sub(r"[#*_`~>|]", "", clean)
    return len(clean.split())


def build(lang="en"):
    """Assemble the full book from chapter files."""
    chapter_dir = os.path.join(PROJECT_DIR, f"chapters_{lang}")
    output_file = os.path.join(PROJECT_DIR, f"full_book_{lang}.md")

    if not os.path.isdir(chapter_dir):
        print(f"ERROR: Chapter directory not found: {chapter_dir}")
        print(f"Create it and add chapter files (ch01.md, ch02.md, ...)")
        sys.exit(1)

    print(f"Building book from: {chapter_dir}")
    print(f"{'=' * 60}")

    parts_content = []
    total_words = 0
    missing = []
    chapter_stats = []

    # Add preface if it exists
    preface_path = os.path.join(chapter_dir, PREFACE)
    if os.path.exists(preface_path):
        with open(preface_path, "r", encoding="utf-8") as f:
            preface_text = fix_content(f.read())
        words = count_words(preface_text)
        total_words += words
        parts_content.append(f"\n\\newpage\n\n{preface_text}\n\n")
        print(f"  Preface:   {words:>7,} words")
    else:
        print("  Preface:   MISSING (optional)")

    # Process each part and its chapters
    for part_title, chapter_nums in PARTS:
        part_md = f"\n\\newpage\n\n# {part_title}\n\n"

        for ch_num in chapter_nums:
            text = read_chapter(chapter_dir, ch_num)
            if text is None:
                missing.append(ch_num)
                part_md += (
                    f"\n\\newpage\n\n## Chapter {ch_num}: [TO BE WRITTEN]\n\n"
                )
                chapter_stats.append((ch_num, 0, "MISSING"))
                print(f"  Ch {ch_num:2d}:     {'MISSING':>7}")
                continue

            text = fix_content(text)
            words = count_words(text)
            total_words += words
            part_md += f"\n\\newpage\n\n{text}\n\n"
            chapter_stats.append((ch_num, words, "OK"))
            print(f"  Ch {ch_num:2d}:     {words:>7,} words")

        parts_content.append(part_md)

    # Assemble the full book
    yaml = YAML_FRONT_MATTER.format(lang=lang)
    full = yaml + "\n".join(parts_content)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(full)

    # Print summary
    print(f"\n{'=' * 60}")
    print(f"Output:         {output_file}")
    print(f"Total words:    {total_words:,}")
    print(f"Chapters found: {20 - len(missing)}/20")
    if missing:
        print(f"Missing:        {missing}")
    else:
        print("All 20 chapters present!")
    print(f"{'=' * 60}")

    # Word count breakdown
    print(f"\nWord count per chapter:")
    print(f"{'Ch':>4}  {'Words':>8}  {'Status'}")
    print(f"{'-' * 4}  {'-' * 8}  {'-' * 7}")
    for ch_num, words, status in chapter_stats:
        if status == "OK":
            print(f"{ch_num:4d}  {words:>8,}  {status}")
        else:
            print(f"{ch_num:4d}  {'---':>8}  {status}")

    # Build PDF if pandoc is available
    build_pdf(output_file)


def build_pdf(md_file):
    """Attempt to build PDF using pandoc + xelatex."""
    try:
        import shutil

        if shutil.which("pandoc"):
            pdf_file = md_file.replace(".md", ".pdf")
            print(f"\nBuilding PDF with pandoc...")
            cmd = (
                f'pandoc "{md_file}" -o "{pdf_file}" '
                f"--pdf-engine=xelatex "
                f"--resource-path={os.path.dirname(md_file)} "
                f"2>&1"
            )
            os.system(cmd)
            if os.path.exists(pdf_file):
                size_mb = os.path.getsize(pdf_file) / 1024 / 1024
                print(f"PDF created: {pdf_file} ({size_mb:.1f} MB)")
            else:
                print("PDF generation failed. Check pandoc/xelatex output above.")
        else:
            print("\nNote: pandoc not found. Install pandoc + xelatex for PDF generation.")
            print("  Command to build manually:")
            print(f'  pandoc "{md_file}" -o "{md_file.replace(".md", ".pdf")}" --pdf-engine=xelatex')
    except Exception as e:
        print(f"\nPDF build skipped: {e}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build Precision Agriculture book")
    parser.add_argument(
        "--lang",
        choices=["en", "hu"],
        default="en",
        help="Language: en (English, default) or hu (Hungarian)",
    )
    args = parser.parse_args()
    build(lang=args.lang)
