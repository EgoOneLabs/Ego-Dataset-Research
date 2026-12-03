#!/usr/bin/env python3
"""Check repository documentation without contacting dataset hosts."""

import re
from collections import Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REPORTS = (
    ROOT / "docs" / "具身智能真机数据集调研与数据资产选型报告.md",
    ROOT / "docs" / "report.en.md",
)
SECTION = re.compile(r"^# (\d+)\. ", re.MULTILINE)
NUMBERED_HEADING = re.compile(r"^(#+) (\d+(?:\.\d+)*)(?:\.| )", re.MULTILINE)
RELATIVE_LINK = re.compile(r"\]\(([^\s)]+)\)")
SOURCE_LINK = re.compile(r"\]\[(src-[a-z0-9-]+)\]")
SOURCE_DEFINITION = re.compile(r"^\[(src-[a-z0-9-]+)\]: https?://\S+$", re.MULTILINE)


def cells(line):
    return [value.strip() for value in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def check_tables(path, content):
    width = None
    for number, line in enumerate(content.splitlines(), 1):
        if line.startswith("|") and line.endswith("|"):
            count = len(cells(line))
            if width is None:
                width = count
            elif count != width:
                yield f"{path}:{number}: 表格有 {count} 列，预期 {width} 列"
        else:
            width = None


def check_links(path, content):
    for link in RELATIVE_LINK.findall(content):
        url = urlsplit(link)
        if url.scheme or url.netloc or not url.path:
            continue
        destination = path.parent / unquote(url.path)
        if not destination.exists():
            yield f"{path}: 找不到相对链接 {link}"

    definitions = Counter(SOURCE_DEFINITION.findall(content))
    for reference in sorted(set(SOURCE_LINK.findall(content))):
        if definitions[reference] != 1:
            yield f"{path}: 引用 {reference} 必须有且仅有一条来源定义"


def check_scores(content):
    sections = re.split(r"^## 7\.[123] .*$", content, maxsplit=3, flags=re.MULTILINE)
    if len(sections) != 4:
        yield "第 7 节缺少评分所需的 7.1、7.2 或 7.3 小节"
        return

    try:
        weights = [
            Decimal(fields[1].removesuffix("%")) / 100
            for line in sections[1].splitlines()
            if line.startswith("|")
            for fields in [cells(line)]
            if len(fields) > 1 and fields[1].endswith("%")
        ]
    except InvalidOperation:
        yield "第 7.1 节有无法解析的权重"
        return

    if len(weights) != 7 or sum(weights) != 1 or any(weight <= 0 for weight in weights):
        yield "第 7.1 节需要七个正权重，且总和为 100%"
        return

    score_rows = [
        cells(line) for line in sections[2].splitlines()
        if line.startswith("|") and not line.startswith(("| 数据集 |", "| Dataset |", "| ---"))
    ]
    if not score_rows:
        yield "第 7.2 节缺少评分行"
    for fields in score_rows:
        if len(fields) != 10 or not all(re.fullmatch("[1-5]", score) for score in fields[1:8]):
            yield f"第 7.2 节 {fields[0]} 需要七个 1–5 的维度分数"
            continue
        expected = sum(weight * int(score) for weight, score in zip(weights, fields[1:8]))
        try:
            observed = Decimal(fields[8])
        except InvalidOperation:
            yield f"第 7.2 节 {fields[0]} 总分无法解析"
            continue
        if observed != expected.quantize(Decimal("0.01")):
            yield f"第 7.2 节 {fields[0]} 的总分应为 {expected:.2f}，文档为 {observed}"


def main():
    documents = sorted(ROOT.rglob("*.md"))
    errors = []
    for path in documents:
        content = path.read_text(encoding="utf-8")
        errors.extend(check_tables(path, content))
        errors.extend(check_links(path, content))

    reports = [path.read_text(encoding="utf-8") for path in REPORTS]
    for path, report in zip(REPORTS, reports):
        if SECTION.findall(report) != [str(number) for number in range(1, 21)]:
            errors.append(f"{path}: 报告应按顺序包含第 1 至第 20 节")
        errors.extend(f"{path}: {error}" for error in check_scores(report))
    if NUMBERED_HEADING.findall(reports[0]) != NUMBERED_HEADING.findall(reports[1]):
        errors.append("中英文报告的章节与小节编号应一致")

    for error in errors:
        print(error)
    if errors:
        return 1
    print(f"已检查 {len(documents)} 份 Markdown 文件，章节、表格、评分和本地链接均通过。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
