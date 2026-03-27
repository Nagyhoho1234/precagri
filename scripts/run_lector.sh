#!/bin/bash
# Bilingual lector: fact-check English + improve Hungarian translation
# Sends paired EN+HU chunks to Codex for simultaneous review
# Usage: bash run_lector.sh [start_chapter] [end_chapter]
# Example: bash run_lector.sh 1 20

cd /c/precagri
PROMPT=$(cat scripts/lector_prompt.md)
START=${1:-1}
END=${2:-20}
CHUNK_LINES=40  # lines per chunk (both EN and HU)

mkdir -p lector_fixes

for ch in $(seq $START $END); do
    chf=$(printf "ch%02d" $ch)
    en_file="chapters_en/${chf}.md"
    hu_file="chapters_hu/${chf}.md"
    outfile="lector_fixes/${chf}_fixes.jsonl"

    if [ ! -f "$en_file" ]; then
        echo "SKIP ${chf}: English file not found"
        continue
    fi
    if [ ! -f "$hu_file" ]; then
        echo "SKIP ${chf}: Hungarian file not found"
        continue
    fi

    > "$outfile"  # clear output
    echo "=== Lecting ${chf} ==="

    en_lines=$(wc -l < "$en_file")
    hu_lines=$(wc -l < "$hu_file")
    # Use the shorter file to determine chunks
    max_lines=$((en_lines > hu_lines ? en_lines : hu_lines))
    chunk=0

    for offset in $(seq 1 $CHUNK_LINES $max_lines); do
        chunk=$((chunk + 1))
        end_line=$((offset + CHUNK_LINES - 1))

        # Extract chunks from both files
        en_chunk=$(sed -n "${offset},${end_line}p" "$en_file" 2>/dev/null)
        hu_chunk=$(sed -n "${offset},${end_line}p" "$hu_file" 2>/dev/null)

        # Skip chunks that are mostly markdown/figures/empty
        en_real=$(echo "$en_chunk" | grep -v '^#\|^$\|^<\|^---\|^\*\*Figure\|^\\newpage\|^## Ref' | wc -l)
        hu_real=$(echo "$hu_chunk" | grep -v '^#\|^$\|^<\|^---\|^\*\*Figure\|^\\newpage\|^## Ref' | wc -l)

        if [ "$en_real" -lt 3 ] && [ "$hu_real" -lt 3 ]; then
            echo "  chunk ${chunk} skipped (mostly formatting)"
            continue
        fi

        # Build the paired prompt
        user_msg="Ellenőrizd a következő szövegpárt (${chf}, ${offset}-${end_line}. sor):

=== ENGLISH (EREDETI) ===
${en_chunk}

=== HUNGARIAN (FORDÍTÁS) ===
${hu_chunk}"

        # Run codex
        raw=$(codex exec --model gpt-5.4 "${PROMPT}

${user_msg}" 2>&1)

        # Check for usage limit
        if echo "$raw" | grep -q "usage limit\|rate.limit\|quota"; then
            echo "  QUOTA HIT at chunk ${chunk}. Resume: bash run_lector.sh ${ch} ${END}"
            exit 1
        fi

        # Extract JSON from response
        echo "$raw" | python -c "
import sys, json, re
text = sys.stdin.read()
parts = text.split('assistant')
response = parts[-1] if len(parts) > 1 else text
# Find JSON blocks with 'fixes'
matches = list(re.finditer(r'\{[^{}]*\"fixes\"\s*:\s*\[.*?\]\s*\}', response, re.DOTALL))
if matches:
    try:
        data = json.loads(matches[-1].group())
        for fix in data.get('fixes', []):
            fix['line_approx'] = fix.get('line_approx', 0) + ${offset} - 1
        print(json.dumps(data, ensure_ascii=False))
    except json.JSONDecodeError:
        pass
" >> "$outfile"

        fixes_so_far=$(grep -c '"category"' "$outfile" 2>/dev/null || echo 0)
        echo "  chunk ${chunk} done (lines ${offset}-${end_line}), fixes so far: ${fixes_so_far}"
    done

    total_fixes=$(grep -c '"category"' "$outfile" 2>/dev/null || echo 0)
    en_fixes=$(grep -c '"language".*"en"' "$outfile" 2>/dev/null || echo 0)
    hu_fixes=$(grep -c '"language".*"hu"' "$outfile" 2>/dev/null || echo 0)
    echo "=== ${chf} complete: ${total_fixes} fixes (${en_fixes} EN fact-check, ${hu_fixes} HU translation) ==="
    echo
done

echo "All chapters lected. Results in lector_fixes/"
echo "Next step: python scripts/apply_lector_fixes.py"
