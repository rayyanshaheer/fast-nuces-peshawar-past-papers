# Contributing

1. **Raw images go in `fast-nuces-peshawar-past-papers-scans`** (compressed JPEG, max 2000 px, quality 85, EXIF-oriented). Never commit raw phone photos to this repo.
2. **Process via `exam-ocr-pipeline` (do not run heavy OCR/VLM models in GitHub Actions):**
   - **Recommended (highest accuracy):** [`notebooks/colab_worker.ipynb`](https://github.com/rayyanshaheer/exam-ocr-pipeline/blob/main/notebooks/colab_worker.ipynb) on Colab/Kaggle GPU — auto-selects **`qwen3-vl` Instruct** (`32b-instruct` on A100/G4, `30b-a3b-instruct` on L4, `8b-instruct` on T4) with `--verify` and course-batched PRs (`ocr/<course_slug>/batch`).
   - **Local Docker / PC:** `./start.sh` or `start.bat` (auto-selects **`qwen3-vl:4b-instruct`** on CPU, **`qwen3-vl:8b-instruct`** on ≥5.25 GB usable VRAM, **`qwen3-vl:30b-a3b-instruct`** on ≥22 GB, or **`qwen3-vl:32b-instruct`** on ≥38 GB).
3. Each paper folder lives under `courses/<CODE>-<slug>/papers/<year>-<sem>-<exam>-<instructor>/` containing:
   - `meta.yaml`
   - `paper.md` (with AI-readable Mermaid/coordinate diagram specs inside `<details><summary>Diagram data (AI-readable)</summary>…</details>` and `[SHADED]` table markers where applicable)
   - `paper.pdf` (print-ready XeLaTeX PDF; `<details>` blocks stripped)
   - `assets/fig_pXX_YY.png` (optional cropped diagram images)
4. Run `python3 scripts/validate_and_index.py` before opening a PR (CI runs it on every PR and publishes the live `data/catalog.json` and `data/questions_index.json` to the **`index` branch** sequentially via `concurrency:`).
5. After merging, run `exam-ocr sync-scans --dry-run` (then live) to rename vault scans in `fast-nuces-peshawar-past-papers-scans` to Option A canonical filenames (`<canonical_slug>_page_XX.jpg`) and check for any duplicate `source_scan_slug` collisions.
6. Check printed headers carefully and set `printed_header_verified: true` only after visually confirming against the scan.
