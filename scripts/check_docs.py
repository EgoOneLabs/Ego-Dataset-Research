#!/usr/bin/env python3
"""Check repository documentation without contacting dataset hosts."""

import re
from collections import Counter
from decimal import Decimal, InvalidOperation
from html import unescape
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
SOURCE_DEFINITION = re.compile(r"^\[(src-[a-z0-9-]+)\]: (https?://\S+)$", re.MULTILINE)
MARKDOWN_HEADING = re.compile(r"^ {0,3}#{1,6} +(.*)$", re.MULTILINE)
HTML_ANCHOR = re.compile(r"<a\b[^>]*\b(?:id|name)\s*=\s*['\"]([^'\"]+)['\"]", re.IGNORECASE)
REPORT_VERSION = re.compile(r"\bv(\d+(?:\.\d+)+)\s*$", re.IGNORECASE)
QUANTITY = re.compile(
    r"(?<![0-9A-Za-z.])(?P<value>(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.[0-9]+)?)"
    r"(?:\s*(?P<suffix>[KMB](?![A-Za-z])|万|亿|thousand\b|million\b|billion\b))?",
    re.IGNORECASE,
)
SCALE_LABEL = re.compile(
    r"(?<![0-9A-Za-z])(?:19|20)\d{2}(?:-\d{1,2}(?:-\d{1,2})?|\s*年(?:\s*\d{1,2}\s*月)?)"
    r"|\b(?:January|February|March|April|May|June|July|August|September|October|November|December)"
    r"\s+(?:\d{1,2},?\s+)?(?:19|20)\d{2}\b"
    r"|\breleases?\s+\d+(?:\s*[-–]\s*\d+)?|第\s*\d+(?:\s*[-–]\s*\d+)?\s*批",
    re.IGNORECASE,
)
SCALE_MULTIPLIER = {
    "k": 1000, "thousand": 1000, "万": 10000,
    "m": 1000000, "million": 1000000, "亿": 100000000,
    "b": 1000000000, "billion": 1000000000,
}
SMALL_ENGLISH_NUMBERS = {
    word: str(number)
    for number, word in enumerate("one two three four five six seven eight nine ten".split(), 1)
}
ENGLISH_NUMBER = re.compile(r"\b(?:" + "|".join(SMALL_ENGLISH_NUMBERS) + r")\b", re.IGNORECASE)
SMALL_CHINESE_NUMBERS = dict(zip("一二三四五六七八九十两", (*map(str, range(1, 11)), "2")))
CHINESE_NUMBER = re.compile(r"(?<![一二三四五六七八九十两])[一二三四五六七八九十两](?=\s*[名人个周])")
SHARED_MINUTES = re.compile(r"(\d+)/(?=\d+\s+minutes?\b)", re.IGNORECASE)
SCALE_UNIT = re.compile(
    r"\s*\+?\s*(?:(?P<hours>h(?:rs?|ours?)?(?![A-Za-z])|小时)"
    r"|(?P<minutes>min(?:s|utes?)?(?![A-Za-z])|分钟)"
    r"|(?P<size>[kmgpt]i?b(?![A-Za-z]))"
    r"|(?P<frequency>(?:fps|hz)(?![A-Za-z])|帧/秒)"
    r"|(?P<resolution>p(?![A-Za-z])))",
    re.IGNORECASE,
)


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


def local_destination(path, url):
    if url.scheme or url.netloc:
        return None
    return (path.parent / unquote(url.path)).resolve() if url.path else path


def markdown_anchors(content):
    anchors = set(HTML_ANCHOR.findall(content))
    generated = set()
    for heading in MARKDOWN_HEADING.findall(content):
        heading = re.sub(r"\[([^\]]+)\](?:\([^)]*\)|\[[^\]]*\])", r"\1", heading)
        heading = re.sub(r"<[^>]+>", "", heading)
        slug = re.sub(r"[^\w\s-]", "", unescape(heading).strip().lower())
        slug = re.sub(r"\s", "-", slug)
        candidate = slug
        duplicate = 1
        while candidate in generated:
            candidate = f"{slug}-{duplicate}"
            duplicate += 1
        generated.add(candidate)
    return anchors | generated


