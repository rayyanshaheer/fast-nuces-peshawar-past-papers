"""Validate all course/paper meta.yaml files and rebuild data/catalog.json and
data/questions_index.json. Zero external dependencies (Python 3.10+ stdlib only)
so GitHub Actions completes in <5 seconds.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parent.parent
COURSES_DIR = ROOT / "courses"
DATA_DIR = ROOT / "data"

REQUIRED_META_KEYS = {
    "course", "title", "campus", "slug", "semester", "exam",
    "instructors", "pages", "printed_header_verified", "transcribed_by",
}


def parse_simple_yaml(text: str) -> Dict[str, Any]:
    """Minimal safe parser for our standardized flat meta.yaml files."""
    data: Dict[str, Any] = {}
    current_list_key: str | None = None
    for raw_line in text.splitlines():
        line = raw_line.rstrip()
        if not line.strip() or line.strip().startswith("#"):
            continue
        if line.startswith("  - ") and current_list_key:
            data.setdefault(current_list_key, []).append(line[4:].strip().strip('"'))
            continue
        current_list_key = None
        if ":" not in line:
            continue
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()
        if val == "":
            data[key] = []
            current_list_key = key
        elif val.lower() == "null":
            data[key] = None
        elif val.lower() == "true":
            data[key] = True
        elif val.lower() == "false":
            data[key] = False
        elif val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            data[key] = [x.strip().strip('"').strip("'") for x in inner.split(",") if x.strip()] if inner else []
        elif re.fullmatch(r"-?\d+", val):
            data[key] = int(val)
        else:
            data[key] = val.strip('"')
    return data


_Q_SPLIT_RE = re.compile(r"(?=^(?:#{2,4}\s*(?:Question|Q\.?\s*\d+)|Q\.?\s*\d+[\):\.]|Question\s+\d+:))", re.MULTILINE | re.IGNORECASE)


def extract_question_chunks(md_text: str, meta: Dict[str, Any], rel_md: str) -> List[Dict[str, Any]]:
    parts = [p.strip() for p in _Q_SPLIT_RE.split(md_text) if p.strip()]
    chunks: List[Dict[str, Any]] = []
    for p in parts:
        first_line = p.splitlines()[0].strip()
        if not re.match(r"^(?:#{2,4}\s*)?(?:Question|Q\.?)\s*\d+", first_line, re.IGNORECASE):
            continue
        m = re.search(r"(?:Question|Q\.?)\s*\d+[a-z]?", first_line, re.IGNORECASE)
        label = m.group(0) if m else first_line[:24]
        chunks.append({
            "course": meta.get("course"),
            "paper_slug": meta.get("slug"),
            "year": meta.get("year"),
            "semester": meta.get("semester"),
            "exam": meta.get("exam"),
            "instructors": meta.get("instructors", []),
            "printed_header_verified": meta.get("printed_header_verified", False),
            "label": label,
            "path": rel_md,
            "snippet": re.sub(r"\s+", " ", p)[:600],
        })
    return chunks


def main() -> int:
    errors: List[str] = []
    courses_out: List[Dict[str, Any]] = []
    questions_out: List[Dict[str, Any]] = []

    if not COURSES_DIR.exists():
        print("ERROR: courses/ directory missing", file=sys.stderr)
        return 1

    for course_dir in sorted([d for d in COURSES_DIR.iterdir() if d.is_dir()]):
        papers_dir = course_dir / "papers"
        if not papers_dir.exists():
            errors.append(f"{course_dir.name}: missing papers/ directory")
            continue

        course_papers: List[Dict[str, Any]] = []
        for pdir in sorted([d for d in papers_dir.iterdir() if d.is_dir()]):
            meta_p = pdir / "meta.yaml"
            md_p = pdir / "paper.md"
            if not meta_p.exists():
                errors.append(f"{pdir.relative_to(ROOT)}: missing meta.yaml")
                continue
            if not md_p.exists():
                errors.append(f"{pdir.relative_to(ROOT)}: missing paper.md")
                continue

            meta = parse_simple_yaml(meta_p.read_text(encoding="utf-8"))
            missing = sorted(REQUIRED_META_KEYS - set(meta.keys()))
            if missing:
                errors.append(f"{meta_p.relative_to(ROOT)}: missing keys {missing}")
                continue

            rel_md = md_p.relative_to(ROOT).as_posix()
            tx = str(meta.get("transcribed_by", "")).lower()
            entry = {
                **{k: v for k, v in meta.items() if k != "sha256"},
                "status": "vlm" if "qwen" in tx else "legacy_ocr",
                "page_hashes_count": len(meta.get("sha256", [])) if isinstance(meta.get("sha256"), list) else 0,
                "paper_md": rel_md,
                "paper_pdf": (pdir / "paper.pdf").relative_to(ROOT).as_posix() if (pdir / "paper.pdf").exists() else None,
                "paper_tex": (pdir / "paper.tex").relative_to(ROOT).as_posix() if (pdir / "paper.tex").exists() else None,
            }
            course_papers.append(entry)

            md_text = md_p.read_text(encoding="utf-8")
            questions_out.extend(extract_question_chunks(md_text, meta, rel_md))

        courses_out.append({
            "course_slug": course_dir.name,
            "paper_count": len(course_papers),
            "verified_count": sum(1 for p in course_papers if p.get("printed_header_verified")),
            "papers": course_papers,
        })

    if errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    catalog = {
        "repository": "fast-nuces-peshawar-past-papers",
        "course_count": len(courses_out),
        "total_papers": sum(c["paper_count"] for c in courses_out),
        "total_indexed_questions": len(questions_out),
        "courses": courses_out,
    }
    (DATA_DIR / "catalog.json").write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (DATA_DIR / "questions_index.json").write_text(json.dumps(questions_out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"VALIDATED OK: {catalog['course_count']} course(s), {catalog['total_papers']} paper(s), {catalog['total_indexed_questions']} indexed question chunk(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
