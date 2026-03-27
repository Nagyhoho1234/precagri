"""
Generate quiz questions via OpenAI API.
Target: 50 questions per chapter (split across 4 types), both EN and HU.
Does NOT force questions if content is thin.

Usage: python generate_questions_llm.py [--start 1] [--end 20] [--lang en]
"""
import json, sys, os, re, time, argparse
sys.stdout.reconfigure(encoding='utf-8')
os.chdir(r'C:\precagri')

from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

MODEL = "gpt-5.4"

PROMPT_EN = """You are a quiz generator for a precision agriculture textbook. Generate quiz questions from the provided chapter text.

Generate EXACTLY this JSON structure:
{"questions": [
  {"type": "mcq", "question": "...", "options": ["A) ...", "B) ...", "C) ...", "D) ..."], "correct": "B", "explanation": "..."},
  {"type": "true_false", "question": "...", "correct_answer": true, "explanation": "..."},
  {"type": "fill_blank", "question": "The _____ index is calculated as (NIR-Red)/(NIR+Red).", "correct_answer": "NDVI", "explanation": "..."},
  {"type": "essay", "question": "Explain how...", "explanation": "Key points: ..."}
]}

Rules:
- Generate about 12 MCQ, 15 true/false, 13 fill-blank, 10 essay = ~50 total
- If the text doesn't have enough distinct facts for 50, generate fewer — don't force weak questions
- Questions should test understanding, not just memorization
- Include section references where possible
- MCQ: exactly 4 options, one correct
- True/false: mix of true and false statements
- Fill-blank: test key terms and values
- Essay: test synthesis and application"""

PROMPT_HU = """Kvízgenerátor vagy egy precíziós mezőgazdasági tankönyvhöz. Generálj kvízkérdéseket a megadott fejezet szövege alapján. MAGYARUL írj.

Generálj PONTOSAN ilyen JSON struktúrát:
{"questions": [
  {"type": "mcq", "question": "...", "options": ["A) ...", "B) ...", "C) ...", "D) ..."], "correct": "B", "explanation": "..."},
  {"type": "true_false", "question": "...", "correct_answer": true, "explanation": "..."},
  {"type": "fill_blank", "question": "A _____ indexet a (NIR-Red)/(NIR+Red) képlettel számítják.", "correct_answer": "NDVI", "explanation": "..."},
  {"type": "essay", "question": "Magyarázza el, hogyan...", "explanation": "Kulcspontok: ..."}
]}

Szabályok:
- Generálj kb. 12 feleletválasztós, 15 igaz/hamis, 13 kiegészítős, 10 esszé = ~50 összesen
- Ha nincs elég anyag 50 kérdéshez, generálj kevesebbet — ne erőltesd
- A kérdések megértést teszteljenek, ne csak memorizálást
- Feleletválasztós: pontosan 4 lehetőség, egy helyes
- Igaz/hamis: keverd az igaz és hamis állításokat
- Kiegészítős: kulcsfogalmak és értékek
- Esszé: szintézis és alkalmazás"""


def generate_for_chapter(ch_num, lang):
    chf = f'ch{ch_num:02d}'
    chapter_path = f'chapters_{lang}/{chf}.md'
    if not os.path.exists(chapter_path):
        return 0

    with open(chapter_path, 'r', encoding='utf-8') as f:
        text = f.read()

    # Truncate to ~8000 chars to fit context
    if len(text) > 8000:
        text = text[:8000] + "\n\n[...szöveg folytatódik...]"

    prompt = PROMPT_HU if lang == 'hu' else PROMPT_EN
    user_msg = f"Chapter {ch_num} ({lang.upper()}):\n\n{text}"

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": user_msg},
            ],
            temperature=0.5,
            max_completion_tokens=8000,
        )
        result = response.choices[0].message.content

        # Extract JSON
        for m in re.finditer(r'\{"questions":\[.*?\]\}', result, re.DOTALL):
            try:
                data = json.loads(m.group())
                questions = data.get('questions', [])
                # Add chapter_num to each question
                for q in questions:
                    q['chapter_num'] = ch_num
                return questions
            except json.JSONDecodeError:
                continue

        # Try more lenient extraction
        start = result.find('{"questions"')
        if start >= 0:
            try:
                data = json.loads(result[start:])
                questions = data.get('questions', [])
                for q in questions:
                    q['chapter_num'] = ch_num
                return questions
            except:
                pass

    except Exception as e:
        print(f"  ERROR: {str(e)[:100]}")
        if '429' in str(e):
            time.sleep(30)
        return []

    return []


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--start', type=int, default=1)
    p.add_argument('--end', type=int, default=20)
    p.add_argument('--lang', default='en', choices=['en', 'hu'])
    args = p.parse_args()

    outdir = 'precagri-tutor/data/qbank_parts' if args.lang == 'en' else 'precagri-tutor/data/qbank_parts_hu'
    os.makedirs(outdir, exist_ok=True)

    total_q = 0
    for ch in range(args.start, args.end + 1):
        print(f"Ch.{ch} ({args.lang})...", end=" ", flush=True)
        questions = generate_for_chapter(ch, args.lang)
        if questions:
            outpath = os.path.join(outdir, f'ch{ch:02d}.json')
            with open(outpath, 'w', encoding='utf-8') as f:
                json.dump(questions, f, ensure_ascii=False, indent=2)
            mcq = sum(1 for q in questions if q['type'] == 'mcq')
            tf = sum(1 for q in questions if q['type'] == 'true_false')
            fb = sum(1 for q in questions if q['type'] == 'fill_blank')
            ess = sum(1 for q in questions if q['type'] == 'essay')
            print(f"{len(questions)} Qs ({mcq} MCQ, {tf} T/F, {fb} fill, {ess} essay)")
            total_q += len(questions)
        else:
            print("0 Qs")
        time.sleep(30)  # long delay to stay under rate limits

    print(f"\nTotal: {total_q} questions for {args.lang.upper()}")


if __name__ == '__main__':
    main()
