#!/usr/bin/env python
"""Convert old .ppt files to markdown via PowerPoint COM automation.
1. Find all .ppt files
2. Open in PowerPoint, save as .pptx (temp)
3. Extract text from .pptx with python-pptx
4. Save as .md in the same _markdown folder as the main converter
"""
import sys, os, pathlib, time, gc

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.stderr.reconfigure(encoding='utf-8', errors='replace')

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


def convert_ppt_files(base_dirs):
    import win32com.client
    import pythoncom

    pythoncom.CoInitialize()

    # Collect all .ppt files
    ppt_files = []
    for base_dir in base_dirs:
        base = pathlib.Path(base_dir)
        if not base.exists():
            print(f"  SKIP dir not found: {base_dir}")
            continue
        for root, dirs, files in os.walk(base):
            dirs[:] = [d for d in dirs if not d.startswith("_") and not d.startswith(".")]
            for fname in sorted(files):
                if fname.startswith("~$"):
                    continue
                if fname.lower().endswith(".ppt") and not fname.lower().endswith(".pptx"):
                    ppt_files.append(pathlib.Path(root) / fname)

    if not ppt_files:
        print("No .ppt files found.")
        return

    print(f"Found {len(ppt_files)} .ppt files to convert.\n")

    # Start PowerPoint
    ppt_app = None
    try:
        ppt_app = win32com.client.Dispatch("PowerPoint.Application")
        # Don't show window to avoid interference
        # ppt_app.Visible = True  # Some versions require visible

        results = {"converted": [], "failed": [], "empty": []}
        temp_dir = pathlib.Path(os.environ.get("TEMP", "/tmp")) / "ppt_convert"
        temp_dir.mkdir(parents=True, exist_ok=True)

        for i, ppt_path in enumerate(ppt_files):
            print(f"[{i+1}/{len(ppt_files)}] {ppt_path.name} ...", end=" ", flush=True)

            # Determine output location
            # Find the base lecture dir this file belongs to
            parent_lecture_dir = None
            for base_dir in base_dirs:
                base = pathlib.Path(base_dir)
                try:
                    ppt_path.relative_to(base)
                    parent_lecture_dir = base
                    break
                except ValueError:
                    continue

            if parent_lecture_dir is None:
                print("SKIP (no parent dir)")
                continue

            out_dir = parent_lecture_dir / "_markdown"
            out_dir.mkdir(parents=True, exist_ok=True)

            rel = ppt_path.relative_to(parent_lecture_dir)
            out_name = str(rel).replace(os.sep, "_").rsplit(".", 1)[0] + ".md"
            out_path = out_dir / out_name

            # Skip if already converted
            if out_path.exists() and out_path.stat().st_size > 100:
                print("SKIP (already exists)")
                continue

            # Convert .ppt -> .pptx via COM
            temp_pptx = temp_dir / (ppt_path.stem + ".pptx")
            presentation = None
            try:
                abs_ppt = str(ppt_path.resolve())
                presentation = ppt_app.Presentations.Open(
                    abs_ppt,
                    ReadOnly=True,
                    Untitled=False,
                    WithWindow=False
                )
                abs_temp = str(temp_pptx.resolve())
                # SaveAs with format 24 = pptx
                presentation.SaveAs(abs_temp, 24)
                presentation.Close()
                presentation = None

                # Now extract text from the .pptx
                text = pptx_to_md(temp_pptx)
                if text and text.strip():
                    header = f"# {ppt_path.stem}\n\n> Source: `{rel}` (converted from .ppt)\n\n---\n\n"
                    out_path.write_text(header + text, encoding="utf-8")
                    results["converted"].append(str(rel))
                    print("OK")
                else:
                    results["empty"].append(str(rel))
                    print("EMPTY (no text)")

                # Cleanup temp
                if temp_pptx.exists():
                    temp_pptx.unlink()

            except Exception as e:
                if presentation:
                    try:
                        presentation.Close()
                    except:
                        pass
                results["failed"].append(f"{rel}: {e}")
                print(f"FAIL: {e}")
                # Cleanup temp on failure
                if temp_pptx.exists():
                    try:
                        temp_pptx.unlink()
                    except:
                        pass

    finally:
        if ppt_app:
            try:
                ppt_app.Quit()
            except:
                pass
        gc.collect()
        pythoncom.CoUninitialize()

    # Print summary
    print(f"\n{'='*60}")
    print(f"SUMMARY: {len(results['converted'])} converted, {len(results['empty'])} empty, {len(results['failed'])} failed")
    if results["converted"]:
        print(f"\nConverted:")
        for f in results["converted"]:
            print(f"  + {f}")
    if results["empty"]:
        print(f"\nEmpty (no extractable text):")
        for f in results["empty"]:
            print(f"  - {f}")
    if results["failed"]:
        print(f"\nFailed:")
        for f in results["failed"]:
            print(f"  ! {f}")

    return results


if __name__ == "__main__":
    base_dirs = [
        r"C:\precagri\lecture notes\A vízgazdálkodás műszaki alapjai",
        r"C:\precagri\lecture notes\Agricultural engineering, precision agricultural system and technologies, Precision agriculture",
        r"C:\precagri\lecture notes\Designing a sprinkler irrigation system",
        r"C:\precagri\lecture notes\Drought and excess water management and meloriation",
        r"C:\precagri\lecture notes\Drought and excess water management, melioration",
        r"C:\precagri\lecture notes\Hidroinformatika II",
        r"C:\precagri\lecture notes\Környezettechnológia",
        r"C:\precagri\lecture notes\Mezőgazdasági vízgazdálkodási tervezés és kivitelezés",
        r"C:\precagri\lecture notes\Öntözéstechnika",
        r"C:\precagri\lecture notes\Precíziós mezőgazdaság",
        r"C:\precagri\lecture notes\Precíziós vízgazdálkodás",
        r"C:\precagri\lecture notes\Remote sensing 2023.10. 03",
        r"C:\precagri\lecture notes\Vízrendezés",
    ]

    if len(sys.argv) > 1:
        base_dirs = sys.argv[1:]

    convert_ppt_files(base_dirs)
