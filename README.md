# FAST-NUCES Peshawar Past Papers (AI-Ready Archive)

A clean, deduplicated, **AI-agent-ready** archive of **76 courses / 671 FAST-NUCES Peshawar past papers** (`1,456` scanned pages, `1,657` indexed question chunks, `669` compiled PDFs) with:
- Clean **Markdown + LaTeX** (`paper.md`) ready to clone and query directly with Claude Code, Cursor, Antigravity, Gemini CLI, or Codex
- **Smart Dual-Mode diagrams:** cropped diagram images (`assets/fig_pXX_YY.png`) paired with AI-readable **Mermaid** / coordinate specs inside `<details><summary>Diagram data (AI-readable)</summary>…</details>` in `paper.md` (**189 papers**, **494 cropped PNGs**); `<details>` blocks are stripped automatically when compiling `paper.pdf`
- **Print-ready XeLaTeX PDFs** (`paper.pdf`) with Pandoc-native page clamping, full Unicode subscript/superscript/math support, `[SHADED]` table markers, and scrubbed student PII/watermarks
- **Verified study reports** (e.g., CS2009 `MOST_FREQUENT_FINALS.pdf`, `MOST_FREQUENT_ALL.pdf`)
- **Live structured indices** (`data/catalog.json`, `data/questions_index.json`) published automatically to the **[`index` branch](https://github.com/rayyanshaheer/fast-nuces-peshawar-past-papers/tree/index/data)** (serialized via GitHub Actions `concurrency:`)

> **Sibling Repositories**
> - Raw compressed scans (**Option A canonical naming**, `1,456` images): [**`fast-nuces-peshawar-past-papers-scans`**](https://github.com/rayyanshaheer/fast-nuces-peshawar-past-papers-scans)
> - Offline & Colab OCR + reconstruction pipeline (**Qwen3-VL Instruct** / **Qwen2.5-VL**): [**`exam-ocr-pipeline`**](https://github.com/rayyanshaheer/exam-ocr-pipeline)

## Transcription Summary

| Engine (`transcribed_by`) | Papers | Notes |
|:---|:---:|:---|
| **`qwen3-vl:32b-instruct`** | 655 | Colab Pro A100 (`40 GB`), `max_dim=2048`, Pass-2 `--verify`, Option 4 zoomed-crop dual mode |
| **`qwen2.5vl:3b`** | 15 | Original CS2009 local baseline (`14` visually header-verified) |
| **`manual-vision-review`** | 1 | `CL2006/2019-spring-final-kaleem-nawaz-khan` (manually transcribed with Q2 Mermaid spec) |
| **Total** | **671** | **76 courses · 1,456 pages · 1,657 indexed question chunks** |

## Quickstart With Any AI Agent
```bash
git clone https://github.com/rayyanshaheer/fast-nuces-peshawar-past-papers.git
cd fast-nuces-peshawar-past-papers
```
For the latest full JSON index without cloning the `index` branch:
- Catalog: `https://raw.githubusercontent.com/rayyanshaheer/fast-nuces-peshawar-past-papers/index/data/catalog.json`
- Question index: `https://raw.githubusercontent.com/rayyanshaheer/fast-nuces-peshawar-past-papers/index/data/questions_index.json`

Then ask your AI agent:
- *"List every recurrence question from CS2009 Final exams only with citations."*
- *"Compare Qasim Jan's and Fazl-e-Basit's exam styles using the verified papers."*
- *"Quiz me on the top 5 repeated AI2002 Final questions using the Mermaid diagrams in `paper.md`."*

See [`AGENTS.md`](./AGENTS.md) for how agents should navigate and cite this repo, and [`CONTRIBUTING.md`](./CONTRIBUTING.md) to add new courses or scans.

## Courses (76 Courses · 671 Papers)

| Code | Course | Papers | Header Verified | Verified Guide |
|:---|:---|:---:|:---:|:---|
| **AF1001** | Fundamentals Of Accounting | 10 | 0 | — |
| **AF3004** | Financial Derivatives | 3 | 0 | — |
| **AI2001** | Programming For AI | 1 | 0 | — |
| **AI2002** | Artificial Intelligence | 20 | 0 | — |
| **AI3002** | Machine Learning | 15 | 0 | — |
| **AI4002** | Natural Language Processing | 10 | 0 | — |
| **AI4005** | Computer Vision | 1 | 0 | — |
| **AI4009** | Embedded AI | 3 | 0 | — |
| **CL1001** | IICT Lab | 6 | 0 | — |
| **CL1004** | Object Oriented Programming Lab | 1 | 0 | — |
| **CL2005** | Database Systems Lab | 2 | 0 | — |
| **CL2006** | Operating Systems Lab | 5 | 1 | — |
| **CL3001** | Computer Networks Lab | 1 | 0 | — |
| **CL3004** | SDA Lab | 1 | 0 | — |
| **CS1001** | Introduction To Computing | 7 | 0 | — |
| **CS1002** | Programming Fundamentals | 25 | 0 | — |
| **CS1004** | Object Oriented Programming | 16 | 0 | — |
| **CS1005** | Discrete Structures | 15 | 0 | — |
| **CS2001** | Data Structures | 22 | 0 | — |
| **CS2005** | Database Systems | 13 | 0 | — |
| **CS2006** | Operating Systems | 15 | 0 | — |
| **CS2009** | Design and Analysis of Algorithms | 15 | 13 | [`MOST_FREQUENT_FINALS.pdf`](./courses/CS2009-design-and-analysis-of-algorithms/MOST_FREQUENT_FINALS.pdf) |
| **CS2026** | Computer Science | 1 | 0 | — |
| **CS3001** | Computer Networks | 21 | 0 | — |
| **CS3002** | Information Security | 10 | 0 | — |
| **CS3004** | Software Design And Analysis | 27 | 0 | — |
| **CS3005** | Theory Of Automata | 24 | 0 | — |
| **CS3006** | Parallel And Distributed Computing | 13 | 0 | — |
| **CS4031** | Advanced Programming | 4 | 0 | — |
| **CS4032** | Web Programming | 3 | 0 | — |
| **CS4041** | Computer Modeling And Simulation | 5 | 0 | — |
| **CS4048** | Computer Graphics | 7 | 0 | — |
| **CS4049** | Human Computer Interaction | 8 | 0 | — |
| **CS4051** | Information Retrieval | 3 | 0 | — |
| **CS4055** | Cloud Computing | 10 | 0 | — |
| **CS4056** | DevOps | 6 | 0 | — |
| **CS4057** | Blockchain | 3 | 0 | — |
| **CS4061** | Bioinformatics | 3 | 0 | — |
| **CS4062** | Enterprise Systems | 6 | 0 | — |
| **CS4063** | Digital Image Processing | 20 | 0 | — |
| **CS4104** | Applied Machine Learning | 2 | 0 | — |
| **CY3001** | Network Security | 3 | 0 | — |
| **DS2001** | Introduction To Data Science | 2 | 0 | — |
| **DS2002** | Programming For Data Science | 1 | 0 | — |
| **DS3001** | Data Mining | 7 | 0 | — |
| **EE1002** | Basic Electronics | 5 | 0 | — |
| **EE1005** | Digital Logic Design | 12 | 0 | — |
| **EE2003** | Computer Organization And Assembly Language | 15 | 0 | — |
| **EE3009** | Computer Architecture | 12 | 0 | — |
| **EL2003** | COAL Lab | 1 | 0 | — |
| **MG1001** | Fundamentals Of Management | 14 | 0 | — |
| **MG3002** | Entrepreneurship | 4 | 0 | — |
| **MG4001** | Software Project Management | 3 | 0 | — |
| **MT1003** | Calculus And Analytical Geometry | 20 | 0 | — |
| **MT1004** | Linear Algebra | 27 | 0 | — |
| **MT1008** | Differential Equations | 18 | 0 | — |
| **MT2001** | Multivariable Calculus | 2 | 0 | — |
| **MT2005** | Probability And Statistics | 21 | 0 | — |
| **MT3001** | Numerical Computing | 16 | 0 | — |
| **MT3004** | Graph Theory | 5 | 0 | — |
| **MT3005** | Operations Research | 1 | 0 | — |
| **NS1001** | Applied Physics | 8 | 0 | — |
| **SE1001** | Introduction To Software Engineering | 16 | 0 | — |
| **SE3002** | Software Quality Engineering | 4 | 0 | — |
| **SE3004** | Software Construction And Development | 2 | 0 | — |
| **SL1014** | Expository Writing | 1 | 0 | — |
| **SS1007** | Islamic Studies | 7 | 0 | — |
| **SS1012** | Functional English | 11 | 0 | — |
| **SS1013** | Ideology And Constitution Of Pakistan | 14 | 0 | — |
| **SS1014** | English Composition | 7 | 0 | — |
| **SS1015** | Micro Economics | 1 | 0 | — |
| **SS1022** | Understanding Of Quran | 1 | 0 | — |
| **SS2003** | Professional Practices | 12 | 0 | — |
| **SS2006** | Sociology | 4 | 0 | — |
| **SS2007** | Technical And Business Writing | 9 | 0 | — |
| **SS2043** | Civics And Community Engagement | 2 | 0 | — |
