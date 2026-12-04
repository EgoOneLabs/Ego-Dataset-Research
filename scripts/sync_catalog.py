#!/usr/bin/env python3
"""Render shared dataset facts into the Chinese and English reports."""

import argparse
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "datasets.json"
REPORTS = {
    "zh": ROOT / "docs" / "具身智能真机数据集调研与数据资产选型报告.md",
    "en": ROOT / "docs" / "report.en.md",
}
TABLE = re.compile(r"(?:^\|[^\n]*\|\n){2,}", re.MULTILINE)
CHAPTER = re.compile(r"(?=^# \d+\. )", re.MULTILINE)
CATALOG_ROW = re.compile(r"<!-- catalog:[a-z0-9-]+ -->")
ALIAS = re.compile(r"^\[(src-[a-z0-9-]+)\]: \S+\n", re.MULTILINE)
ALIAS_START = "<!-- BEGIN catalog sources -->"
ALIAS_END = "<!-- END catalog sources -->"

ACCESS = {
    "open": ("公开", "Open"),
    "gated": ("需申请", "Gated"),
    "mixed": ("分批条款不同", "Varies by release"),
    "unreleased": ("尚无公开分发", "No public distribution"),
    "unknown": ("待核", "Unverified"),
}
SCOPE = {
    "paper": ("论文", "Paper"),
    "released": ("已发布", "Released"),
    "sample": ("样例", "Sample"),
    "target": ("计划", "Target"),
    "announced": ("公布", "Announced"),
}
UNITS = {
    "hours": ("h", "h"),
    "episodes": ("episodes", "episodes"),
    "contributors": ("名贡献者", "contributors"),
    "participants": ("名参与者", "participants"),
    "tasks": ("项任务", "tasks"),
    "activities": ("项活动", "activities"),
    "videos": ("段视频", "videos"),
    "clips": ("个片段", "clips"),
    "scenes": ("处场景", "scenes"),
    "meshes": ("个网格", "meshes"),
    "frames": ("帧", "frames"),
    "timestamps": ("个同步时刻", "timestamps"),
    "recordings": ("条录制", "recordings"),
    "days": ("天", "days"),
    "sites": ("个地点", "sites"),
    "taxels_per_hand": ("个触觉点/手", "taxels per hand"),
    "gb": ("GB", "GB"),
    "tb": ("TB", "TB"),
    "questions": ("道题", "questions"),
    "evaluation_points": ("个评估点", "evaluation points"),
    "scans": ("个扫描", "scans"),
    "action_annotations": ("条动作标注", "action annotations"),
}
CAPABILITY = (
    "video", "audio", "depth", "imu", "gaze", "hand", "body", "calibration",
    "trajectory", "geometry", "language", "qa",
)
PROCESSING = (
    "video", "calibration", "audio", "imu", "undistortion", "depth", "trajectory",
    "geometry", "actions", "interaction", "body", "hand",
)


def localized(value, language):
    if isinstance(value, str):
        return value
    if set(value) != {"zh", "en"} or not all(
        isinstance(text, str) and text.strip() for text in value.values()
    ):
        raise ValueError(f"Expected Chinese and English text: {value}")
    return value[language]


def choose(pair, language):
    return pair[0] if language == "zh" else pair[1]


def source_links(entry, language, source_ids=None):
    sources = {source["id"]: source for source in entry["sources"]}
    return " · ".join(
        f"[{localized(sources[key]['label'], language)}]({sources[key]['url']})"
        for key in (sources if source_ids is None else source_ids)
    )


def metric(metric_entry, language):
    raw = metric_entry["value"]
    if type(raw) not in (int, float) or not 0 < raw < float("inf"):
        raise ValueError(f"Invalid metric value: {raw}")
    value = f"{raw:,}"
    qualifier = metric_entry.get("qualifier")
    if qualifier == "approx":
        value = choose(("约 ", "about "), language) + value
    elif qualifier == "at_least":
        value += "+"
    elif qualifier is not None:
        raise ValueError(f"Unknown metric qualifier: {qualifier}")
    return f"{value} {choose(UNITS[metric_entry['unit']], language)}"


