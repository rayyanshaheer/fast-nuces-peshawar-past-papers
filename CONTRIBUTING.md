# Contributing

1. **Raw images go in `fast-nuces-peshawar-past-papers-scans`** (compressed JPEG, max 2000 px, quality 85). Never commit raw phone photos to this repo.
2. **Process locally** using `exam-ocr-pipeline` (do not run heavy OCR/VLM models in GitHub Actions).
3. Add the paper folder under `courses/<CODE>-<slug>/papers/<year>-<sem>-<exam>-<instructor>/` containing:
   - `meta.yaml`
   - `paper.md`
   - `paper.pdf` (optional: `paper.tex` & `figures/`)
4. Run `python3 scripts/validate_and_index.py` before opening a PR.
5. Check printed headers carefully and set `printed_header_verified: true` only after visually confirming against the scan.
