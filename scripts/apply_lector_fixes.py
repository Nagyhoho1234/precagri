"""
Apply lector fixes from JSONL files to both English and Hungarian chapters.
Reads lector_fixes/chNN_fixes.jsonl, applies fixes to chapters_en/ and chapters_hu/.

Usage:
    python apply_lector_fixes.py [--dry-run] [--chapter N] [--min-severity medium]
"""
import json, sys, os, glob, argparse

sys.stdout.reconfigure(encoding='utf-8')
os.chdir(r'C:\precagri')

SEVERITY_ORDER = {'critical': 0, 'high': 1, 'medium': 2, 'low': 3}

def parse_args():
    p = argparse.ArgumentParser(description='Apply lector fixes')
    p.add_argument('--dry-run', action='store_true', help='Show fixes without applying')
    p.add_argument('--chapter', type=int, help='Only process this chapter number')
    p.add_argument('--min-severity', default='medium', choices=['critical', 'high', 'medium', 'low'],
                   help='Minimum severity to apply (default: medium)')
    p.add_argument('--lang', choices=['en', 'hu', 'both'], default='both',
                   help='Which language fixes to apply')
    return p.parse_args()

def load_fixes(jsonl_path):
    """Load fixes from JSONL file (one JSON object per line)."""
    fixes = []
    with open(jsonl_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                data = json.loads(line)
                fixes.extend(data.get('fixes', []))
            except json.JSONDecodeError:
                continue
    return fixes

def apply_fixes(text, fixes, dry_run=False):
    """Apply string replacements, return (new_text, applied_count, skipped_count)."""
    applied = 0
    skipped = 0
    for fix in fixes:
        orig = fix.get('original', '')
        sugg = fix.get('suggested', '')
        if not orig or not sugg or orig == sugg:
            skipped += 1
            continue
        if orig in text:
            if dry_run:
                sev = fix.get('severity', '?')
                cat = fix.get('category', '?')
                print(f"  [{sev}] {cat}: \"{orig[:60]}...\" → \"{sugg[:60]}...\"")
                print(f"    Reason: {fix.get('reason', 'N/A')}")
                applied += 1
            else:
                text = text.replace(orig, sugg, 1)
                applied += 1
        else:
            skipped += 1
    return text, applied, skipped

def main():
    args = parse_args()
    min_sev = SEVERITY_ORDER[args.min_severity]

    if args.chapter:
        fix_files = [f'lector_fixes/ch{args.chapter:02d}_fixes.jsonl']
    else:
        fix_files = sorted(glob.glob('lector_fixes/ch*_fixes.jsonl'))

    if not fix_files:
        print("No fix files found in lector_fixes/")
        return

    total_en_applied = 0
    total_hu_applied = 0
    total_en_skipped = 0
    total_hu_skipped = 0

    for fix_file in fix_files:
        if not os.path.exists(fix_file):
            continue

        chf = os.path.basename(fix_file).replace('_fixes.jsonl', '')
        all_fixes = load_fixes(fix_file)

        if not all_fixes:
            continue

        # Filter by severity
        all_fixes = [f for f in all_fixes if SEVERITY_ORDER.get(f.get('severity', 'low'), 3) <= min_sev]

        # Split by language
        en_fixes = [f for f in all_fixes if f.get('language') == 'en']
        hu_fixes = [f for f in all_fixes if f.get('language') == 'hu']

        print(f"\n=== {chf} === ({len(en_fixes)} EN fixes, {len(hu_fixes)} HU fixes)")

        # Apply English fixes
        if en_fixes and args.lang in ('en', 'both'):
            en_path = f'chapters_en/{chf}.md'
            if os.path.exists(en_path):
                with open(en_path, 'r', encoding='utf-8') as f:
                    en_text = f.read()
                print(f"  English ({len(en_fixes)} fixes):")
                en_text, en_applied, en_skipped = apply_fixes(en_text, en_fixes, args.dry_run)
                if not args.dry_run:
                    with open(en_path, 'w', encoding='utf-8') as f:
                        f.write(en_text)
                total_en_applied += en_applied
                total_en_skipped += en_skipped
                print(f"  → {en_applied} applied, {en_skipped} skipped (not found)")

        # Apply Hungarian fixes
        if hu_fixes and args.lang in ('hu', 'both'):
            hu_path = f'chapters_hu/{chf}.md'
            if os.path.exists(hu_path):
                with open(hu_path, 'r', encoding='utf-8') as f:
                    hu_text = f.read()
                print(f"  Hungarian ({len(hu_fixes)} fixes):")
                hu_text, hu_applied, hu_skipped = apply_fixes(hu_text, hu_fixes, args.dry_run)
                if not args.dry_run:
                    with open(hu_path, 'w', encoding='utf-8') as f:
                        f.write(hu_text)
                total_hu_applied += hu_applied
                total_hu_skipped += hu_skipped
                print(f"  → {hu_applied} applied, {hu_skipped} skipped (not found)")

    action = "Would apply" if args.dry_run else "Applied"
    print(f"\n{'='*50}")
    print(f"SUMMARY ({action}):")
    print(f"  English fact-check: {total_en_applied} applied, {total_en_skipped} skipped")
    print(f"  Hungarian lection:  {total_hu_applied} applied, {total_hu_skipped} skipped")
    print(f"  Total:              {total_en_applied + total_hu_applied} applied")
    if args.dry_run:
        print(f"\nRun without --dry-run to apply changes.")

if __name__ == '__main__':
    main()