def access_text(access, language):
    status = choose(ACCESS[access["status"]], language)
    license_name = access["license"]
    return " · ".join(part for part in (status, license_name) if part != "—")


def release_text(entry, language):
    lines = []
    for release in entry["releases"]:
        label = localized(release["label"], language)
        scope = choose(SCOPE[release["scope"]], language)
        quantities = " / ".join(metric(item, language) for item in release["metrics"])
        release_access = release.get("access")
        fields = [label, quantities]
        if release_access:
            fields.append(access_text(release_access, language))
        fields.append(source_links(entry, language, release["source_ids"]))
        detail = " · ".join(value for value in fields if value)
        lines.append(f"**{scope}** {detail}")
    return "<br>".join(lines)


def verification(entry, language):
    date.fromisoformat(entry["checked_on"])
    level = entry["verification_level"]
    if type(level) is not int or not 1 <= level <= 3:
        raise ValueError(f"{entry['id']}: catalog evidence level must be L1, L2 or L3")
    checked = choose(("核验", "Checked"), language)
    note = localized(entry["verification_note"], language)
    return f"L{level} · {checked} {entry['checked_on']} · {note}"


def render_row(entry, fields):
    escaped_fields = [str(field).replace("|", r"\|").replace("\n", " ") for field in fields]
    return "| " + " | ".join(escaped_fields) + f" <!-- catalog:{entry['id']} --> |\n"


def report_row(entry, table, language):
    linked_name = f"[{entry['name']}][{entry['ref']}]"
    access = entry["access"]
    terms = access_text(access, language)
    access_note = localized(access["note"], language)
    access_links = source_links(entry, language, access["source_ids"])
    check = verification(entry, language)
    if table == "sources":
        return render_row(entry, [entry["name"], source_links(entry, language), check])
    if table == "compliance":
        check_sample = choose(("依样本核验", "Check per sample"), language)
        unclassified = choose(("待用途复核", "Review for intended use"), language)
        privacy = localized(entry["privacy_note"], language)
        advice = choose(("先确认版本和拟用途授权。", "Confirm release and intended-use permissions first."), language)
        return render_row(entry, [
            linked_name, check_sample, check_sample, privacy, check_sample,
            f"{terms}。 {access_note} {access_links}" if language == "zh" else
            f"{terms}. {access_note} {access_links}",
            unclassified, unclassified, advice,
        ])
    if table in ("capability", "processing"):
        keys = CAPABILITY if table == "capability" else PROCESSING
        signal_values = [entry["signals"].get(key, "—") for key in keys]
        note_key = "modalities" if table == "capability" else "first_step"
        return render_row(entry, [linked_name, *signal_values, localized(entry[note_key], language)])
    publication = localized(entry["publication"], language)
    view = localized(entry["viewpoint"], language)
    quantities = release_text(entry, language)
    modality = localized(entry["modalities"], language)
    value = localized(entry["value"], language)
    first = localized(entry["first_step"], language)
    terms_and_source = f"{terms} · {access_note} {access_links}"
    if table == "6.1":
        fields = [
            linked_name, publication, localized(entry["publisher"], language), view,
            localized(entry["formats"], language), quantities, modality,
            terms_and_source, value, first, check,
        ]
    else:
        fields = [
            linked_name, localized(entry["role"], language), publication, view,
            quantities, modality, value, f"{first} {terms_and_source}", check,
        ]
    return render_row(entry, fields)


