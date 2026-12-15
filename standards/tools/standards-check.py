#!/usr/bin/env python3
"""standards-check —— 规范册结构、编号登记与叙事禁用自检。

用法：
    python standards-check.py             # 校验（默认）
    python standards-check.py --write     # 按正文同步 registry.json（保留既有 status）

校验项：
    1. 规范册元数据块（> **文档类型**）
    2. 规则索引表与 `### <ID>` 正文一一对应
    3. 编号格式合法、全局唯一、前缀与册所属区域一致
    4. registry.json 与正文一致（正文有而登记缺失 = 失败）
    5. 规范正文禁止日期与过程叙事词
    6. 相对 .md 链接可达
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry.json"

# 区域前缀 → 册目录（core 按文件名，lang 按语言包整体）
CORE_AREAS = {
    "architecture.md": "ARCH",
    "development.md": "DEV",
    "coding.md": "CODE",
    "complexity.md": "CMP",
    "testing.md": "TEST",
    "review.md": "REV",
    "security.md": "SEC",
    "performance.md": "PERF",
    "documentation.md": "DOC",
    "ops.md": "OPS",
    "branching.md": "BR",
}
LANG_AREAS = {
    "csharp": "CS",
    "typescript": "TS",
    "python": "PY",
    "go": "GO",
}

ID_RE = re.compile(r"\b([A-Z]{2,4})-(\d{3})\b")
INDEX_ROW = re.compile(r"^\|\s*([A-Z]{2,4}-\d{3})\s*\|\s*(MUST NOT|MUST|SHOULD|MAY)\s*\|")
HEADING = re.compile(r"^###\s+([A-Z]{2,4}-\d{3})\s+(.+?)\s*$")
META = re.compile(r"^>\s*\*\*文档类型\*\*")
LINK = re.compile(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)")
DATE = re.compile(r"\b20\d{2}-\d{2}-\d{2}\b")
# 只拦"叙事性"用法：A→B 对比句式。"禁止修复前后对比"这类条款不算。
NARRATIVE = re.compile(r"(修复前|优化前).{0,20}(修复后|优化后)")
FORBIDDEN = ("实锤", "判例链", "变更记录：", "本次修改")


def spec_files() -> list[tuple[Path, str]]:
    """返回 (文件, 期望区域前缀)。"""
    out: list[tuple[Path, str]] = []
    core = ROOT / "core"
    if core.is_dir():
        for p in sorted(core.glob("*.md")):
            if p.name in CORE_AREAS:
                out.append((p, CORE_AREAS[p.name]))
    lang = ROOT / "lang"
    if lang.is_dir():
        for pack, area in LANG_AREAS.items():
            d = lang / pack
            if not d.is_dir():
                continue
            for p in sorted(d.glob("*.md")):
                if p.name != "README.md":
                    out.append((p, area))
    return out


def parse_volume(path: Path) -> tuple[list[tuple[str, str, str]], list[tuple[str, str]]]:
    """返回 (索引表条目 [id, level, summary], 正文标题 [id, title])。"""
    rows: list[tuple[str, str, str]] = []
    heads: list[tuple[str, str]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = INDEX_ROW.match(line)
        if m:
            cols = [c.strip() for c in line.strip().strip("|").split("|")]
            rows.append((m.group(1), m.group(2), cols[2] if len(cols) > 2 else ""))
        h = HEADING.match(line)
        if h:
            heads.append((h.group(1), h.group(2)))
    return rows, heads


def check_links(path: Path) -> list[str]:
    errs: list[str] = []
    text = path.read_text(encoding="utf-8")
    for target in LINK.findall(text):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        resolved = (path.parent / target).resolve()
        if not resolved.exists():
            errs.append(f"{path.relative_to(ROOT)}: 链接不可达 -> {target}")
    return errs


def load_registry() -> dict:
    if not REGISTRY.exists():
        return {"version": 1, "areas": {}, "rules": []}
    return json.loads(REGISTRY.read_text(encoding="utf-8"))


def write_registry(rules: list[dict]) -> None:
    old = {r["id"]: r for r in load_registry().get("rules", [])}
    merged = []
    for r in rules:
        prev = old.get(r["id"], {})
        merged.append({**r, "status": prev.get("status", "ACTIVE")})
    data = {
        "version": 1,
        "note": "规则编号注册表：全组织唯一、永不复用。由 standards-check --write 维护；status 手工维护。",
        "areas": {
            "ARCH": "core/architecture.md",
            "DEV": "core/development.md",
            "CODE": "core/coding.md",
            "CMP": "core/complexity.md",
            "TEST": "core/testing.md",
            "REV": "core/review.md",
            "SEC": "core/security.md",
            "PERF": "core/performance.md",
            "DOC": "core/documentation.md",
            "OPS": "core/ops.md",
            "CS": "lang/csharp",
            "TS": "lang/typescript",
            "PY": "lang/python",
            "GO": "lang/go",
        },
        "rules": merged,
    }
    REGISTRY.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"registry.json 已同步：{len(merged)} 条")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="按正文同步 registry.json")
    args = ap.parse_args()

    errors: list[str] = []
    collected: list[dict] = []
    seen: dict[str, str] = {}

    files = spec_files()
    if not files:
        print("standards-check: 未发现规范册", file=sys.stderr)
        return 2

    for path, area in files:
        rel = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()

        if not any(META.match(line) for line in lines):
            errors.append(f"{rel}: 缺少元数据块（> **文档类型**）")
        meta_line = next((line for line in lines if META.match(line)), "")
        is_registry = "注册表" in meta_line

        for line_no, line in enumerate(lines, 1):
            if DATE.search(line):
                errors.append(f"{rel}:{line_no}: 规范正文出现日期（叙事归判例/台账）")
            if NARRATIVE.search(line):
                errors.append(f"{rel}:{line_no}: 规范正文出现前后对比句式（叙事归判例）")
            for word in FORBIDDEN:
                if word in line:
                    errors.append(f"{rel}:{line_no}: 规范正文出现叙事词「{word}」")

        rows, heads = parse_volume(path)
        row_ids = [r[0] for r in rows]
        head_ids = [h[0] for h in heads]

        if is_registry:
            # 注册表只查元数据/叙事/链接，不要求规则索引结构
            errors.extend(check_links(path))
            continue

        if not rows:
            errors.append(f"{rel}: 未解析到规则索引表")
        if set(row_ids) != set(head_ids):
            only_rows = sorted(set(row_ids) - set(head_ids))
            only_heads = sorted(set(head_ids) - set(row_ids))
            if only_rows:
                errors.append(f"{rel}: 索引有而正文缺失 {only_rows}")
            if only_heads:
                errors.append(f"{rel}: 正文有而索引缺失 {only_heads}")

        for rid in row_ids:
            rid_area = rid.split("-")[0]
            if rid_area != area:
                errors.append(f"{rel}: 编号 {rid} 前缀与册区域 {area} 不一致")
            if rid in seen:
                errors.append(f"{rel}: 编号 {rid} 与 {seen[rid]} 重复")
            seen[rid] = rel

        head_titles = dict(heads)
        for rid, level, summary in rows:
            collected.append(
                {
                    "id": rid,
                    "level": level,
                    "title": head_titles.get(rid, summary),
                    "volume": rel,
                }
            )

        errors.extend(check_links(path))

    if args.write:
        write_registry(collected)
        return 0

    reg = load_registry()
    registered = {r["id"]: r for r in reg.get("rules", [])}
    doc_ids = {r["id"] for r in collected}
    for rid in sorted(doc_ids - set(registered)):
        errors.append(f"registry.json: 正文编号 {rid} 未登记")
    for rid in sorted(set(registered) - doc_ids):
        if registered[rid].get("status") != "DEPRECATED":
            errors.append(f"registry.json: 登记编号 {rid} 在正文中不存在（非 DEPRECATED）")

    if errors:
        print(f"standards-check 失败：{len(errors)} 项", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(f"standards-check 通过：{len(files)} 册，{len(doc_ids)} 条规则")
    return 0


if __name__ == "__main__":
    sys.exit(main())