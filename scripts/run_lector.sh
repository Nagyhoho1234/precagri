#!/bin/bash
# Bilingual lector: fact-check English + improve Hungarian translation
# Splits by SECTIONS (## headings), not arbitrary line counts
# Usage: bash run_lector.sh [start_chapter] [end_chapter]

cd /c/precagri
PROMPT=$(cat scripts/lector_prompt.md)
START=${1:-1}
END=${2:-20}
MAX_CHARS=12000  # rough limit per chunk to fit Codex window (~3k tokens)

mkdir -p lector_fixes

for ch in $(seq $START $END); do
    chf=$(printf "ch%02d" $ch)
    en_file="chapters_en/${chf}.md"
    hu_file="chapters_hu/${chf}.md"
    outfile="lector_fixes/${chf}_fixes.jsonl"

    if [ ! -f "$en_file" ] || [ ! -f "$hu_file" ]; then
        echo "SKIP ${chf}: missing EN or HU file"
        continue
    fi

    > "$outfile"
    echo "=== Lecting ${chf} ==="

    # Use Python to split by sections and pair EN+HU
    "/c/Program Files/ArcGIS/Pro/bin/Python/envs/arcgispro-py3/python" -c "
import re, json, subprocess, sys, time

MAX_CHARS = ${MAX_CHARS}
chf = '${chf}'

def split_sections(filepath):
    \"\"\"Split markdown into sections at ## headings. Returns list of (heading, text) tuples.\"\"\"
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split at ## (level 2) headings
    parts = re.split(r'(?=^## )', content, flags=re.MULTILINE)
    sections = []
    for part in parts:
        part = part.strip()
        if not part:
            continue
        # Extract heading
        lines = part.split('\n', 1)
        heading = lines[0].strip().lstrip('#').strip()
        text = part
        sections.append((heading, text))
    return sections

def normalize_heading(h):
    \"\"\"Normalize heading for matching: remove numbers, accents-insensitive compare.\"\"\"
    # Remove section numbers like '1.1 ' or '10.3.2 '
    h = re.sub(r'^[\d.]+\s*', '', h)
    return h.lower().strip()

en_sections = split_sections('chapters_en/${chf}.md')
hu_sections = split_sections('chapters_hu/${chf}.md')

# Try to pair sections by position (they should be in same order)
pairs = []
for i, (en_h, en_t) in enumerate(en_sections):
    hu_h, hu_t = hu_sections[i] if i < len(hu_sections) else ('', '')
    pairs.append((en_h, en_t, hu_h, hu_t))

# Add any remaining HU sections
for j in range(len(en_sections), len(hu_sections)):
    pairs.append(('', '', hu_sections[j][0], hu_sections[j][1]))

# Group small sections together, split large ones
chunks = []
current_en = ''
current_hu = ''
current_label = ''

for en_h, en_t, hu_h, hu_t in pairs:
    combined_len = len(en_t) + len(hu_t)

    # If adding this section would exceed limit, flush current chunk
    if current_en and (len(current_en) + len(current_hu) + combined_len > MAX_CHARS):
        chunks.append((current_label, current_en, current_hu))
        current_en = ''
        current_hu = ''
        current_label = ''

    # If single section is too large, send it alone
    if combined_len > MAX_CHARS:
        if current_en:
            chunks.append((current_label, current_en, current_hu))
            current_en = ''
            current_hu = ''
        # Split at ### subsection level if needed
        en_sub = re.split(r'(?=^### )', en_t, flags=re.MULTILINE)
        hu_sub = re.split(r'(?=^### )', hu_t, flags=re.MULTILINE)
        sub_en = ''
        sub_hu = ''
        for si in range(max(len(en_sub), len(hu_sub))):
            se = en_sub[si] if si < len(en_sub) else ''
            sh = hu_sub[si] if si < len(hu_sub) else ''
            if sub_en and len(sub_en) + len(sub_hu) + len(se) + len(sh) > MAX_CHARS:
                chunks.append((en_h, sub_en, sub_hu))
                sub_en = ''
                sub_hu = ''
            sub_en += se
            sub_hu += sh
        if sub_en or sub_hu:
            chunks.append((en_h, sub_en, sub_hu))
        current_label = ''
    else:
        current_en += en_t + '\n\n'
        current_hu += hu_t + '\n\n'
        if not current_label:
            current_label = en_h

if current_en or current_hu:
    chunks.append((current_label, current_en, current_hu))

print(f'  {len(chunks)} section-based chunks to process', file=sys.stderr)

all_fixes = []
for ci, (label, en_chunk, hu_chunk) in enumerate(chunks):
    # Skip chunks with very little real text
    en_real = len(re.sub(r'[#<>*\-\n\s]', '', en_chunk))
    hu_real = len(re.sub(r'[#<>*\-\n\s]', '', hu_chunk))
    if en_real < 100 and hu_real < 100:
        print(f'  chunk {ci+1}/{len(chunks)} [{label[:40]}] skipped (too short)', file=sys.stderr)
        continue

    user_msg = f'Ellenorizd ({chf}, szekció: {label}):\n\n=== ENGLISH ===\n{en_chunk}\n\n=== HUNGARIAN ===\n{hu_chunk}'

    # Call codex
    try:
        result = subprocess.run(
            ['codex', 'exec', '--model', 'gpt-5.4', '${PROMPT}\n\n' + user_msg],
            capture_output=True, text=True, timeout=120, encoding='utf-8'
        )
        raw = result.stdout + result.stderr
    except Exception as e:
        print(f'  chunk {ci+1} ERROR: {e}', file=sys.stderr)
        continue

    if 'usage limit' in raw.lower() or 'rate' in raw.lower() and 'limit' in raw.lower():
        print(f'  QUOTA HIT at chunk {ci+1}. Resume later.', file=sys.stderr)
        break

    # Extract JSON
    matches = list(re.finditer(r'\{[^{}]*\"fixes\"\s*:\s*\[.*?\]\s*\}', raw, re.DOTALL))
    if matches:
        try:
            data = json.loads(matches[-1].group())
            fixes = data.get('fixes', [])
            all_fixes.extend(fixes)
            en_count = sum(1 for f in fixes if f.get('language') == 'en')
            hu_count = sum(1 for f in fixes if f.get('language') == 'hu')
            print(f'  chunk {ci+1}/{len(chunks)} [{label[:40]}] -> {en_count} EN + {hu_count} HU fixes', file=sys.stderr)
        except json.JSONDecodeError:
            print(f'  chunk {ci+1} JSON parse error', file=sys.stderr)
    else:
        print(f'  chunk {ci+1}/{len(chunks)} [{label[:40]}] -> no fixes found', file=sys.stderr)

    time.sleep(1)

# Write all fixes
output = {'chapter': chf, 'total_issues': len(all_fixes), 'fixes': all_fixes}
print(json.dumps(output, ensure_ascii=False))
" >> "$outfile" 2>&1

    en_fixes=$(grep -c '"language".*"en"' "$outfile" 2>/dev/null || echo 0)
    hu_fixes=$(grep -c '"language".*"hu"' "$outfile" 2>/dev/null || echo 0)
    total=$((en_fixes + hu_fixes))
    echo "=== ${chf} done: ${total} fixes (${en_fixes} EN, ${hu_fixes} HU) ==="
    echo
done

echo "All chapters lected. Results in lector_fixes/"
echo "Review: python scripts/apply_lector_fixes.py --dry-run"
echo "Apply:  python scripts/apply_lector_fixes.py"
