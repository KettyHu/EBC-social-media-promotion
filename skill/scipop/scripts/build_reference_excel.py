#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Reference workbook builder / 文献对照清单生成器  v1.0
=====================================================

把结构化的文献核对清单（JSON）发布成一份给作者核对的对照表：
优先 .xlsx（openpyxl），无 openpyxl 时降级为 .csv（utf-8-sig，Excel 可直接打开）。

与 science-track.md §5 列定义对齐。脚本只做整理与排版，不检索文献、不生成
论文链接或原文语句；任何来源信息必须来自真实检索结果。

用法
----
    python build_reference_excel.py -i references.json -o reference-主题.xlsx
    python build_reference_excel.py -i references.json -o reference-主题.csv --csv
    python build_reference_excel.py -i references.json --json
    python build_reference_excel.py --selftest

JSON 结构
---------
    {
      "topic": "luminol",
      "references": [
        {
          "ref_id": "R1",
          "platform": "公众号",
          "post_title": "...",
          "claim": "社媒语句（被支撑的原句）",
          "matched_paper": "论文标题",
          "authors": "作者（前三位 + et al.）",
          "year": "2021",
          "journal": "期刊名",
          "pmid": "", "pmcid": "", "doi": "",
          "source_url": "https://pubmed.ncbi.nlm.nih.gov/...",
          "original_sentence": "原文相符句子（直接引用）",
          "match_note": "直接支持 / 间接支持 / 背景来源",
          "suggested_reference": "候选参考方向 / 检索式（缺参考时填写）",
          "verification_status": "verified"
        }
      ]
    }

退出码：0=成功；1=清单校验不通过；2=参数 / IO / 解析错误。
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

COLUMNS = [
    ("ref_id", "编号"),
    ("platform", "平台"),
    ("post_title", "对应标题"),
    ("claim", "社媒语句"),
    ("matched_paper", "匹配论文"),
    ("authors", "作者"),
    ("year", "年份"),
    ("journal", "期刊"),
    ("pmid", "PMID"),
    ("pmcid", "PMCID"),
    ("doi", "DOI"),
    ("source_url", "原文链接"),
    ("original_sentence", "原文相符语句"),
    ("match_note", "支持方式"),
    ("suggested_reference", "候选参考方向"),
    ("verification_status", "核对状态"),
]

REQUIRED_CORE = ["ref_id", "claim", "verification_status"]
REQUIRED_RESOLVED = ["matched_paper", "source_url", "original_sentence"]
VALID_STATUS = {"verified", "partial", "unverified", "conflict"}


def load_manifest(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"error: input not found: {path}", file=sys.stderr)
        sys.exit(2)
    except json.JSONDecodeError as exc:
        print(f"error: invalid JSON: {exc}", file=sys.stderr)
        sys.exit(2)
    if not isinstance(data, dict) or not isinstance(data.get("references"), list):
        print("error: manifest must be an object with a 'references' list", file=sys.stderr)
        sys.exit(2)
    return data


def validate(rows: list[dict]) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    for i, row in enumerate(rows, start=1):
        rid = str(row.get("ref_id", "")).strip() or f"row#{i}"
        status = str(row.get("verification_status", "")).strip()
        for field in REQUIRED_CORE:
            if not str(row.get(field, "")).strip():
                errors.append(f"{rid}: missing required field '{field}'")
        if status in {"verified", "partial"}:
            for field in REQUIRED_RESOLVED:
                if not str(row.get(field, "")).strip():
                    errors.append(f"{rid}: resolved row misses field '{field}'")
        if status and status not in VALID_STATUS:
            errors.append(f"{rid}: invalid status '{status}' (allowed: {sorted(VALID_STATUS)})")
        if rid in seen:
            errors.append(f"{rid}: duplicate ref_id")
        seen.add(rid)
    return errors


def write_csv(rows: list[dict], out: Path) -> None:
    with out.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([label for _, label in COLUMNS])
        for row in rows:
            writer.writerow([str(row.get(key, "")) for key, _ in COLUMNS])


def write_xlsx(rows: list[dict], out: Path) -> None:
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Alignment, Font, PatternFill
    except ImportError:
        print("error: openpyxl not installed; use --csv or install openpyxl", file=sys.stderr)
        sys.exit(2)

    wb = Workbook()
    ws = wb.active
    ws.title = "references"

    header_fill = PatternFill("solid", fgColor="1F4E79")
    header_font = Font(bold=True, color="FFFFFF")
    ws.append([label for _, label in COLUMNS])
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(vertical="center", wrap_text=True)

    widths = [8, 10, 18, 34, 30, 18, 7, 18, 12, 12, 16, 30, 40, 12, 24, 12]
    for idx, width in enumerate(widths, start=1):
        ws.column_dimensions[chr(64 + idx) if idx <= 26 else "A"].width = width

    for row in rows:
        ws.append([str(row.get(key, "")) for key, _ in COLUMNS])
    for r in ws.iter_rows(min_row=2):
        for cell in r:
            cell.alignment = Alignment(vertical="top", wrap_text=True)

    ws.freeze_panes = "A2"
    wb.save(out)


def selftest() -> int:
    sample = {
        "topic": "selftest",
        "references": [
            {
                "ref_id": "R1", "platform": "公众号", "post_title": "t",
                "claim": "c", "matched_paper": "p", "authors": "a",
                "year": "2020", "journal": "j", "pmid": "1", "pmcid": "",
                "doi": "", "source_url": "https://pubmed.ncbi.nlm.nih.gov/1/",
                "original_sentence": "s", "match_note": "直接支持",
                "verification_status": "verified",
            }
        ],
    }
    errs = validate(sample["references"])
    assert not errs, errs
    bad = {"references": [{"ref_id": "R2", "verification_status": "nope"}]}
    assert validate(bad["references"]), "expected validation errors"
    print("selftest OK — build_reference_excel v1.0")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Build the reference workbook for a social-media pack")
    ap.add_argument("-i", "--input", help="references.json")
    ap.add_argument("-o", "--output", help="output .xlsx or .csv path")
    ap.add_argument("--csv", action="store_true", help="force CSV output")
    ap.add_argument("--json", action="store_true", help="print JSON report")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()

    if args.selftest:
        return selftest()

    if not args.input or not args.output:
        print("error: -i and -o are required (unless --selftest)", file=sys.stderr)
        return 2

    manifest = load_manifest(Path(args.input))
    rows = manifest["references"]
    errors = validate(rows)
    if errors:
        for e in errors:
            print(f"error: {e}", file=sys.stderr)
        return 1

    out = Path(args.output)
    if args.csv or out.suffix.lower() == ".csv":
        write_csv(rows, out)
    else:
        write_xlsx(rows, out)

    if args.json:
        print(json.dumps({"rows": len(rows), "output": str(out), "status": "ok"},
                         ensure_ascii=False))
    else:
        print(f"built {out} — {len(rows)} reference row(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