def table_rows(chapter, tables, all_entries, language):
    first_cells = {entry["name"] for entry in all_entries}
    first_cells.update(f"[{entry['name']}][{entry['ref']}]" for entry in all_entries)
    existing = list(TABLE.finditer(chapter))
    if len(existing) != len(tables):
        raise ValueError(f"Expected {len(tables)} tables, found {len(existing)} in {chapter.splitlines()[0]}")
    for match, (kind, entries) in zip(reversed(existing), reversed(tables)):
        cells = match.group().splitlines(keepends=True)
        retained = [line for line in cells[2:] if
                    not CATALOG_ROW.search(line) and line.split("|", 2)[1].strip() not in first_cells]
        generated = [report_row(entry, kind, language) for entry in entries]
        table = "".join(cells[:2] + retained + generated)
        chapter = chapter[:match.start()] + table + chapter[match.end():]
    return chapter


def sync_aliases(report, entries):
    report = re.sub(
        rf"\n*^{re.escape(ALIAS_START)}\n.*?^{re.escape(ALIAS_END)}\n",
        "\n", report, flags=re.MULTILINE | re.DOTALL,
    )
    references = {entry["ref"]: entry["sources"][0]["url"] for entry in entries}
    report = ALIAS.sub(lambda match: "" if match.group(1) in references else match.group(), report)
    body = "\n".join(f"[{name}]: {url}" for name, url in references.items())
    return f"{report.rstrip()}\n\n{ALIAS_START}\n{body}\n{ALIAS_END}\n"


def render(report, entries, language):
    chapters = CHAPTER.split(report)
    kinds = {8: "capability", 9: "processing", 13: "compliance", 19: "sources"}
    main_tables = [(section, [entry for entry in entries if entry["section"] == section])
                   for section in ("6.1", "6.2")]
    chapters[6] = table_rows(chapters[6], main_tables, entries, language)
    for number, kind in kinds.items():
        chapters[number] = table_rows(chapters[number], [(kind, entries)], entries, language)
    return sync_aliases("".join(chapters), entries)


def load_catalog():
    entries = json.loads(CATALOG.read_text(encoding="utf-8"))["datasets"]
    for field in ("id", "ref", "name"):
        if len({entry[field] for entry in entries}) != len(entries):
            raise ValueError(f"Duplicate catalog {field}")
    for entry in entries:
        sources = entry["sources"]
        if not sources or len({source["id"] for source in sources}) != len(sources):
            raise ValueError(f"{entry['id']}: sources must have distinct IDs")
        if any(urlsplit(source["url"]).scheme != "https" or not urlsplit(source["url"]).hostname
               for source in sources):
            raise ValueError(f"{entry['id']}: source URLs must use HTTPS")
        if entry["section"] not in ("6.1", "6.2"):
            raise ValueError(f"{entry['id']}: invalid report section")
        releases = entry["releases"]
        if not releases or len({release["id"] for release in releases}) != len(releases):
            raise ValueError(f"{entry['id']}: releases must have distinct IDs")
        if not entry["access"]["source_ids"] or any(not release["source_ids"] for release in releases):
            raise ValueError(f"{entry['id']}: access and releases need evidence references")
        if set(entry["signals"]) - set(CAPABILITY + PROCESSING):
            raise ValueError(f"{entry['id']}: unknown modality or processing key")
        if any(not re.fullmatch(r"[RHAESPI△—](?:/[RHAESPI△—])*", item)
               for item in entry["signals"].values()):
            raise ValueError(f"{entry['id']}: invalid provenance symbol")
    return entries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if a report is out of sync")
    args = parser.parse_args()
    changed = []
    try:
        entries = load_catalog()
        for language, path in REPORTS.items():
            current = path.read_text(encoding="utf-8")
            expected = render(current, entries, language)
            if current != expected:
                changed.append((path, expected))
    except (OSError, TypeError, ValueError, KeyError, IndexError) as exc:
        parser.exit(1, f"Catalog error: {exc}\n")
    for path, expected in changed:
        if not args.check:
            path.write_text(expected, encoding="utf-8")
        print(f"{'Out of sync' if args.check else 'Updated'}: {path.relative_to(ROOT)}")
    if args.check and changed:
        print("Run python3 scripts/sync_catalog.py and commit the generated tables.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
