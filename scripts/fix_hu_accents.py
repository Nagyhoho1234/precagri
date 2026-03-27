"""Fix all Hungarian accent-less strings in frontend and backend files in one pass."""
import os, re

os.chdir(r'C:\precagri')

# All replacements: (old, new) — will be applied across all matching files
REPLACEMENTS = [
    # Backend main.py appendices (already fixed titles/parts above)
    ('"Eloszo"', '"Előszó"'),
    ('"Gyakorlatok"', '"Gyakorlatok"'),  # this one is fine
    ('"Szojegyzek"', '"Szójegyzék"'),
    ('"Adatforrasok"', '"Adatforrások"'),
    ('"Szoftverismerteto"', '"Szoftverismertető"'),

    # BookReader.jsx
    ("'Osszefoglalo'", "'Összefoglaló'"),
    ("'Kerdes'", "'Kérdés'"),
    ("'Megse'", "'Mégse'"),

    # Flashcards.jsx
    ("question: 'Kerdes'", "question: 'Kérdés'"),
    ("answer: 'Valasz'", "answer: 'Válasz'"),
    ("explanation: 'Magyarazat'", "explanation: 'Magyarázat'"),

    # QuizPanel.jsx
    ("hu: 'Feleletvalasztos'", "hu: 'Feleletválasztós'"),
    ("hu: 'Kiegeszitos'", "hu: 'Kiegészítős'"),
    ("hu: 'Essze'", "hu: 'Esszé'"),
    ("chapter: 'Fejezet'", "chapter: 'Fejezet'"),  # fine as-is
    ("types: 'Kerdestipusok'", "types: 'Kérdéstípusok'"),
    ("'Valaszod'", "'Válaszod'"),
    ("'Helyes'", "'Helyes'"),  # fine
    ("'Valaszok a konyvben'", "'Válaszok a könyvben'"),

    # Chat.jsx - search broadly
    ("'Kerdes'", "'Kérdés'"),
    ("'Valasz'", "'Válasz'"),

    # SearchBar
    ("'Kereses'", "'Keresés'"),
    ("'Kereses...'", "'Keresés...'"),
    ("'Talalatok'", "'Találatok'"),
    ("'Nincs talalat'", "'Nincs találat'"),

    # ConceptMap
    ("'Fogalomterkep'", "'Fogalomtérkép'"),
    ("'Elofeltetel'", "'Előfeltétel'"),

    # Settings
    ("'Beallitasok'", "'Beállítások'"),
    ("'Sotet mod'", "'Sötét mód'"),
    ("'Vilagos mod'", "'Világos mód'"),
    ("'Nyelv'", "'Nyelv'"),  # fine

    # ProgressBar
    ("'Elorehaldas'", "'Előrehaladás'"),
    ("'Elsajatitva'", "'Elsajátítva'"),

    # General patterns that might appear
    ("'Tovabb'", "'Tovább'"),
    ("'Vissza'", "'Vissza'"),  # fine
    ("'Kovetkezo'", "'Következő'"),
    ("'Elozo'", "'Előző'"),
    ("'Bezaras'", "'Bezárás'"),
    ("'Megnyitas'", "'Megnyitás'"),
    ("'Betoltes'", "'Betöltés'"),
    ("'Hiba'", "'Hiba'"),  # fine
    ("'Ujra'", "'Újra'"),
    ("'Ellenorzes'", "'Ellenőrzés'"),
    ("'Ervenyesites'", "'Érvényesítés'"),
    ("'Kuldes'", "'Küldés'"),
    ("'Mentes'", "'Mentés'"),
]

# Files to scan
TARGET_DIRS = [
    'precagri-tutor/frontend/src',
    'precagri-tutor/backend',
]

EXTENSIONS = {'.jsx', '.js', '.py', '.json', '.css'}

total_fixes = 0
for target_dir in TARGET_DIRS:
    for root, dirs, files in os.walk(target_dir):
        if 'node_modules' in root or '.git' in root:
            continue
        for fname in files:
            ext = os.path.splitext(fname)[1]
            if ext not in EXTENSIONS:
                continue
            fpath = os.path.join(root, fname)
            with open(fpath, 'r', encoding='utf-8') as f:
                content = f.read()

            original = content
            for old, new in REPLACEMENTS:
                if old != new and old in content:
                    content = content.replace(old, new)

            if content != original:
                with open(fpath, 'w', encoding='utf-8') as f:
                    f.write(content)
                changes = sum(1 for old, new in REPLACEMENTS if old != new and old in original)
                print(f"  Fixed {fpath}: {changes} replacements")
                total_fixes += changes

print(f"\nTotal: {total_fixes} fixes across all files")