def check_links(path, content):
    for link in RELATIVE_LINK.findall(content):
        url = urlsplit(link)
        destination = local_destination(path, url)
        if destination is None:
            continue
        if not destination.exists():
            yield f"{path}: 找不到相对链接 {link}"
        elif url.fragment and destination.suffix.lower() == ".md":
            target_content = content if destination == path else destination.read_text(encoding="utf-8")
            if unquote(url.fragment) not in markdown_anchors(target_content):
                yield f"{path}: 找不到链接目标锚点 {link}"

    definitions = Counter(reference for reference, _ in SOURCE_DEFINITION.findall(content))
    for reference in sorted(definitions.keys() | set(SOURCE_LINK.findall(content))):
        if definitions[reference] != 1:
            yield f"{path}: 引用 {reference} 必须有且仅有一条来源定义"


def numbered_section(content, number):
    heading = re.search(rf"^(#+) {re.escape(number)}(?:\. | ).*$", content, re.MULTILINE)
    if heading is None:
        return ""
    body = content[heading.end():]
    next_heading = re.search(rf"^#{{1,{len(heading[1])}}} ", body, re.MULTILINE)
    return body[:next_heading.start()] if next_heading else body


def table_rows(content):
    in_table = False
    for line in content.splitlines():
        if not (line.startswith("|") and line.endswith("|")):
            in_table = False
            continue
        fields = cells(line)
        if fields and all(re.fullmatch(r":?-+:?", field) for field in fields):
            in_table = True
        elif in_table and fields:
            yield fields


def row_id(fields):
    reference = SOURCE_LINK.search(fields[0])
    return reference[1] if reference else ""


def scale_quantities(cell):
    """Compare magnitudes in scale cells, independent of translation or local word order."""
    cell = re.sub(r"<!--.*?-->", "", cell)
    cell = RELATIVE_LINK.sub("]", cell)
    cell = SCALE_LABEL.sub("", cell)
    cell = ENGLISH_NUMBER.sub(lambda match: SMALL_ENGLISH_NUMBERS[match[0].lower()], cell)
    cell = CHINESE_NUMBER.sub(lambda match: SMALL_CHINESE_NUMBERS[match[0]], cell)
    cell = SHARED_MINUTES.sub(r"\1 minutes / ", cell)
    amounts = Counter()
    measurements = Counter()
    for number in QUANTITY.finditer(cell):
        value = Decimal(number["value"].replace(",", ""))
        multiplier = SCALE_MULTIPLIER.get((number["suffix"] or "").lower(), 1)
        value *= multiplier
        amounts[value] += 1
        unit = SCALE_UNIT.match(cell, number.end())
        if unit:
            name = unit["size"].lower() if unit.lastgroup == "size" else unit.lastgroup
            measurements[(value, name)] += 1
    return amounts, measurements


def list_amounts(amounts):
    return ", ".join(format(amount.normalize(), "f") for amount in sorted(amounts.elements())) or "—"


def check_catalog_parity(chinese, english):
    for section, count_column in (("6.1", 5), ("6.2", 4)):
        cn_rows = list(table_rows(numbered_section(chinese, section)))
        en_rows = list(table_rows(numbered_section(english, section)))
        cn_ids = [row_id(row) for row in cn_rows]
        en_ids = [row_id(row) for row in en_rows]
        if not cn_ids or "" in cn_ids + en_ids or len(set(cn_ids)) != len(cn_ids):
            yield f"第 {section} 节的每个数据集都应有唯一的 src-* 引用"
        if cn_ids != en_ids:
            yield f"第 {section} 节中英文数据集条目及顺序应一致"
            continue
        for reference, cn_row, en_row in zip(cn_ids, cn_rows, en_rows):
            if min(len(cn_row), len(en_row)) <= count_column:
                yield f"第 {section} 节 {reference} 缺少规模列"
                continue
            cn_amounts, cn_units = scale_quantities(cn_row[count_column])
            en_amounts, en_units = scale_quantities(en_row[count_column])
            if cn_amounts != en_amounts:
                yield (
                    f"第 {section} 节 {reference} 的规模数值不一致"
                    f"（中文：{list_amounts(cn_amounts)}；英文：{list_amounts(en_amounts)}）"
                )
            elif cn_units != en_units:
                yield f"第 {section} 节 {reference} 的中英文规模单位不一致"


