#!/usr/bin/env python3
"""ci-standards —— 代码规范契约与体量度量（v10 standards 阶段）。

用法：
    python3 ci-standards.py --mode advisory --stacks dotnet,node,python,go
    python3 ci-standards.py --mode enforce --stacks go --baseline docs/rules/size-baseline.json

行为：
    1. 配置契约：按栈校验仓库必须存在的规范配置与关键规则（缺配置=错误，缺推荐项=警告）。
    2. 体量度量：按语言统计有效行，套用语言册阈值；超软阈值未登记基线、基线增长、超硬上限=错误。
    3. advisory 恒以 0 退出，enforce 有错误以 1 退出；均输出 GitHub annotation。

退出码：
    0 = 通过 / advisory；1 = enforce 下存在错误；2 = 参数或基线格式错误。
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from dataclasses import dataclass
from pathlib import Path

# 语言册阈值（有效行）：软, 硬
CAPS: dict[str, tuple[int, int]] = {
    ".cs": (400, 800),
    ".go": (500, 1000),
    ".py": (400, 800),
    ".ts": (300, 600),
    ".tsx": (300, 600),
    ".js": (300, 600),
    ".jsx": (300, 600),
    ".mjs": (300, 600),
    ".cjs": (300, 600),
    ".vue": (250, 500),
}

STACK_EXTS: dict[str, set[str]] = {
    "dotnet": {".cs"},
    "go": {".go"},
    "python": {".py"},
    "node": {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".vue"},
}

EXEMPT_DIRS = {
    ".git",
    ".ci-standards",
    "node_modules",
    "obj",
    "bin",
    "dist",
    "build",
    "vendor",
    "migrations",
    "__snapshots__",
    "fixtures",
    "testdata",
    "generated",
}

EXEMPT_SUFFIXES = (".g.cs", ".designer.cs", ".pb.go", ".d.ts", ".min.js")

GENERATED_MARKERS = ("code generated", "do not edit", "@generated", "自动生成")


@dataclass
class Finding:
    level: str  # error | warning | notice
    check: str
    message: str
    file: str | None = None


class Report:
    def __init__(self, mode: str) -> None:
        self.mode = mode
        self.errors = 0
        self.warnings = 0
        self.notices = 0

    def add(self, f: Finding) -> None:
        if f.level == "error" and self.mode == "advisory":
            f.level = "warning"
        if f.level == "error":
            self.errors += 1
            prefix = "::error"
        elif f.level == "warning":
            self.warnings += 1
            prefix = "::warning"
        else:
            self.notices += 1
            prefix = "::notice"
        loc = f" file={f.file},line=1" if f.file else ""
        print(f"{prefix}{loc},title=standards/{f.check}::{f.message}")
        print(f"  [{f.check}] {f.message}")

    def summary(self) -> int:
        print(
            f"standards 摘要：error={self.errors} warning={self.warnings} "
            f"notice={self.notices} mode={self.mode}"
        )
        if self.mode == "enforce" and self.errors:
            return 1
        return 0


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def find_first(root: Path, names: tuple[str, ...]) -> Path | None:
    for name in names:
        p = root / name
        if p.is_file():
            return p
    return None


def parse_pyproject(path: Path) -> dict:
    try:
        import tomllib  # Python 3.11+
    except ImportError:
        return {}
    try:
        return tomllib.loads(read_text(path))
    except Exception:
        return {}


def select_values(doc: dict) -> list[str]:
    select = (
        doc.get("tool", {})
        .get("ruff", {})
        .get("lint", {})
        .get("select", [])
    )
    if isinstance(select, str):
        return [select]
    if isinstance(select, list):
        return [str(x) for x in select]
    return []


def check_python(root: Path, report: Report) -> None:
    pyproject = root / "pyproject.toml"
    if not pyproject.is_file():
        report.add(Finding("error", "contract", "python：缺 pyproject.toml（PEP 621）", "pyproject.toml"))
        return
    doc = parse_pyproject(pyproject)
    select = select_values(doc)
    if not select:
        report.add(Finding("error", "contract", "python：ruff 未配置 lint.select", "pyproject.toml"))
    else:
        if "N" not in select:
            report.add(Finding("error", "contract", "python：ruff select 缺命名规则集 N", "pyproject.toml"))
        if "C901" not in select and "C90" not in select:
            report.add(Finding("error", "contract", "python：ruff select 缺复杂度规则 C901", "pyproject.toml"))
        if not any(x in select for x in ("PLR", "PLR0912", "PLR0913", "PLR0915")):
            report.add(Finding("warning", "contract", "python：ruff 未启用 PLR 体量规则（PLR0912/0913/0915）", "pyproject.toml"))
    mccabe = doc.get("tool", {}).get("ruff", {}).get("lint", {}).get("mccabe", {})
    max_cx = mccabe.get("max-complexity")
    if max_cx is None:
        report.add(Finding("error", "contract", "python：缺 [tool.ruff.lint.mccabe].max-complexity", "pyproject.toml"))
    elif int(max_cx) > 10:
        report.add(Finding("error", "contract", f"python：max-complexity={max_cx} 超过 10", "pyproject.toml"))
    if not doc.get("tool", {}).get("mypy"):
        report.add(Finding("warning", "contract", "python：缺 [tool.mypy] 配置", "pyproject.toml"))


def check_node(root: Path, report: Report) -> None:
    if not (root / "package.json").is_file():
        report.add(Finding("error", "contract", "node：缺 package.json", "package.json"))
    if not (root / "tsconfig.json").is_file():
        report.add(Finding("error", "contract", "node：缺 tsconfig.json（strict 类型检查）", "tsconfig.json"))
    eslint = find_first(root, ("eslint.config.js", "eslint.config.mjs", "eslint.config.cjs", ".eslintrc", ".eslintrc.js", ".eslintrc.cjs", ".eslintrc.json", ".eslintrc.yml", ".eslintrc.yaml"))
    if eslint is None:
        report.add(Finding("error", "contract", "node：缺 ESLint 配置", "eslint.config.js"))
    else:
        text = read_text(eslint)
        for token, label in (
            ("naming-convention", "命名规则 naming-convention"),
            ("max-lines", "体量规则 max-lines"),
            ("complexity", "复杂度规则 complexity"),
        ):
            if token not in text:
                report.add(Finding("warning", "contract", f"node：ESLint 配置未见 {label}", eslint.name))
    prettier = find_first(root, (".prettierrc", ".prettierrc.json", ".prettierrc.js", ".prettierrc.cjs", "prettier.config.js", "prettier.config.cjs"))
    if prettier is None:
        report.add(Finding("warning", "contract", "node：缺 Prettier 配置", "prettier.config.js"))


def check_dotnet(root: Path, report: Report) -> None:
    editorconfig = root / ".editorconfig"
    if not editorconfig.is_file():
        report.add(Finding("error", "contract", "dotnet：缺 .editorconfig（命名样式与分析器严重度）", ".editorconfig"))
    elif "dotnet_naming_rule" not in read_text(editorconfig):
        report.add(Finding("error", "contract", "dotnet：.editorconfig 未定义 dotnet_naming_rule 命名样式", ".editorconfig"))
    props = root / "Directory.Build.props"
    if not props.is_file() or "TreatWarningsAsErrors" not in read_text(props):
        report.add(Finding("warning", "contract", "dotnet：Directory.Build.props 未见 TreatWarningsAsErrors", "Directory.Build.props"))
    if not (root / "global.json").is_file():
        report.add(Finding("warning", "contract", "dotnet：缺 global.json（SDK 精确钉版）", "global.json"))
    globalconfig = root / ".globalconfig"
    ca_text = read_text(editorconfig) + read_text(globalconfig)
    if "CA1707" not in ca_text or "CA1709" not in ca_text:
        report.add(Finding("warning", "contract", "dotnet：未显式启用 CA1707/CA1709 命名分析器", ".editorconfig"))


def check_go(root: Path, report: Report) -> None:
    if not (root / "go.mod").is_file():
        report.add(Finding("error", "contract", "go：缺 go.mod", "go.mod"))
        return
    golangci = find_first(root, (".golangci.yml", ".golangci.yaml"))
    if golangci is None:
        report.add(Finding("error", "contract", "go：缺 .golangci.yml（命名/体量机械检查依赖它）", ".golangci.yml"))
        return
    text = read_text(golangci)
    for token, label in (
        ("funlen", "函数体量 funlen"),
        ("gocognit", "认知复杂度 gocognit"),
        ("nestif", "嵌套深度 nestif"),
    ):
        if token not in text:
            report.add(Finding("warning", "contract", f"go：.golangci 未见 {label}", ".golangci.yml"))
    if "revive" not in text and "var-naming" not in text:
        report.add(Finding("warning", "contract", "go：.golangci 未见命名规则 revive/var-naming", ".golangci.yml"))


CONTRACTS = {
    "python": check_python,
    "node": check_node,
    "dotnet": check_dotnet,
    "go": check_go,
}


def effective_lines(path: Path) -> int:
    suffix = path.suffix.lower()
    in_block: str | None = None
    count = 0
    for raw in read_text(path).splitlines():
        s = raw.strip()
        if not s:
            continue
        if in_block:
            if in_block in s:
                in_block = None
            continue
        if s.startswith("<!--"):
            if "-->" not in s:
                in_block = "-->"
            continue
        if s.startswith("/*"):
            if "*/" not in s:
                in_block = "*/"
            continue
        if s.startswith("//"):
            continue
        if suffix == ".py" and s.startswith("#"):
            continue
        count += 1
    return count


def is_exempt(path: Path, root: Path) -> bool:
    rel = path.relative_to(root)
    if any(part.lower() in EXEMPT_DIRS for part in rel.parts[:-1]):
        return True
    name = path.name.lower()
    if name.endswith(EXEMPT_SUFFIXES):
        return True
    if name.endswith("_test.go"):
        return True
    head = "\n".join(read_text(path).splitlines()[:5]).lower()
    return any(marker in head for marker in GENERATED_MARKERS)


def load_baseline(path: Path, report: Report) -> dict[str, int]:
    if not path.is_file():
        report.add(Finding("notice", "baseline", f"无基线文件 {path.as_posix()}——超软阈值文件将逐项报告"))
        return {}
    try:
        data = json.loads(read_text(path))
    except json.JSONDecodeError as exc:
        report.add(Finding("error", "baseline", f"基线 JSON 解析失败：{exc}", path.name))
        return {}
    files = data.get("files", {})
    if not isinstance(files, dict):
        report.add(Finding("error", "baseline", "基线格式错误：files 必须是对象", path.name))
        return {}
    out: dict[str, int] = {}
    for k, v in files.items():
        if not isinstance(v, int) or v < 0:
            report.add(Finding("error", "baseline", f"基线值非法：{k}={v!r}", path.name))
            continue
        out[str(k).replace("\\", "/")] = v
    return out


def metrics(root: Path, stacks: set[str], baseline: dict[str, int], report: Report) -> None:
    exts: set[str] = set()
    for stack in stacks:
        exts |= STACK_EXTS.get(stack, set())
    measured: dict[str, int] = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d.lower() not in EXEMPT_DIRS]
        for name in filenames:
            path = Path(dirpath) / name
            if path.suffix.lower() not in exts:
                continue
            if is_exempt(path, root):
                continue
            rel = path.relative_to(root).as_posix()
            measured[rel] = effective_lines(path)

    for rel, lines in sorted(measured.items()):
        soft, hard = CAPS.get(Path(rel).suffix.lower(), (500, 1000))
        base = baseline.get(rel)
        if lines > hard:
            if base is None:
                report.add(Finding("error", "size", f"{rel}：有效行 {lines} 超硬上限 {hard}，且未登记基线", rel))
            elif lines > base:
                report.add(Finding("error", "size", f"{rel}：有效行 {lines} 超过基线 {base}（只降不升）", rel))
            else:
                report.add(Finding("warning", "size", f"{rel}：存量债务 {lines} 行（硬上限 {hard}），需拆分", rel))
        elif lines > soft:
            if base is None:
                report.add(Finding("error", "size", f"{rel}：有效行 {lines} 超软阈值 {soft}，未登记基线", rel))
            elif lines > base:
                report.add(Finding("error", "size", f"{rel}：有效行 {lines} 超过基线 {base}（只降不升）", rel))
            elif lines < base:
                report.add(Finding("notice", "size", f"{rel}：有效行降至 {lines}，可下调基线 {base}", rel))
        elif base is not None and lines < base:
            report.add(Finding("notice", "size", f"{rel}：有效行降至 {lines}，可下调基线 {base}", rel))

    for rel, base in sorted(baseline.items()):
        if rel not in measured:
            report.add(Finding("warning", "baseline", f"{rel}：基线条目对应文件不存在或已豁免", rel))

    report.add(Finding("notice", "size", f"扫描 {len(measured)} 个文件，栈：{','.join(sorted(stacks)) or 'all'}"))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("advisory", "enforce"), default="advisory")
    ap.add_argument("--stacks", default="")
    ap.add_argument("--root", default=".")
    ap.add_argument("--baseline", default="docs/rules/size-baseline.json")
    ap.add_argument("--dotnet-dir", default="")
    ap.add_argument("--node-dir", default="")
    ap.add_argument("--python-dir", default="")
    ap.add_argument("--go-dir", default="")
    args = ap.parse_args()

    # Windows runner 的控制台编码可能是 cp1252；中文 annotation 会触发 UnicodeEncodeError。
    # 统一 UTF-8 输出，保证 advisory 不会因日志编码把 job 打红。
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"::error::root 不存在：{root}", file=sys.stderr)
        return 2

    stack_dirs = {
        "dotnet": args.dotnet_dir,
        "node": args.node_dir,
        "python": args.python_dir,
        "go": args.go_dir,
    }

    stacks = {s.strip() for s in args.stacks.split(",") if s.strip()}
    unknown = stacks - set(STACK_EXTS)
    if unknown:
        print(f"::error::未知 stack：{','.join(sorted(unknown))}", file=sys.stderr)
        return 2
    if not stacks:
        stacks = set(STACK_EXTS)

    report = Report(args.mode)
    try:
        for stack in sorted(stacks):
            project = root / (stack_dirs.get(stack) or ".")
            if not project.is_dir():
                report.add(Finding("error", "contract", f"{stack}：工程目录不存在 {project}"))
                continue
            CONTRACTS[stack](project, report)
        baseline_path = Path(args.baseline)
        if not baseline_path.is_absolute():
            baseline_path = root / baseline_path
        metrics(root, stacks, load_baseline(baseline_path, report), report)
    except Exception as exc:  # advisory 下工具异常不得阻断 CI；enforce 下按错误处理
        report.add(Finding("error", "tool", f"standards 工具异常：{type(exc).__name__}: {exc}"))
    return report.summary()


if __name__ == "__main__":
    sys.exit(main())
