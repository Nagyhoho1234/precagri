"""
Bilingual lector: fact-check English + improve Hungarian translation.
Splits by ## section headings, pairs EN+HU, sends to Codex.

Usage:
    python run_lector.py --start 1 --end 20
    python run_lector.py --chapter 5
"""
import re, json, subprocess, sys, os, time, argparse

sys.stdout.reconfigure(encoding='utf-8')
os.chdir(r'C:\precagri')

MAX_CHARS = 12000  # ~3k tokens per language

def load_prompt():
    with open('scripts/lector_prompt.md', 'r', encoding='utf-8') as f:
        return f.read()

def split_sections(filepath):
    """Split markdown into sections at ## headings."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    parts = re.split(r'(?=^## )', content, flags=re.MULTILINE)
    sections = []
    for part in parts:
        part = part.strip()
        if not part:
            continue
        heading = part.split('\n', 1)[0].strip().lstrip('#').strip()
        sections.append((heading, part))
    return sections

def build_chunks(en_sections, hu_sections):
    """Pair EN+HU sections and group into chunks that fit the context window."""
    pairs = []
    for i, (en_h, en_t) in enumerate(en_sections):
        hu_h, hu_t = hu_sections[i] if i < len(hu_sections) else ('', '')
        pairs.append((en_h, en_t, hu_h, hu_t))
    for j in range(len(en_sections), len(hu_sections)):
        pairs.append(('', '', hu_sections[j][0], hu_sections[j][1]))

    chunks = []
    cur_en, cur_hu, cur_label = '', '', ''

    for en_h, en_t, hu_h, hu_t in pairs:
        combined = len(en_t) + len(hu_t)

        if cur_en and (len(cur_en) + len(cur_hu) + combined > MAX_CHARS):
            chunks.append((cur_label, cur_en, cur_hu))
            cur_en, cur_hu, cur_label = '', '', ''

        if combined > MAX_CHARS:
            if cur_en:
                chunks.append((cur_label, cur_en, cur_hu))
                cur_en, cur_hu = '', ''
            # Split at ### if single section too large
            en_sub = re.split(r'(?=^### )', en_t, flags=re.MULTILINE)
            hu_sub = re.split(r'(?=^### )', hu_t, flags=re.MULTILINE)
            sub_en, sub_hu = '', ''
            for si in range(max(len(en_sub), len(hu_sub))):
                se = en_sub[si] if si < len(en_sub) else ''
                sh = hu_sub[si] if si < len(hu_sub) else ''
                if sub_en and len(sub_en) + len(sub_hu) + len(se) + len(sh) > MAX_CHARS:
                    chunks.append((en_h, sub_en, sub_hu))
                    sub_en, sub_hu = '', ''
                sub_en += se
                sub_hu += sh
            if sub_en or sub_hu:
                chunks.append((en_h, sub_en, sub_hu))
            cur_label = ''
        else:
            cur_en += en_t + '\n\n'
            cur_hu += hu_t + '\n\n'
            if not cur_label:
                cur_label = en_h

    if cur_en or cur_hu:
        chunks.append((cur_label, cur_en, cur_hu))
    return chunks

CODEX_PATH = os.path.expanduser("~/AppData/Roaming/npm/codex.cmd")
if not os.path.exists(CODEX_PATH):
    # Try common locations
    for p in ["/c/Users/de8xh/AppData/Roaming/npm/codex.cmd",
              os.path.expanduser("~/AppData/Roaming/npm/codex"),
              "codex"]:
        if os.path.exists(p) or os.path.exists(p + ".cmd"):
            CODEX_PATH = p
            break

def call_codex(prompt_text, user_msg):
    """Call codex exec via subprocess, passing prompt via stdin (using '-')."""
    full_prompt = prompt_text + "\n\n" + user_msg
    try:
        result = subprocess.run(
            [CODEX_PATH, 'exec', '--model', 'gpt-5.4', '-'],
            input=full_prompt,
            capture_output=True, text=True, timeout=180, encoding='utf-8',
            shell=True
        )
        return result.stdout + result.stderr
    except subprocess.TimeoutExpired:
        return "TIMEOUT"
    except Exception as e:
        return f"ERROR: {e}"

def extract_fixes(raw):
    """Extract JSON fixes from codex response."""
    # Find all {"fixes":[...]} blocks
    for m in re.finditer(r'\{"fixes":\[.*?\]\}', raw, re.DOTALL):
        try:
            data = json.loads(m.group())
            fixes = data.get('fixes', [])
            # Skip empty fixes and template/example blocks
            if fixes and not any('...' in str(f.get('original','')) for f in fixes):
                return fixes
        except json.JSONDecodeError:
            continue
    return []

def process_chapter(ch_num, prompt):
    chf = f"ch{ch_num:02d}"
    en_file = f"chapters_en/{chf}.md"
    hu_file = f"chapters_hu/{chf}.md"
    outfile = f"lector_fixes/{chf}_fixes.jsonl"

    if not os.path.exists(en_file) or not os.path.exists(hu_file):
        print(f"SKIP {chf}: missing file")
        return

    en_sections = split_sections(en_file)
    hu_sections = split_sections(hu_file)
    chunks = build_chunks(en_sections, hu_sections)

    print(f"=== {chf}: {len(chunks)} section-chunks ===")
    all_fixes = []

    for ci, (label, en_chunk, hu_chunk) in enumerate(chunks):
        en_real = len(re.sub(r'[#<>*\-\n\s]', '', en_chunk))
        hu_real = len(re.sub(r'[#<>*\-\n\s]', '', hu_chunk))
        if en_real < 100 and hu_real < 100:
            print(f"  [{ci+1}/{len(chunks)}] {label[:50]} — skipped (too short)")
            continue

        user_msg = f"Ellenőrizd ({chf}, szekció: {label}):\n\n=== ENGLISH ===\n{en_chunk}\n\n=== HUNGARIAN ===\n{hu_chunk}"

        raw = call_codex(prompt, user_msg)

        if 'usage limit' in raw.lower() or 'quota' in raw.lower():
            print(f"  QUOTA HIT at chunk {ci+1}. Stopping {chf}.")
            break

        fixes = extract_fixes(raw)
        all_fixes.extend(fixes)
        en_c = sum(1 for f in fixes if f.get('language') == 'en')
        hu_c = sum(1 for f in fixes if f.get('language') == 'hu')
        print(f"  [{ci+1}/{len(chunks)}] {label[:50]} — {en_c} EN + {hu_c} HU fixes")

        time.sleep(1)

    # Write results
    output = {"chapter": chf, "total_issues": len(all_fixes), "fixes": all_fixes}
    with open(outfile, 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    en_total = sum(1 for f in all_fixes if f.get('language') == 'en')
    hu_total = sum(1 for f in all_fixes if f.get('language') == 'hu')
    print(f"=== {chf} done: {len(all_fixes)} fixes ({en_total} EN, {hu_total} HU) ===\n")

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--start', type=int, default=1)
    p.add_argument('--end', type=int, default=20)
    p.add_argument('--chapter', type=int, help='Process single chapter')
    args = p.parse_args()

    os.makedirs('lector_fixes', exist_ok=True)
    prompt = load_prompt()

    if args.chapter:
        process_chapter(args.chapter, prompt)
    else:
        for ch in range(args.start, args.end + 1):
            process_chapter(ch, prompt)

    print("Done. Review: python scripts/apply_lector_fixes.py --dry-run")

if __name__ == '__main__':
    main()
