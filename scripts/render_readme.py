#!/usr/bin/env python3
"""Render README.md and the per-role pages from data/questions.json.

README.md keeps <!-- TABLE_START --> / <!-- TABLE_END --> around the role
tables. The same run also refreshes the Browse by Role bar, Daily Update Log,
and FAQ (their own markers) and rewrites roles/{swe,data,pm,ml}.md.
Displayed tables include only questions whose date_added falls within the
7 calendar days ending on generated_at, inclusive. Older questions stay in
data/questions.json and still appear in the Daily Update Log.

Usage:  python3 scripts/render_readme.py [--check]
  --check : verify every related_guide URL exists in data/linkjob_blogs.json
            with HTTP 200 and exit non-zero otherwise (no write).
"""
import json, os, sys
from datetime import date, datetime, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUESTIONS = os.path.join(ROOT, "data", "questions.json")
BLOGS = os.path.join(ROOT, "data", "linkjob_blogs.json")
README = os.path.join(ROOT, "README.md")
ROLES_DIR = os.path.join(ROOT, "roles")
START, END = "<!-- TABLE_START -->", "<!-- TABLE_END -->"
BROWSE_START, BROWSE_END = "<!-- BROWSE_START -->", "<!-- BROWSE_END -->"
LOG_START, LOG_END = "<!-- UPDATE_LOG_START -->", "<!-- UPDATE_LOG_END -->"
FAQ_START, FAQ_END = "<!-- FAQ_START -->", "<!-- FAQ_END -->"

ROLE_ORDER = ["swe", "data", "pm", "ml"]
ROLE_HEADINGS = {
    "swe": "💻 Software Engineering (SWE)",
    "data": "📊 Data Science &amp; Analytics (Data)",
    "pm": "🧭 Product Management (PM)",
    "ml": "🤖 Machine Learning &amp; AI (ML)",
}
CTA_TEXT = "Real-Time AI Interview Assistant by Linkjob.ai"
FAQ_URL = "https://www.linkjob.ai/?utm_source=github&utm_medium=faq&utm_campaign=general"
FULL_LIST_URL = "https://www.linkjob.ai/interview-questions/?utm_source=github&utm_medium=full_list&utm_campaign=tech_interview_questions"
DISPLAY_WINDOW_DAYS = 7
MONTHS = {m: i for i, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}


def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def parse_generated_at(data):
    raw = (data.get("generated_at") or "2026-01-01")[:10]
    return datetime.strptime(raw, "%Y-%m-%d").date()


def parse_date_added(date_added, generated):
    try:
        mon, day = date_added.split()
        month = MONTHS[mon]
        candidate = date(generated.year, month, int(day))
    except Exception:
        return None
    if candidate > generated:
        try:
            previous = date(generated.year - 1, month, int(day))
        except ValueError:
            return candidate
        if previous <= generated:
            return previous
    return candidate


def date_added_year(date_added, generated):
    parsed = parse_date_added(date_added, generated)
    return str(parsed.year) if parsed is not None else str(generated.year)


def date_key(d, generated=None):
    if generated is not None:
        parsed = parse_date_added(d, generated)
        if parsed is not None:
            return parsed.toordinal()
    try:
        mon, day = d.split()
        return (MONTHS.get(mon, 0), int(day))
    except Exception:
        return 0 if generated is not None else (0, 0)


def in_display_window(question, generated):
    added = parse_date_added(question.get("date_added", ""), generated)
    if added is None:
        return False
    start = generated - timedelta(days=DISPLAY_WINDOW_DAYS - 1)
    return start <= added <= generated


def displayed_questions(data):
    generated = parse_generated_at(data)
    return [q for q in data["questions"] if in_display_window(q, generated)]


def with_displayed(data):
    shown = dict(data)
    shown["questions"] = displayed_questions(data)
    return shown


def with_utm(url, role):
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}utm_source=github&utm_medium=blog_link&utm_campaign={role}"


def cta(role):
    return f"[{CTA_TEXT}](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign={role})"


