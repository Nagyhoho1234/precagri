"""
Bilingual lector via OpenAI API: fact-check English + improve Hungarian.
Splits by ## section headings, pairs EN+HU, sends to GPT.

Usage:
    python run_lector_api.py --start 1 --end 20
    python run_lector_api.py --chapter 5
"""
import re, json, sys, os, time, argparse
sys.stdout.reconfigure(encoding='utf-8')
os.chdir(r'C:\precagri')

from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

MODEL = "gpt-5.4"  # available on this API key
PROMPT = open('scripts/lector_prompt.md', 'r', encoding='utf-8').read()
MAX_CHARS = 10000


def split_sections(filepath):
    """Split into sections, keyed by section number (e.g., '2.1', '2.2')."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    parts = re.split(r'(?=^## )', content, flags=re.MULTILINE)
    sections = []
    for part in parts:
        part = part.strip()
        if not part:
            continue
        heading_line = part.split('\n', 1)[0].strip().lstrip('#').strip()
        # Extract section number like "2.1" or "10.3.2"
        num_match = re.match(r'^([\d.]+)', heading_line)
        sec_num = num_match.group(1) if num_match else heading_line[:30]
        sections.append((sec_num, heading_line, part))
    return sections


def build_chunks(en_sections, hu_sections):
    """Match EN and HU sections by section number, then group into chunks."""
    # Build lookup by section number for HU
    hu_by_num = {}
    for sec_num, heading, text in hu_sections:
        hu_by_num[sec_num] = (heading, text)

    pairs = []
    used_hu = set()
    for sec_num, en_h, en_t in en_sections:
        if sec_num in hu_by_num:
            hu_h, hu_t = hu_by_num[sec_num]
            used_hu.add(sec_num)
        else:
            hu_h, hu_t = '', ''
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
            # Split at ### subsections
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


def process_chapter(ch_num):
    chf = f"ch{ch_num:02d}"
    en_file = f"chapters_en/{chf}.md"
    hu_file = f"chapters_hu/{chf}.md"
    outfile = f"lector_fixes/{chf}_fixes.jsonl"

    if not os.path.exists(en_file) or not os.path.exists(hu_file):
        print(f"SKIP {chf}")
        return

    en_sections = split_sections(en_file)
    hu_sections = split_sections(hu_file)
    chunks = build_chunks(en_sections, hu_sections)

    print(f"=== {chf}: {len(chunks)} chunks ===")
    all_fixes = []

    for ci, (label, en_chunk, hu_chunk) in enumerate(chunks):
        en_real = len(re.sub(r'[#<>*\-\n\s]', '', en_chunk))
        if en_real < 100:
            continue

        user_msg = f"Ellenőrizd ({chf}, {label}):\n\n=== ENGLISH ===\n{en_chunk}\n\n=== HUNGARIAN ===\n{hu_chunk}"

        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "system", "content": PROMPT},
                    {"role": "user", "content": user_msg},
                ],
                temperature=0.3,
                max_completion_tokens=8000,
            )
            result = response.choices[0].message.content

            # Extract JSON
            for m in re.finditer(r'\{"fixes":\[.*?\]\}', result, re.DOTALL):
                try:
                    data = json.loads(m.group())
                    fixes = data.get('fixes', [])
                    if fixes and not any('...' in str(f.get('original', '')) for f in fixes):
                        all_fixes.extend(fixes)
                        en_c = sum(1 for f in fixes if f.get('language', '').lower() in ('en', 'english'))
                        hu_c = sum(1 for f in fixes if f.get('language', '').lower() in ('hu', 'hungarian'))
                        print(f"  [{ci+1}/{len(chunks)}] {label[:50]} — {en_c} EN + {hu_c} HU")
                        break
                except json.JSONDecodeError:
                    continue
            else:
                print(f"  [{ci+1}/{len(chunks)}] {label[:50]} — 0 fixes")

        except Exception as e:
            err = str(e)
            print(f"  [{ci+1}] ERROR: {err[:100]}")
            if '429' in err or 'rate' in err.lower():
                print("  Rate limited, waiting 30s...")
                time.sleep(30)
            continue

        time.sleep(0.5)

    output = {"chapter": chf, "total_issues": len(all_fixes), "fixes": all_fixes}
    with open(outfile, 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    en_total = sum(1 for f in all_fixes if f.get('language', '').lower() in ('en', 'english'))
    hu_total = sum(1 for f in all_fixes if f.get('language', '').lower() in ('hu', 'hungarian'))
    print(f"=== {chf}: {len(all_fixes)} fixes ({en_total} EN, {hu_total} HU) ===\n")


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--start', type=int, default=1)
    p.add_argument('--end', type=int, default=20)
    p.add_argument('--chapter', type=int)
    args = p.parse_args()

    os.makedirs('lector_fixes', exist_ok=True)

    if args.chapter:
        process_chapter(args.chapter)
    else:
        for ch in range(args.start, args.end + 1):
            process_chapter(ch)

    print("Done. Review: python scripts/apply_lector_fixes.py --dry-run")

if __name__ == '__main__':
    main()
