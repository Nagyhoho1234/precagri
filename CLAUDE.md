# Precision Agriculture Lecture Book — Project Rules

## Project Overview
Bilingual (EN/HU) interactive precision agriculture e-book with RAG-powered learning platform.
Modeled after the hidroinformatics project at `c:\maidment_hidroGIS\`.

## Architecture
- **chapters_en/** — 20 English chapters (~8000+ words each, prose style)
- **chapters_hu/** — 20 Hungarian translations
- **precagri-tutor/** — Full-stack web app (FastAPI + React)
  - Backend: FastAPI, ChromaDB, SQLite, Gemini API
  - Frontend: React 19 + Vite + TailwindCSS
- **books/md/** — Source material (8 books + lecture notes, already converted)
- **scripts/** — Build, translate, ingest utilities

## Content Rules
- Writing style: prose, textbook-depth, as long as the topic requires (no word limit), accessible to wide audience
- Target: university students, farmers, agronomists, tech professionals, policy makers
- RAG-optimized: self-contained sections, clear H2/H3 headings, ~1000-1500 word chunks
- Bilingual: English first, then HIGH-QUALITY Hungarian translation (hunglish is NOT acceptable — requires multi-pass lection with domain-specific terminology review; the hidroinformatics project needed 3+ GPT passes and was still terrible)
- Figures: use `<!-- FIGURE X.Y: PROMPT -->` placeholders for future image generation
- Equations: use LaTeX notation within `$...$` or `$$...$$`
- Hungarian EOV coordinates: identify by VALUE RANGE (Northing 0-400k, Easting 400k-1M)

## Chapter Structure (per file)
```markdown
\newpage

# Chapter X: Title

## X.1 First Section (~1500 words)
### X.1.1 Subsection
[prose content, figures, tables]

## X.2 Second Section (~1500 words)
...

## X.N Summary and Key Takeaways
## References
```

## Source Materials (books/md/SOURCE_COVERAGE_MATRIX.md)
- B1: AI & Data Sciences for PA (Fiaz, 2026)
- B2: Hyperspectral Imaging (Zhao, 2023-24)
- B3: Precision Agriculture ECPA (Stafford & Werner, 2003)
- B4: PA Technology for Crop Farming (Zhang, 2016)
- B5: Precision Agriculture Basics (Shannon, 2018) — PRIMARY TEXTBOOK SOURCE
- B6: PA for Sustainability (Oliver & Bishop, 2013)
- B7: Advances in PLF (Berckmans, 2022)
- B8: Precíziós MG helyzetkép (Vértesy/MATE, 2023) — HUNGARIAN SOURCE
- L1-L12: Lecture notes (see SOURCE_COVERAGE_MATRIX.md)

## Tech Stack (matching reference project)
- Backend: Python 3.13, FastAPI, uvicorn, ChromaDB, aiosqlite, sentence-transformers, google-generativeai
- Frontend: React 19, Vite, TailwindCSS, KaTeX
- Embedding: all-MiniLM-L6-v2 (local, multilingual)
- LLM: Google Gemini 2.5 API
- Build: pandoc + xelatex for PDF

## Implementation Phases
1. Write all 20 English chapters (chapters_en/)
2. Translate to Hungarian (chapters_hu/)
3. Build web platform (precagri-tutor/) — adapt from maidment reference
4. Generate question banks (400 questions × 20 chapters × 2 languages)
5. Build RAG pipeline (chunk, embed, index)
6. Build concept graph
7. Deploy

## Git Workflow
- Commit after each completed chapter
- Commit before/after major operations
- Save points before batch operations

## Parallelization
- This machine: AMD 9950X, 32 threads, 96GB RAM
- Always parallelize independent tasks
- Use up to 10 agents for chapter writing