def check_scores_parity(chinese, english):
    cn_weights = [row[1] for row in table_rows(numbered_section(chinese, "7.1")) if len(row) > 1]
    en_weights = [row[1] for row in table_rows(numbered_section(english, "7.1")) if len(row) > 1]
    if cn_weights != en_weights:
        yield "第 7.1 节的中英文权重及顺序应一致"

    cn_rows = list(table_rows(numbered_section(chinese, "7.2")))
    en_rows = list(table_rows(numbered_section(english, "7.2")))
    cn_ids = [row_id(row) for row in cn_rows]
    en_ids = [row_id(row) for row in en_rows]
    if not cn_ids or "" in cn_ids + en_ids or len(set(cn_ids)) != len(cn_ids):
        yield "第 7.2 节的每条评分都应有唯一的 src-* 引用"
    if cn_ids != en_ids:
        yield "第 7.2 节的中英文评分条目及顺序应一致"
        return
    for reference, cn_row, en_row in zip(cn_ids, cn_rows, en_rows):
        if cn_row[1:8] != en_row[1:8]:
            yield f"第 7.2 节 {reference} 的中英文评分应一致"


def check_source_parity(chinese, english):
    cn_targets = dict(SOURCE_DEFINITION.findall(chinese))
    en_targets = dict(SOURCE_DEFINITION.findall(english))
    for reference in sorted(cn_targets.keys() | en_targets.keys()):
        if cn_targets.get(reference) != en_targets.get(reference):
            yield f"中英文报告的来源引用 {reference} 地址应一致"

    cn_rows = list(table_rows(numbered_section(chinese, "19")))
    en_rows = list(table_rows(numbered_section(english, "19")))
    if not cn_rows or len(cn_rows) != len(en_rows):
        yield "第 19 节应在中英文报告中逐行对应"
        return
    for number, (cn_row, en_row) in enumerate(zip(cn_rows, en_rows), 1):
        cn_urls = RELATIVE_LINK.findall(cn_row[1]) if len(cn_row) > 1 else []
        en_urls = RELATIVE_LINK.findall(en_row[1]) if len(en_row) > 1 else []
        if not cn_urls or cn_urls != en_urls:
            yield f"第 19 节第 {number} 行（{cn_row[0]}）的中英文来源链接及顺序应一致"


def check_bilingual_reports(chinese, english):
    cn_version = REPORT_VERSION.search(chinese.partition("\n")[0])
    en_version = REPORT_VERSION.search(english.partition("\n")[0])
    if not cn_version or not en_version or cn_version[1] != en_version[1]:
        yield "中英文报告标题的版本号应一致"
    if NUMBERED_HEADING.findall(chinese) != NUMBERED_HEADING.findall(english):
        yield "中英文报告的章节与小节编号应一致"
    for path, other, content in zip(REPORTS, REPORTS[::-1], (chinese, english)):
        if not any(
            other == local_destination(path, urlsplit(link))
            for link in RELATIVE_LINK.findall(content)
        ):
            yield f"{path}: 缺少前往另一语言报告的链接"
    yield from check_catalog_parity(chinese, english)
    yield from check_scores_parity(chinese, english)
    yield from check_source_parity(chinese, english)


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
    errors.extend(check_bilingual_reports(*reports))

    for error in errors:
        print(error)
    if errors:
        return 1
    print(f"已检查 {len(documents)} 份 Markdown 文件，双语一致性、表格、评分和链接均通过。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
