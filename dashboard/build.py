#!/usr/bin/env python3
"""Build the lab second brain's generated files from the wiki.

Reads every Markdown page under wiki/ (except index.md, log.md and folders
starting with "_" or "."), validates it, and writes:

  wiki/index.md          table of contents, grouped by type, with counts
  dashboard/data.js      window.BRAIN = {...} for index.html
  dashboard/brain.json   the same data, for agents (the cache)

Python 3.10+, standard library only.

Usage:
  python dashboard/build.py            build and report
  python dashboard/build.py --check    fail if generated files are stale (CI)
  python dashboard/build.py --wiki PATH --out PATH   build from another wiki
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TYPES = {
    "project": "projects",
    "person": "people",
    "client": "clients",
    "meeting": "meetings",
    "topic": "topics",
}
REQUIRED = {
    "project": ["title", "status", "updated"],
    "person": ["name", "lab_status", "updated"],
    "client": ["title", "updated"],
    "meeting": ["title", "date", "updated"],
    "topic": ["title", "updated"],
}
ENUMS = {
    ("project", "status"): {"prospective", "qualifying", "active", "paused", "completed", "discontinued"},
    ("project", "stage"): {"idea-qualification", "assess-alliances", "design-build", "refine-invest-discontinue"},
    ("project", "likelihood"): {"low", "medium", "high"},
    ("person", "lab_status"): {"member", "interested", "alumni"},
}
DATE_FIELDS = {
    "project": ["start", "end", "next_date", "updated"],
    "person": ["joined_lab", "updated"],
    "client": ["updated"],
    "meeting": ["date", "updated"],
    "topic": ["updated"],
}
TABLE_SECTIONS = {
    "actions": ["action", "owner", "due", "status", "source"],
    "decisions": ["date", "decision", "source"],
    "risks": ["risk", "impact", "owner", "mitigation", "status"],
    "dates mentioned": ["date", "what", "as said"],
}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
LOG_HEAD_RE = re.compile(r"^##\s+\[(\d{4}-\d{2}-\d{2})\]\s+([^|]+?)\s*\|\s*(.+?)\s*(?:\|\s*by\s+(.+?))?\s*$")


# --------------------------------------------------------------------------
# Minimal YAML (frontmatter subset: maps, lists, lists of maps, inline lists)
# --------------------------------------------------------------------------

class YamlError(ValueError):
    pass


def _strip_comment(s: str) -> str:
    out, quote = [], None
    for i, ch in enumerate(s):
        if quote:
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
        elif ch == "#" and (i == 0 or s[i - 1] in " \t"):
            break
        out.append(ch)
    return "".join(out).rstrip()


def _split_inline(s: str) -> list[str]:
    items, cur, quote, depth = [], [], None, 0
    for ch in s:
        if quote:
            cur.append(ch)
            if ch == quote:
                quote = None
            continue
        if ch in "\"'":
            quote = ch
        elif ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
        elif ch == "," and depth == 0:
            items.append("".join(cur))
            cur = []
            continue
        cur.append(ch)
    if "".join(cur).strip():
        items.append("".join(cur))
    return items


def _scalar(s: str):
    s = s.strip()
    if s == "" or s in ("~", "null", "Null", "NULL"):
        return None
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "\"'":
        return s[1:-1]
    if s.startswith("[[") and s.endswith("]]"):
        return s  # unquoted wikilink: keep as text
    if s.startswith("[") and s.endswith("]"):
        return [v for v in (_scalar(x) for x in _split_inline(s[1:-1])) if v is not None]
    if s in ("|", ">", "|-", ">-"):
        raise YamlError("multi-line strings (| or >) are not supported")
    if s.lower() in ("true", "yes"):
        return True
    if s.lower() in ("false", "no"):
        return False
    return s


_KEY_RE = re.compile(r"^([A-Za-z0-9_][A-Za-z0-9_ \-]*?)\s*:(?:\s+(.*))?$")


def parse_yaml(text: str) -> dict:
    lines: list[list] = []
    for raw in text.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if "\t" in raw[: len(raw) - len(raw.lstrip())]:
            raise YamlError("tabs used for indentation")
        content = _strip_comment(raw.strip())
        if content:
            lines.append([len(raw) - len(raw.lstrip()), content])
    if not lines:
        return {}

    def is_item(c: str) -> bool:
        return c == "-" or c.startswith("- ")

    def parse_block(i: int, indent: int):
        if is_item(lines[i][1]):
            return parse_list(i, indent)
        return parse_map(i, indent)

    def parse_map(i: int, indent: int):
        result: dict = {}
        while i < len(lines) and lines[i][0] == indent and not is_item(lines[i][1]):
            m = _KEY_RE.match(lines[i][1])
            if not m:
                raise YamlError(f"cannot read line: {lines[i][1]!r}")
            key, rest = m.group(1).strip(), m.group(2)
            i += 1
            if rest is not None and rest.strip() != "":
                result[key] = _scalar(rest)
            elif i < len(lines) and (lines[i][0] > indent or (lines[i][0] == indent and is_item(lines[i][1]))):
                result[key], i = parse_block(i, lines[i][0])
            else:
                result[key] = None
        if i < len(lines) and lines[i][0] > indent:
            raise YamlError(f"unexpected indentation: {lines[i][1]!r}")
        return result, i

    def parse_list(i: int, indent: int):
        result: list = []
        while i < len(lines) and lines[i][0] == indent and is_item(lines[i][1]):
            item = lines[i][1][1:].strip()
            if item == "":
                i += 1
                if i < len(lines) and lines[i][0] > indent:
                    val, i = parse_block(i, lines[i][0])
                    result.append(val)
                else:
                    result.append(None)
            elif _KEY_RE.match(item) and not item.startswith(("[", "\"", "'")):
                child = indent + 2
                lines[i] = [child, item]
                # following keys of this map item are usually at indent + 2
                if i + 1 < len(lines) and lines[i + 1][0] > indent and not is_item(lines[i + 1][1]):
                    child = lines[i + 1][0]
                    lines[i][0] = child
                val, i = parse_map(i, child)
                result.append(val)
            else:
                result.append(_scalar(item))
                i += 1
        return result, i

    value, i = parse_block(0, lines[0][0])
    if i < len(lines):
        raise YamlError(f"cannot read line: {lines[i][1]!r}")
    if not isinstance(value, dict):
        raise YamlError("frontmatter must be a set of key: value pairs")
    return value


# --------------------------------------------------------------------------
# Page parsing
# --------------------------------------------------------------------------

def split_frontmatter(text: str):
    text = text.lstrip("﻿")
    if not text.startswith("---"):
        return None, text
    m = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.S)
    if not m:
        return None, text
    return m.group(1), text[m.end():]


def slug_of(ref) -> str | None:
    """Turn 'jane-doe', '[[jane-doe]]', '[[people/jane-doe|Jane]]' into 'jane-doe'."""
    if ref is None:
        return None
    if isinstance(ref, list):  # [[x]] unquoted in a list item can parse as [['x']]
        ref = ref[0] if ref else None
        return slug_of(ref)
    s = str(ref).strip()
    if s.startswith("[[") and s.endswith("]]"):
        s = s[2:-2]
    s = s.split("|")[0].split("#")[0].strip()
    s = s.rsplit("/", 1)[-1]
    if s.endswith(".md"):
        s = s[:-3]
    return s or None


def parse_tables(body: str) -> dict:
    """Return {section_name: [row dicts]} for the standard table sections."""
    tables: dict = {}
    section = None
    for line in body.splitlines():
        h = re.match(r"^##\s+(.+?)\s*$", line)
        if h:
            name = h.group(1).strip().lower()
            section = name if name in TABLE_SECTIONS else None
            header = None
            continue
        if section is None or not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        if section not in tables:
            tables[section] = []
            header = [c.lower() for c in cells]
            continue
        if not cells or not cells[0]:
            continue  # empty template rows
        row = {}
        for idx, col in enumerate(header):
            row[col] = cells[idx] if idx < len(cells) else ""
        tables[section].append(row)
    return tables


def first_paragraph(body: str, limit: int = 320) -> str:
    """First prose paragraph under '## Summary' (or the first prose at all)."""
    m = re.search(r"^##\s+Summary\s*$(.*?)(?=^##\s|\Z)", body, re.M | re.S)
    chunk = m.group(1) if m else body
    for para in re.split(r"\n\s*\n", chunk):
        p = para.strip()
        if not p or p.startswith(("#", "|", "```")):
            continue
        p = re.sub(r"^[-*]\s+", "", p)
        p = WIKILINK_RE.sub(lambda mm: mm.group(0)[2:-2].split("|")[-1], p)
        p = " ".join(p.split())
        if p in ("", "-"):
            continue
        return p if len(p) <= limit else p[: limit - 1].rstrip() + "…"
    return ""


def norm_date(v):
    if v is None:
        return None
    s = str(v).strip()
    return s or None


# --------------------------------------------------------------------------
# Build
# --------------------------------------------------------------------------

class Report:
    def __init__(self):
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, where: str, msg: str):
        self.errors.append(f"{where}: {msg}")

    def warn(self, where: str, msg: str):
        self.warnings.append(f"{where}: {msg}")


def collect_pages(wiki: Path, rep: Report) -> dict:
    pages: dict = {}
    for path in sorted(wiki.rglob("*.md")):
        rel = path.relative_to(wiki)
        if any(part.startswith(("_", ".")) for part in rel.parts[:-1]):
            continue
        if rel.as_posix() in ("index.md", "log.md"):
            continue
        where = f"wiki/{rel.as_posix()}"
        slug = path.stem
        if slug in pages:
            rep.error(where, f"duplicate slug '{slug}' (also {pages[slug]['path']}); slugs must be unique")
            continue
        text = path.read_text(encoding="utf-8")
        fm_text, body = split_frontmatter(text)
        if fm_text is None:
            rep.error(where, "no YAML frontmatter")
            continue
        try:
            fm = parse_yaml(fm_text)
        except YamlError as e:
            rep.error(where, f"frontmatter: {e}")
            continue
        ptype = fm.get("type")
        if ptype not in TYPES:
            rep.error(where, f"unknown or missing type '{ptype}' (expected one of {', '.join(TYPES)})")
            continue
        expected_dir = TYPES[ptype]
        if rel.parts[0] != expected_dir:
            rep.warn(where, f"type '{ptype}' pages belong in wiki/{expected_dir}/")
        pages[slug] = {"slug": slug, "type": ptype, "path": f"wiki/{rel.as_posix()}", "fm": fm, "body": body}
    return pages


def validate_fields(p: dict, rep: Report):
    fm, where, t = p["fm"], p["path"], p["type"]
    for field in REQUIRED[t]:
        if fm.get(field) in (None, "", []):
            rep.error(where, f"missing required field '{field}'")
    for (et, field), allowed in ENUMS.items():
        if et == t and fm.get(field) not in (None, "") and fm.get(field) not in allowed:
            rep.error(where, f"{field} '{fm.get(field)}' is not one of: {', '.join(sorted(allowed))}")
    for field in DATE_FIELDS[t]:
        v = norm_date(fm.get(field))
        if v and not DATE_RE.match(v):
            rep.error(where, f"{field} '{v}' is not a YYYY-MM-DD date")


def check_ref(rep: Report, pages: dict, where: str, ref, want_type: str, what: str):
    slug = slug_of(ref)
    if not slug:
        return None
    if slug not in pages:
        rep.warn(where, f"{what} '{slug}' has no page in wiki/{TYPES[want_type]}/")
        return slug
    if pages[slug]["type"] != want_type:
        rep.error(where, f"{what} '{slug}' is a {pages[slug]['type']} page, not a {want_type}")
    return slug


def as_list(v) -> list:
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def build_project(p: dict, pages: dict, rep: Report) -> dict:
    fm, where = p["fm"], p["path"]
    start, end = norm_date(fm.get("start")), norm_date(fm.get("end"))
    if start and end and DATE_RE.match(start) and DATE_RE.match(end) and end < start:
        rep.error(where, f"end {end} is before start {start}")
    if fm.get("status") in ("qualifying", "active") and not (start or end):
        rep.warn(where, "no start or end date, so it is missing from the roadmap")

    team = []
    for i, m in enumerate(as_list(fm.get("team"))):
        if not isinstance(m, dict) or not slug_of(m.get("person")):
            if isinstance(m, dict) and any(v not in (None, "") for v in m.values()):
                rep.error(where, f"team entry {i + 1} has no person")
            continue
        person = check_ref(rep, pages, where, m.get("person"), "person", "team member")
        a_from, a_to = norm_date(m.get("from")), norm_date(m.get("to"))
        for label, v in (("from", a_from), ("to", a_to)):
            if v and not DATE_RE.match(v):
                rep.error(where, f"team member '{person}' {label} '{v}' is not a YYYY-MM-DD date")
        alloc = m.get("allocation")
        alloc_pct = None
        if alloc not in (None, ""):
            am = re.match(r"^\s*(\d{1,3})\s*%?\s*$", str(alloc))
            if am:
                alloc_pct = int(am.group(1))
            else:
                rep.warn(where, f"team member '{person}' allocation '{alloc}' is not a percentage")
        team.append({
            "person": person,
            "role": m.get("role") or "",
            "allocation": alloc_pct,
            "from": a_from or start,
            "to": a_to or end,
        })

    milestones = []
    for m in as_list(fm.get("milestones")):
        if not isinstance(m, dict) or not norm_date(m.get("date")):
            continue
        d = norm_date(m.get("date"))
        if not DATE_RE.match(d):
            rep.error(where, f"milestone date '{d}' is not a YYYY-MM-DD date")
            continue
        milestones.append({"date": d, "label": str(m.get("label") or "")})
    milestones.sort(key=lambda x: x["date"])

    tables = parse_tables(p["body"])
    return {
        "slug": p["slug"],
        "path": p["path"],
        "title": fm.get("title") or p["slug"],
        "status": fm.get("status"),
        "stage": fm.get("stage"),
        "client": check_ref(rep, pages, where, fm.get("client"), "client", "client"),
        "lab_lead": check_ref(rep, pages, where, fm.get("lab_lead"), "person", "lab_lead"),
        "start": start,
        "end": end,
        "likelihood": fm.get("likelihood"),
        "next_step": fm.get("next_step"),
        "next_date": norm_date(fm.get("next_date")),
        "team": team,
        "milestones": milestones,
        "actions": tables.get("actions", []),
        "decisions": tables.get("decisions", []),
        "risks": tables.get("risks", []),
        "tags": as_list(fm.get("tags")),
        "aliases": as_list(fm.get("aliases")),
        "sources": [slug_of(s) for s in as_list(fm.get("sources")) if slug_of(s)],
        "summary": first_paragraph(p["body"]),
        "updated": norm_date(fm.get("updated")),
    }


def build_person(p: dict) -> dict:
    fm = p["fm"]
    return {
        "slug": p["slug"],
        "path": p["path"],
        "name": fm.get("name") or p["slug"],
        "discipline": fm.get("discipline") or "",
        "role": fm.get("role") or "",
        "lab_status": fm.get("lab_status"),
        "joined_lab": norm_date(fm.get("joined_lab")),
        "skills": as_list(fm.get("skills")),
        "updated": norm_date(fm.get("updated")),
    }


def build_client(p: dict, pages: dict, rep: Report) -> dict:
    fm = p["fm"]
    return {
        "slug": p["slug"],
        "path": p["path"],
        "title": fm.get("title") or p["slug"],
        "sector": fm.get("sector") or "",
        "relationship_owner": check_ref(rep, pages, p["path"], fm.get("relationship_owner"), "person", "relationship_owner"),
        "updated": norm_date(fm.get("updated")),
    }


def build_meeting(p: dict, pages: dict, rep: Report) -> dict:
    fm, where = p["fm"], p["path"]
    projects = [check_ref(rep, pages, where, x, "project", "project") for x in as_list(fm.get("projects"))]
    attendees = []
    for a in as_list(fm.get("attendees")):
        s = slug_of(a)
        if s:
            attendees.append({"slug": s if s in pages else None, "name": pages[s]["fm"].get("name") if s in pages else str(a)})
    src = fm.get("source")
    if src and not str(src).startswith("raw-sources/"):
        rep.warn(where, f"source '{src}' should be a path under raw-sources/")
    tables = parse_tables(p["body"])
    return {
        "slug": p["slug"],
        "path": p["path"],
        "title": fm.get("title") or p["slug"],
        "date": norm_date(fm.get("date")),
        "attendees": attendees,
        "projects": [x for x in projects if x],
        "source": src,
        "ingested_by": fm.get("ingested_by") or "",
        "summary": first_paragraph(p["body"]),
        "actions": tables.get("actions", []),
        "decisions": tables.get("decisions", []),
        "updated": norm_date(fm.get("updated")),
    }


def check_body_links(p: dict, pages: dict, rep: Report):
    for m in WIKILINK_RE.finditer(p["body"]):
        target = slug_of(m.group(1))
        if target and target not in pages and target not in ("index", "log"):
            rep.warn(p["path"], f"link [[{m.group(1)}]] has no page")


def parse_log(wiki: Path, rep: Report) -> list:
    path = wiki / "log.md"
    if not path.exists():
        rep.warn("wiki/log.md", "missing")
        return []
    entries, cur = [], None
    in_code = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if line.startswith("## "):
            m = LOG_HEAD_RE.match(line)
            if not m:
                rep.warn("wiki/log.md", f"entry heading not in the standard format: {line!r}")
                cur = None
                continue
            cur = {"date": m.group(1), "action": m.group(2).strip(), "subject": m.group(3).strip(),
                   "by": (m.group(4) or "").strip(), "pages": [], "note": ""}
            entries.append(cur)
        elif cur is not None:
            s = line.strip()
            if s.lower().startswith("- pages:"):
                cur["pages"] = [slug_of(x) for x in WIKILINK_RE.findall(s)]
            elif s.lower().startswith("- note:"):
                cur["note"] = s[7:].strip()
    return entries


def render_index(pages: dict, data: dict) -> str:
    lines = [
        "# Wiki index",
        "",
        "GENERATED by `python dashboard/build.py`. Do not edit by hand.",
        "",
    ]
    titles = {
        "project": "Projects", "person": "People", "client": "Clients",
        "meeting": "Meetings", "topic": "Topics",
    }
    for t in TYPES:
        group = sorted((p for p in pages.values() if p["type"] == t),
                       key=lambda p: (p["fm"].get("date") or "", p["slug"]) if t == "meeting" else p["slug"],
                       reverse=(t == "meeting"))
        lines += [f"## {titles[t]} ({len(group)})", ""]
        if not group:
            lines += ["None yet.", ""]
            continue
        for p in group:
            fm = p["fm"]
            label = fm.get("title") or fm.get("name") or p["slug"]
            extra = []
            if t == "project":
                extra = [fm.get("status"), slug_of(fm.get("client"))]
            elif t == "person":
                extra = [fm.get("discipline"), fm.get("lab_status")]
            elif t == "meeting":
                extra = [norm_date(fm.get("date"))]
            elif t == "client":
                extra = [fm.get("sector")]
            extra_s = " · ".join(str(x) for x in extra if x)
            lines.append(f"- [[{p['slug']}|{label}]]" + (f" ({extra_s})" if extra_s else ""))
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def build(wiki: Path, out: Path, index_path: Path):
    rep = Report()
    pages = collect_pages(wiki, rep)
    for p in pages.values():
        validate_fields(p, rep)
        check_body_links(p, pages, rep)

    by_type = lambda t: [p for p in pages.values() if p["type"] == t]  # noqa: E731
    projects = [build_project(p, pages, rep) for p in by_type("project")]
    people = [build_person(p) for p in by_type("person")]
    clients = [build_client(p, pages, rep) for p in by_type("client")]
    meetings = [build_meeting(p, pages, rep) for p in by_type("meeting")]
    topics = [{"slug": p["slug"], "path": p["path"], "title": p["fm"].get("title") or p["slug"],
               "tags": as_list(p["fm"].get("tags")), "updated": norm_date(p["fm"].get("updated"))}
              for p in by_type("topic")]

    for pr in projects:
        for s in pr["sources"]:
            if s not in pages:
                rep.warn(pr["path"], f"source '{s}' has no page")
        for a in pr["actions"]:
            due = a.get("due", "")
            if due and due.lower() != "not established" and not DATE_RE.match(due.split(" ")[0]):
                rep.warn(pr["path"], f"action due '{due}' is not YYYY-MM-DD")
            if (a.get("status") or "").lower() in ("", "open") and not a.get("owner"):
                rep.warn(pr["path"], f"open action has no owner (use 'not established'): {a.get('action', '')[:60]!r}")

    log = parse_log(wiki, rep)
    last_touched: dict = {}
    for e in log:
        for s in e["pages"]:
            if s:
                last_touched[s] = max(last_touched.get(s, ""), e["date"])

    projects.sort(key=lambda x: (x["start"] or "9999", x["title"].lower()))
    people.sort(key=lambda x: x["name"].lower())
    clients.sort(key=lambda x: x["title"].lower())
    meetings.sort(key=lambda x: (x["date"] or "", x["slug"]), reverse=True)
    topics.sort(key=lambda x: x["title"].lower())

    data = {
        "schema": 1,
        "as_of": max([e["date"] for e in log] + [p.get("updated") or "" for p in projects + people + meetings] or [""]) or None,
        "projects": projects,
        "people": people,
        "clients": clients,
        "meetings": meetings,
        "topics": topics,
        "log": log[-50:][::-1],
        "last_touched": dict(sorted(last_touched.items())),
        "warnings": rep.warnings,
        "errors": rep.errors,
    }
    payload = json.dumps(data, ensure_ascii=False, indent=1, sort_keys=False)
    outputs = {
        out / "data.js": "// GENERATED by dashboard/build.py. Do not edit.\nwindow.BRAIN = " + payload + ";\n",
        out / "brain.json": payload + "\n",
        index_path: render_index(pages, data),
    }
    return rep, outputs, data


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--wiki", type=Path, default=ROOT / "wiki")
    ap.add_argument("--out", type=Path, default=ROOT / "dashboard")
    ap.add_argument("--check", action="store_true", help="exit 1 if generated files are out of date")
    args = ap.parse_args(argv)

    wiki, out = args.wiki.resolve(), args.out.resolve()
    rep, outputs, data = build(wiki, out, wiki / "index.md")

    for w in rep.warnings:
        print(f"WARNING  {w}")
    for e in rep.errors:
        print(f"ERROR    {e}")

    stale = []
    for path, content in outputs.items():
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current != content:
            stale.append(path)
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8", newline="\n")

    counts = ", ".join(f"{len(data[k])} {k}" for k in ("projects", "people", "clients", "meetings", "topics"))
    print(f"\n{counts}. {len(rep.errors)} error(s), {len(rep.warnings)} warning(s).")
    if args.check and stale:
        for p in stale:
            print(f"STALE    {p.relative_to(ROOT) if p.is_relative_to(ROOT) else p}")
        print("Generated files are out of date: run python dashboard/build.py and commit the result.")
        return 1
    if not args.check:
        print("Wrote: " + (", ".join(str(p.relative_to(ROOT) if p.is_relative_to(ROOT) else p) for p in stale) or "nothing changed"))
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main())