def render_row(q, role):
    guide = f"[📖 Guide]({with_utm(q['related_guide'], role)})" if q.get("related_guide") else "—"
    return "| " + " | ".join([
        f"**{esc(q['company'])}**", esc(q["track"]), esc(q["round"]), esc(q["question"]),
        guide, cta(role), esc(q["date_added"]),
    ]) + " |"


def question_table(rows, role):
    lines = [
        "| Company | Role / Track | Round | Question | Related Guide | Real-Time AI Help | Date Added |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for q in rows:
        lines.append(render_row(q, role))
    return lines


def role_rows(data, role):
    generated = parse_generated_at(data)
    return sorted(
        [q for q in data["questions"] if q["role"] == role],
        key=lambda q: date_key(q["date_added"], generated),
        reverse=True,
    )


def build_block(data):
    qs = data["questions"]
    generated = parse_generated_at(data)
    out = []
    latest = max((q["date_added"] for q in qs), key=lambda d: date_key(d, generated), default="")
    counts = {r: sum(1 for q in qs if q["role"] == r) for r in ROLE_ORDER}
    out.append(f"<p align=\"center\"><sub>Last updated: <b>{latest}, {date_added_year(latest, generated)}</b> · {len(qs)} questions · "
               + " · ".join(f"{r.upper()} {counts[r]}" for r in ROLE_ORDER) + "</sub></p>")
    out.append("")
    for role in ROLE_ORDER:
        rows = role_rows(data, role)
        open_attr = " open" if role == "swe" else ""
        out.append(f"<details{open_attr}>")
        out.append(f"<summary><b>{ROLE_HEADINGS[role]}</b> — {len(rows)} questions</summary>")
        out.append("")
        out.extend(question_table(rows, role))
        out.append("")
        out.append("</details>")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def build_browse(data, counts):
    header = []
    body = []
    for role in ROLE_ORDER:
        name = data["roles"][role]["name"]
        header.append(f"[{name}](./roles/{role}.md)")
        body.append(f"{counts[role]} questions")
    return "\n".join([
        "## Browse by Role",
        "",
        "Each role has its own page listing every question, newest first. Counts update with each daily render.",
        "",
        "| " + " | ".join(header) + " |",
        "| " + " | ".join([":---:"] * len(ROLE_ORDER)) + " |",
        "| " + " | ".join(body) + " |",
    ])


def build_update_log(data, latest, year):
    by_date = {}
    for q in data["questions"]:
        bucket = by_date.setdefault(q["date_added"], {r: 0 for r in ROLE_ORDER})
        bucket[q["role"]] += 1
    generated = parse_generated_at(data)
    dates = sorted(by_date, key=lambda d: date_key(d, generated), reverse=True)
    latest_counts = by_date[latest]
    latest_total = sum(latest_counts[r] for r in ROLE_ORDER)
    breakdown = " · ".join(f"{r.upper()} {latest_counts[r]}" for r in ROLE_ORDER)
    lines = [
        "## Daily Update Log",
        "",
        f"This repository is updated **every day**. Latest addition: **{latest}, {date_added_year(latest, generated)}** — {latest_total} questions ({breakdown}).",
        "",
        "| Date added | New questions | SWE | Data | PM | ML |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for d in dates:
        counts = by_date[d]
        total = sum(counts[r] for r in ROLE_ORDER)
        date_year = date_added_year(d, generated)
        date_cell = f"**{esc(d)}, {date_year}**" if d == latest else f"{esc(d)}, {date_year}"
        total_cell = f"**{total}**" if d == latest else str(total)
        lines.append(
            f"| {date_cell} | {total_cell} | {counts['swe']} | {counts['data']} | {counts['pm']} | {counts['ml']} |"
        )
    return "\n".join(lines)


def build_faq(data, year):
    names = [f"[{data['roles'][r]['name']}](./roles/{r}.md)" for r in ROLE_ORDER]
    role_sentence = ", ".join(names[:-1]) + ", and " + names[-1]
    return "\n".join([
        "## FAQ",
        "",
        f"### Where can I find {year} North America tech interview questions?",
        "",
        f"This repository lists **{year} North America tech interview questions** reported at major tech companies, including Google, Meta, Amazon, Microsoft, Apple, OpenAI, Stripe, Uber, and Databricks. Each row is a one-line summary of a publicly shared candidate experience, plus a Linkjob AI guide when one matches.",
        "",
        "### How are questions curated every day?",
        "",
        "New questions are added **daily** from public interview write-ups, stored in [`data/questions.json`](./data/questions.json), and published here by [`scripts/render_readme.py`](./scripts/render_readme.py). The [Daily Update Log](#daily-update-log) shows how many questions were added on each date, broken out by role.",
        "",
        "### Which roles are covered?",
        "",
        f"Four roles: {role_sentence}.",
        "",
        "### How can I practice these questions?",
        "",
        f"Pick a role, read the latest questions, and open the related guide when it is listed. For real-time help during practice, use [Linkjob AI]({FAQ_URL}), an AI interview assistant that helps you get through interviews more smoothly.",
    ])


def build_role_page(data, role, latest, year):
    name = data["roles"][role]["name"]
    rows = role_rows(data, role)
    others = " · ".join(
        f"[{data['roles'][r]['name']}](./{r}.md)" for r in ROLE_ORDER if r != role
    )
    lines = [
        f"# {year} {name} Tech Interview Questions — North America",
        "",
        f"[← Back to all questions](../README.md) · {others}",
        "",
        '<p align="center">',
        f'  <a href="https://www.linkjob.ai/?utm_source=github&utm_medium=role_page&utm_campaign={role}">',
        '    <img src="../static/img/linkjob-cta.svg" alt="Try Linkjob.ai — Real-Time AI Interview Assistant" width="600">',
        "  </a>",
        "</p>",
        "",
        f"**{len(rows)} questions** for {name} roles in North America, curated daily for {year} and listed newest first. Last update: **{latest}, {date_added_year(latest, parse_generated_at(data))}**.",
        "",
        f"## {name} Questions",
        "",
    ]
    lines.extend(question_table(rows, role))
    lines.extend([
        "",
        '<p align="center">',
        f'  <a href="https://www.linkjob.ai/interview-questions/?utm_source=github&utm_medium=role_footer&utm_campaign={role}">',
        '    <img src="../static/img/full-guides-cta.svg" alt="See all interview guides on Linkjob.ai" width="560">',
        "  </a>",
        "</p>",
        "",
        "[← Back to all questions](../README.md)",
    ])
    return "\n".join(lines) + "\n"


def replace_marked(text, start, end, body):
    if text.count(start) != 1 or text.count(end) != 1 or text.find(start) > text.find(end):
        sys.exit(f"README.md must contain exactly one ordered {start} / {end} pair")
    pre, rest = text.split(start, 1)
    _, post = rest.split(end, 1)
    return pre + start + "\n" + body.rstrip("\n") + "\n" + end + post


def insert_after_line_containing(text, needle, block):
    if text.count(needle) != 1:
        sys.exit(f"README.md must contain exactly one insertion anchor: {needle}")
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if needle in line:
            block_lines = block.strip("\n").split("\n")
            rest = lines[i + 1:]
            new_lines = lines[:i + 1] + [""] + block_lines
            if not rest or rest[0] != "":
                new_lines.append("")
            new_lines.extend(rest)
            out = "\n".join(new_lines)
            return out + ("\n" if text.endswith("\n") else "")
    sys.exit(f"README.md is missing insertion anchor: {needle}")


def insert_before_line_containing(text, needle, block):
    if text.count(needle) != 1:
        sys.exit(f"README.md must contain exactly one insertion anchor: {needle}")
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if needle in line:
            block_lines = block.strip("\n").split("\n")
            before = lines[:i]
            if before and before[-1] != "":
                before = before + [""]
            new_lines = before + block_lines + [""] + lines[i:]
            out = "\n".join(new_lines)
            return out + ("\n" if text.endswith("\n") else "")
    sys.exit(f"README.md is missing insertion anchor: {needle}")


def upsert(text, start, end, body, insert):
    if start in text or end in text:
        return replace_marked(text, start, end, body)
    return insert(text, f"{start}\n{body.rstrip()}\n{end}")


def check(data):
    blogs = {p["url"]: p for p in json.load(open(BLOGS))["posts"]}
    bad = []
    for q in data["questions"]:
        u = q.get("related_guide")
        if u and (u not in blogs or blogs[u]["status"] != 200):
            bad.append((q["id"], u, blogs.get(u, {}).get("status", "not in index")))
    for b in bad:
        print("BAD GUIDE:", b)
    print(f"related guides checked: {sum(1 for q in data['questions'] if q.get('related_guide'))}, bad: {len(bad)}")
    return not bad


def split_row(line):
    parts = []
    buf = []
    escaped = False
    for ch in line.strip():
        if escaped:
            buf.append(ch)
            escaped = False
            continue
        if ch == "\\":
            buf.append(ch)
            escaped = True
            continue
        if ch == "|":
            parts.append("".join(buf).strip())
            buf = []
            continue
        buf.append(ch)
    parts.append("".join(buf).strip())
    if parts and parts[0] == "":
        parts = parts[1:]
    if parts and parts[-1] == "":
        parts = parts[:-1]
    return parts


def resolve_targets(md_path, text, errors):
    base = os.path.dirname(md_path)
    rel = os.path.relpath(md_path, ROOT)
    targets = []
    i = 0
    while True:
        img = text.find('src="', i)
        href = text.find('href="', i)
        md = text.find("](", i)
        candidates = [(n, k) for n, k in ((img, 5), (href, 6), (md, 2)) if n != -1]
        if not candidates:
            break
        pos, skip = min(candidates)
        start = pos + skip
        end_char = '"' if skip != 2 else ")"
        end = text.find(end_char, start)
        if end == -1:
            errors.append(f"{rel}: unclosed link at {pos}")
            break
        targets.append(text[start:end].strip())
        i = end + 1
    for url in targets:
        if url.startswith(("http://", "https://", "mailto:")):
            if any(c.isspace() for c in url):
                errors.append(f"{rel}: URL contains whitespace: {url}")
            continue
        if url.startswith("#"):
            continue
        path = url.split("#", 1)[0]
        if not path:
            continue
        fs = os.path.normpath(os.path.join(base, path))
        if not os.path.exists(fs):
            errors.append(f"{rel}: missing file for {url}")


def validate(data, year, latest):
    errors = []
    readme = open(README, encoding="utf-8").read()
    for start, end in ((START, END), (BROWSE_START, BROWSE_END), (LOG_START, LOG_END), (FAQ_START, FAQ_END)):
        if readme.count(start) != 1 or readme.count(end) != 1 or readme.find(start) > readme.find(end):
            errors.append(f"marker pair broken: {start} / {end}")
    block = readme.split(START, 1)[1].split(END, 1)[0] if readme.count(START) == 1 and readme.count(END) == 1 else ""
    browse = readme.split(BROWSE_START, 1)[1].split(BROWSE_END, 1)[0] if BROWSE_START in readme and BROWSE_END in readme else ""
    log = readme.split(LOG_START, 1)[1].split(LOG_END, 1)[0] if LOG_START in readme and LOG_END in readme else ""
    browse_rows = [split_row(ln) for ln in browse.splitlines() if ln.startswith("| ") and ":---:" not in ln]
    if len(browse_rows) != 2 or len(browse_rows[1]) != len(ROLE_ORDER):
        errors.append("browse bar is missing role links or counts")
    else:
        shown = displayed_questions(data)
        for role, label, count_cell in zip(ROLE_ORDER, browse_rows[0], browse_rows[1]):
            n = sum(1 for q in shown if q["role"] == role)
            if f"./roles/{role}.md" not in label or count_cell != f"{n} questions":
                errors.append(f"browse bar count for {role} is {count_cell!r}, expected {n} questions")
    if f"{year} North America tech interview questions" not in readme:
        errors.append("FAQ is missing the 2026 North America tech interview questions phrase")
    if FAQ_URL not in readme:
        errors.append("FAQ Linkjob URL missing")
    if "utm_medium=repo&utm_campaign=tech_interview_questions" not in readme:
        errors.append("primary README CTA was dropped")
    if "Only interview questions added in the last 7 days are listed due to capacity constraints." not in readme:
        errors.append("README is missing the 7-day capacity notice")
    if "For a complete list, click the following link below:" not in readme:
        errors.append("README is missing the complete-list notice")
    if FULL_LIST_URL not in readme:
        errors.append("README complete-list image is missing the full_list URL")
    generated = parse_generated_at(data)
    shown = displayed_questions(data)
    shown_ids = {q["id"] for q in shown}
    for q in data["questions"]:
        in_window = q["id"] in shown_ids
        if in_window != in_display_window(q, generated):
            errors.append(f"display window mismatch for {q['id']}")
    if block.count("<details open>") != 1 or block.count("</details>") != len(ROLE_ORDER):
        errors.append("role <details> blocks were not preserved")
    dates = sorted({q["date_added"] for q in data["questions"]}, key=lambda d: date_key(d, generated), reverse=True)
    latest_year = date_added_year(latest, generated)
    if not log or f"**{latest}, {latest_year}**" not in log:
        errors.append("update log is missing the latest date")
    log_rows = [split_row(ln) for ln in log.splitlines() if ln.startswith("| ") and "Date added" not in ln and "---" not in ln]
    logged = {}
    for cols in log_rows:
        if len(cols) != 6:
            errors.append(f"update log row has {len(cols)} columns: {cols}")
            continue
        day = cols[0].strip("*")
        if ", " in day:
            date_part, year_part = day.rsplit(", ", 1)
            expected_year = date_added_year(date_part, generated)
            if year_part != expected_year:
                errors.append(f"update log year for {date_part} is {year_part}, expected {expected_year}")
            day = date_part
        try:
            total = int(cols[1].strip("*"))
            per_role = [int(cols[i]) for i in range(2, 6)]
        except ValueError:
            errors.append(f"update log row is not numeric: {cols}")
            continue
        logged[day] = (total, per_role)
    if list(logged) != dates:
        errors.append(f"update log dates {list(logged)} != {dates}")
    for d in dates:
        expected = [sum(1 for q in data["questions"] if q["date_added"] == d and q["role"] == r) for r in ROLE_ORDER]
        got = logged.get(d)
        if not got or got[0] != sum(expected) or got[1] != expected:
            errors.append(f"update log counts for {d} are {got}, expected {(sum(expected), expected)}")
    resolve_targets(README, readme, errors)
    display_data = with_displayed(data)
    for role in ROLE_ORDER:
        rows = role_rows(display_data, role)
        page_path = os.path.join(ROLES_DIR, f"{role}.md")
        if not os.path.isfile(page_path):
            errors.append(f"missing roles/{role}.md")
            continue
        page = open(page_path, encoding="utf-8").read()
        name = data["roles"][role]["name"]
        h1 = f"# {year} {name} Tech Interview Questions — North America"
        if not page.startswith(h1 + "\n"):
            errors.append(f"roles/{role}.md header is {page.splitlines()[0]!r}")
        if "[← Back to all questions](../README.md)" not in page:
            errors.append(f"roles/{role}.md is missing the back link")
        for other in ROLE_ORDER:
            if other != role and f"](./{other}.md)" not in page:
                errors.append(f"roles/{role}.md is missing the link to {other}")
        if f"./roles/{role}.md" not in browse:
            errors.append(f"browse bar is missing {role}")
        table_url = f"https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign={role}"
        if block.count(table_url) != len(rows) or page.count(table_url) != len(rows):
            errors.append(f"{role} table CTA count does not match {len(rows)} questions")
        if page.count(CTA_TEXT) != len(rows) or block.count(CTA_TEXT) < len(rows):
            errors.append(f"{role} is missing the exact CTA text")
        if page.count(f"utm_medium=role_page&utm_campaign={role}") != 1:
            errors.append(f"roles/{role}.md top CTA is missing or duplicated")
        if page.count(f"utm_medium=role_footer&utm_campaign={role}") != 1:
            errors.append(f"roles/{role}.md footer CTA is missing or duplicated")
        if 'src="../static/img/linkjob-cta.svg"' not in page or 'src="../static/img/full-guides-cta.svg"' not in page:
            errors.append(f"roles/{role}.md image paths are wrong")
        data_rows = [ln for ln in page.splitlines() if ln.startswith("| **")]
        if len(data_rows) != len(rows):
            errors.append(f"roles/{role}.md has {len(data_rows)} rows, expected {len(rows)}")
        parsed_dates = []
        for q, line in zip(rows, data_rows):
            cols = split_row(line)
            if len(cols) != 7:
                errors.append(f"roles/{role}.md row for {q['id']} has {len(cols)} columns")
                continue
            if not in_display_window(q, generated):
                errors.append(f"displayed row {q['id']} is outside the 7-day window")
            if render_row(q, role) not in page or render_row(q, role) not in block:
                errors.append(f"row for {q['id']} drifted from the shared table renderer")
            if q.get("related_guide"):
                if with_utm(q["related_guide"], role) not in cols[4]:
                    errors.append(f"guide link missing for {q['id']}")
            elif cols[4] != "—":
                errors.append(f"unexpected guide for {q['id']}")
            if CTA_TEXT not in cols[5] or table_url not in cols[5]:
                errors.append(f"CTA cell wrong for {q['id']}")
            parsed_dates.append(cols[6])
        if parsed_dates != [q["date_added"] for q in rows]:
            errors.append(f"roles/{role}.md is not sorted newest first")
        hidden = [q for q in data["questions"] if q["role"] == role and q["id"] not in shown_ids]
        for q in hidden:
            if render_row(q, role) in page or render_row(q, role) in block:
                errors.append(f"row for {q['id']} is outside the 7-day window but still displayed")
        resolve_targets(page_path, page, errors)
    for err in errors:
        print("INVALID:", err)
    print(f"validated README.md and {len(ROLE_ORDER)} role pages, issues: {len(errors)}")
    return not errors


def main():
    data = json.load(open(QUESTIONS, encoding="utf-8"))
    if "--check" in sys.argv:
        sys.exit(0 if check(data) else 1)
    unknown = sorted({q.get("role") for q in data["questions"]} - set(ROLE_ORDER))
    if unknown:
        sys.exit(f"questions.json has roles not in ROLE_ORDER: {unknown}")
    for role in ROLE_ORDER:
        if role not in data.get("roles", {}):
            sys.exit(f"questions.json is missing roles.{role}")
    readme = open(README, encoding="utf-8").read()
    if readme.count(START) != 1 or readme.count(END) != 1:
        sys.exit("README.md must contain exactly one TABLE_START and one TABLE_END marker")
    generated = parse_generated_at(data)
    display_data = with_displayed(data)
    counts = {r: sum(1 for q in display_data["questions"] if q["role"] == r) for r in ROLE_ORDER}
    latest = max((q["date_added"] for q in data["questions"]), key=lambda d: date_key(d, generated), default="")
    year = str(generated.year)

    readme = upsert(
        readme, BROWSE_START, BROWSE_END, build_browse(data, counts),
        lambda text, block: insert_after_line_containing(
            text, "Get real-time AI interview assistance with Linkjob AI", block),
    )
    readme = upsert(
        readme, LOG_START, LOG_END, build_update_log(data, latest, year),
        lambda text, block: insert_after_line_containing(text, BROWSE_END, block),
    )
    readme = upsert(
        readme, FAQ_START, FAQ_END, build_faq(data, year),
        lambda text, block: insert_before_line_containing(text, "## 🙌 Contributing", block),
    )
    pre, rest = readme.split(START, 1)
    _, post = rest.split(END, 1)
    readme = pre + START + "\n" + build_block(display_data) + END + post

    os.makedirs(ROLES_DIR, exist_ok=True)
    for role in ROLE_ORDER:
        path = os.path.join(ROLES_DIR, f"{role}.md")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(build_role_page(display_data, role, latest, year))
    with open(README, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(readme)
    print(f"README.md updated: {len(display_data['questions'])} of {len(data['questions'])} stored questions rendered")
    for role in ROLE_ORDER:
        print(f"roles/{role}.md updated: {counts[role]} questions")
    if not validate(data, year, latest):
        sys.exit(1)


if __name__ == "__main__":
    main()
