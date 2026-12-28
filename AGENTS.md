# AGENTS.md — AI Agent Guide for `fast-nuces-peshawar-past-papers`

This repository is a **lightweight, AI-agent-ready** archive of **76 courses / 671 FAST-NUCES Peshawar past papers** (`1,456` pages, `1,657` indexed question chunks).

## Start Here
1. Read the live `data/catalog.json` on the **`index` branch** (`https://raw.githubusercontent.com/rayyanshaheer/fast-nuces-peshawar-past-papers/index/data/catalog.json`) to see all 76 courses, paper slugs, exam types, years, instructors, `transcribed_by`, and verification flags.
2. Search `data/questions_index.json` on the **`index` branch** for fast keyword lookups across all papers.
3. Open `courses/<course-slug>/papers/<paper-slug>/paper.md` (clean Markdown + LaTeX) and `meta.yaml` for exact full context.
   - Diagrams are preserved both visually (`assets/fig_pXX_YY.png`) and as AI-readable **Mermaid** / coordinate specs inside `<details><summary>Diagram data (AI-readable)</summary>…</details>` blocks (`189` papers).
   - `[SHADED]` marks visually grayed-out / unavailable cells inside exam tables.

## Strict Accuracy Rules
- **Trust `meta.yaml` over filenames.** Always check `printed_header_verified: true` (for example, `2022-spring-final-fazl-e-basit` came from a folder originally mislabeled `2022_Fall`).
- **Always cite exact sources** in answers: `[CS2009 · Spring 2026 Final · Qasim Jan · Q4]` (or the exact question label from `paper.md`).
- **Respect exam-type filtering.** When a user asks about **Finals only**, include only entries where `exam == "Final"` — never mix in Sessionals or Quizzes.
- **Know the transcription provenance.**
  - **`qwen3-vl:32b-instruct`** (`655` papers) — primary high-accuracy VLM transcripts (Colab Pro A100, `max_dim=2048`, Pass-2 `--verify`, Option 4 zoomed-crop dual mode).
  - **`qwen2.5vl:3b`** (`15` CS2009 papers) — earlier local VLM baseline (`14` visually header-verified).
  - **`manual-vision-review`** (`1` paper — `CL2006/2019-spring-final-kaleem-nawaz-khan`).
  - If a future PR uses `paddleocr+pix2text`, flag it as unverified OCR and link `raw_scans_url`.
- **Link `raw_scans_url` when wording is ambiguous** (all scan folders in `fast-nuces-peshawar-past-papers-scans` use Option A canonical filenames: `<canonical_slug>_page_XX.jpg`).
- **Do not commit raw images here.** Raw scans belong in the sibling repo `fast-nuces-peshawar-past-papers-scans`.
