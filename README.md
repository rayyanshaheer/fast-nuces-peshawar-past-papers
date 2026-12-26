# FAST-NUCES Peshawar Past Papers (AI-Ready Archive)

A clean, deduplicated, **AI-agent-ready** archive of **FAST-NUCES Peshawar** past papers with:
- Clean **Markdown + LaTeX** (`paper.md`) ready to clone and query directly with Claude Code, Cursor, Antigravity, Gemini CLI, or Codex
- **Typed PDFs** & **exact print-ready LaTeX reconstructions** (`paper.pdf`, `paper.tex`)
- **Verified study reports** (`MOST_FREQUENT_FINALS.pdf`, `MOST_FREQUENT_ALL.pdf`)
- Structured metadata (`meta.yaml`) & auto-generated search indices (`data/catalog.json`, `data/questions_index.json`)

> **Sibling Repositories**
> - Raw compressed scans: **`fast-nuces-peshawar-past-papers-scans`**
> - Offline OCR + reconstruction tool (runs locally, not in CI): **`exam-ocr-pipeline`**

## Courses

| Code | Course | Papers / Bundles | Verified Finals Guide |
|:---|:---|:---:|:---|
| **CS2009** | Design and Analysis of Algorithms | 15 *(11 confirmed + 4 legacy)* | [`MOST_FREQUENT_FINALS.pdf`](./courses/CS2009-design-and-analysis-of-algorithms/MOST_FREQUENT_FINALS.pdf) |

## Quickstart With Any AI Agent
```bash
git clone https://github.com/rayyanshaheer/fast-nuces-peshawar-past-papers.git
cd fast-nuces-peshawar-past-papers
```
Then ask your AI agent:
- *"List every recurrence question from CS2009 Final exams only with citations."*
- *"Compare Qasim Jan's and Fazl-e-Basit's exam styles using the verified papers."*
- *"Quiz me on the top 5 repeated CS2009 Final questions."*

See [`AGENTS.md`](./AGENTS.md) for how agents should navigate and cite this repo, and [`CONTRIBUTING.md`](./CONTRIBUTING.md) to add new courses.
