#!/usr/bin/env python
"""Convert lecture materials (PDF, PPTX, DOCX, XLSX) in a directory tree to Markdown."""
import sys, os, pathlib, traceback

# Fix Windows console encoding for Hungarian characters
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.stderr.reconfigure(encoding='utf-8', errors='replace')

PYTHON = r"C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python"

def pdf_to_md(path):
    import pymupdf
    doc = pymupdf.open(str(path))
    parts = []
    for i, page in enumerate(doc):
        text = page.get_text("text")
        if text.strip():
            parts.append(f"<!-- Page {i+1} -->\n{text}")
    doc.close()
    return "\n\n".join(parts)

def pptx_to_md(path):
    from pptx import Presentation
    prs = Presentation(str(path))
    parts = []
    for i, slide in enumerate(prs.slides):
        texts = []
        for shape in slide.shapes:
            if shape.has_text_frame:
                for para in shape.text_frame.paragraphs:
                    t = para.text.strip()
                    if t:
                        texts.append(t)
            if shape.has_table:
                table = shape.table
                for row in table.rows:
                    row_texts = [cell.text.strip() for cell in row.cells]
                    texts.append(" | ".join(row_texts))
        if texts:
            parts.append(f"## Slide {i+1}\n\n" + "\n\n".join(texts))
    return "\n\n---\n\n".join(parts)

def ppt_to_md(path):
    # Old .ppt format - try pymupdf as fallback
    try:
        import pymupdf
        doc = pymupdf.open(str(path))
        parts = []
        for i, page in enumerate(doc):
            text = page.get_text("text")
            if text.strip():
                parts.append(f"<!-- Page {i+1} -->\n{text}")
        doc.close()
        return "\n\n".join(parts) if parts else None
    except:
        return None

def docx_to_md(path):
    from docx import Document
    doc = Document(str(path))
    parts = []
    for para in doc.paragraphs:
        t = para.text.strip()
        if not t:
            continue
        style = para.style.name.lower() if para.style else ""
        if "heading 1" in style:
            parts.append(f"# {t}")
        elif "heading 2" in style:
            parts.append(f"## {t}")
        elif "heading 3" in style:
            parts.append(f"### {t}")
        elif "title" in style:
            parts.append(f"# {t}")
        else:
            parts.append(t)
    # Also extract tables
    for table in doc.tables:
        rows = []
        for row in table.rows:
            cells = [cell.text.strip() for cell in row.cells]
            rows.append("| " + " | ".join(cells) + " |")
        if rows:
            # Add header separator after first row
            ncols = len(table.rows[0].cells) if table.rows else 1
            header_sep = "| " + " | ".join(["---"] * ncols) + " |"
            rows.insert(1, header_sep)
            parts.append("\n".join(rows))
    return "\n\n".join(parts)

def xlsx_to_md(path):
    from openpyxl import load_workbook
    wb = load_workbook(str(path), data_only=True)
    parts = []
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        rows = list(ws.iter_rows(values_only=True))
        if not rows:
            continue
        parts.append(f"## Sheet: {sheet_name}\n")
        # Find non-empty rows
        table_rows = []
        for row in rows:
            cells = [str(c) if c is not None else "" for c in row]
            if any(c for c in cells):
                table_rows.append("| " + " | ".join(cells) + " |")
        if table_rows:
            ncols = max(r.count("|") - 1 for r in table_rows) if table_rows else 1
            if len(table_rows) > 0:
                table_rows.insert(1, "| " + " | ".join(["---"] * ncols) + " |")
            parts.append("\n".join(table_rows))
    wb.close()
    return "\n\n".join(parts)

CONVERTERS = {
    ".pdf": pdf_to_md,
    ".pptx": pptx_to_md,
    ".ppt": ppt_to_md,
    ".docx": docx_to_md,
    ".xlsx": xlsx_to_md,
}

def convert_directory(src_dir, out_dir=None):
    src = pathlib.Path(src_dir)
    if out_dir is None:
        out_dir = src / "_markdown"
    else:
        out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    results = {"converted": [], "skipped": [], "failed": []}

    for root, dirs, files in os.walk(src):
        # Skip output directory and hidden dirs
        dirs[:] = [d for d in dirs if not d.startswith("_") and not d.startswith(".")]

        for fname in sorted(files):
            if fname.startswith("~$"):
                continue
            fpath = pathlib.Path(root) / fname
            ext = fpath.suffix.lower()

            if ext not in CONVERTERS:
                results["skipped"].append(str(fpath))
                continue

            # Build output filename preserving subdirectory structure
            rel = fpath.relative_to(src)
            out_name = str(rel).replace(os.sep, "_").rsplit(".", 1)[0] + ".md"
            out_path = out_dir / out_name

            try:
                text = CONVERTERS[ext](fpath)
                if text and text.strip():
                    # Add source header
                    header = f"# {fpath.stem}\n\n> Source: `{rel}`\n\n---\n\n"
                    out_path.write_text(header + text, encoding="utf-8")
                    results["converted"].append(str(rel))
                    print(f"  OK: {rel}")
                else:
                    results["skipped"].append(f"{rel} (empty/unsupported)")
                    print(f"  SKIP (empty): {rel}")
            except Exception as e:
                results["failed"].append(f"{rel}: {e}")
                print(f"  FAIL: {rel}: {e}")

    # Write summary
    summary = out_dir / "_summary.md"
    lines = [f"# Conversion Summary for {src.name}\n"]
    lines.append(f"\nConverted: {len(results['converted'])} files")
    lines.append(f"Skipped: {len(results['skipped'])} files")
    lines.append(f"Failed: {len(results['failed'])} files\n")
    if results["converted"]:
        lines.append("## Converted\n" + "\n".join(f"- {f}" for f in results["converted"]))
    if results["failed"]:
        lines.append("\n## Failed\n" + "\n".join(f"- {f}" for f in results["failed"]))
    summary.write_text("\n".join(lines), encoding="utf-8")

    return results

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python _convert.py <directory>")
        sys.exit(1)
    src = sys.argv[1]
    print(f"Converting: {src}")
    r = convert_directory(src)
    print(f"\nDone: {len(r['converted'])} converted, {len(r['skipped'])} skipped, {len(r['failed'])} failed")
