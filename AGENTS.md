# AGENTS.md — AI Agent Guide for `fast-nuces-peshawar-past-papers`

This repository is a **lightweight, AI-agent-ready** archive of FAST-NUCES Peshawar past papers.

## Start Here
1. Read `data/catalog.json` to see all courses, paper slugs, exam types, years, instructors, and verification flags.
2. Search `data/questions_index.json` for fast keyword lookups across all papers.
3. Open `courses/<course-slug>/papers/<paper-slug>/paper.md` (clean Markdown + LaTeX) and `meta.yaml` for exact full context.

## Strict Accuracy Rules
- **Trust `meta.yaml` over filenames.** Always check `printed_header_verified: true` (for example, `2022-spring-final-fazl-e-basit` came from a folder originally mislabeled `2022_Fall`).
- **Always cite exact sources** in answers: `[CS2009 · Spring 2026 Final · Qasim Jan · Q4]` (or the exact question label from `paper.md`).
- **Respect exam-type filtering.** When a user asks about **Finals only**, include only entries where `exam == "Final"` — never mix in Sessionals or Quizzes.
- **Flag legacy OCR uncertainty.** Papers with `transcribed_by: paddleocr+pix2text` are unverified OCR; prefer `qwen2.5vl:3b` transcripts and link users to `raw_scans_url` when wording is ambiguous.
- **Do not commit raw images here.** Raw scans belong in the sibling repo `fast-nuces-peshawar-past-papers-scans`.
