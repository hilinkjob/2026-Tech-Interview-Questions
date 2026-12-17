#!/usr/bin/env python3
"""Render the role tables in README.md from data/questions.json.

Only the block between <!-- TABLE_START --> and <!-- TABLE_END --> is replaced,
so the rest of the README (title, CTAs, etc.) is preserved.

Usage:  python3 scripts/render_readme.py [--check]
  --check : verify every related_guide URL exists in data/linkjob_blogs.json
            with HTTP 200 and exit non-zero otherwise (no write).
"""
import json, os, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUESTIONS = os.path.join(ROOT, "data", "questions.json")
BLOGS = os.path.join(ROOT, "data", "linkjob_blogs.json")
README = os.path.join(ROOT, "README.md")
START, END = "<!-- TABLE_START -->", "<!-- TABLE_END -->"

ROLE_ORDER = ["swe", "data", "pm", "ml"]
ROLE_HEADINGS = {
    "swe": "💻 Software Engineering (SWE)",
    "data": "📊 Data Science &amp; Analytics (Data)",
    "pm": "🧭 Product Management (PM)",
    "ml": "🤖 Machine Learning &amp; AI (ML)",
}
CTA_TEXT = "Real-Time AI Interview Assistant by Linkjob.ai"
MONTHS = {m: i for i, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}


def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def date_key(d):
    try:
        mon, day = d.split()
        return (MONTHS.get(mon, 0), int(day))
    except Exception:
        return (0, 0)


def with_utm(url, role):
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}utm_source=github&utm_medium=blog_link&utm_campaign={role}"


def cta(role):
    return f"[{CTA_TEXT}](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign={role})"


def build_block(data):
    qs = data["questions"]
    out = []
    latest = max((q["date_added"] for q in qs), key=date_key, default="")
    counts = {r: sum(1 for q in qs if q["role"] == r) for r in ROLE_ORDER}
    out.append(f"<p align=\"center\"><sub>Last updated: <b>{latest}, 2026</b> · {len(qs)} questions · "
               + " · ".join(f"{r.upper()} {counts[r]}" for r in ROLE_ORDER) + "</sub></p>")
    out.append("")
    for role in ROLE_ORDER:
        rows = sorted([q for q in qs if q["role"] == role], key=lambda q: date_key(q["date_added"]), reverse=True)
        open_attr = " open" if role == "swe" else ""
        out.append(f"<details{open_attr}>")
        out.append(f"<summary><b>{ROLE_HEADINGS[role]}</b> — {len(rows)} questions</summary>")
        out.append("")
        out.append("| Company | Role / Track | Round | Question | Related Guide | Real-Time AI Help | Date Added |")
        out.append("| --- | --- | --- | --- | --- | --- | --- |")
        for q in rows:
            guide = f"[📖 Guide]({with_utm(q['related_guide'], role)})" if q.get("related_guide") else "—"
            out.append("| " + " | ".join([
                f"**{esc(q['company'])}**", esc(q["track"]), esc(q["round"]), esc(q["question"]),
                guide, cta(role), esc(q["date_added"]),
            ]) + " |")
        out.append("")
        out.append("</details>")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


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


def main():
    data = json.load(open(QUESTIONS))
    if "--check" in sys.argv:
        sys.exit(0 if check(data) else 1)
    readme = open(README, encoding="utf-8").read()
    if readme.count(START) != 1 or readme.count(END) != 1:
        sys.exit("README.md must contain exactly one TABLE_START and one TABLE_END marker")
    pre, rest = readme.split(START, 1)
    _, post = rest.split(END, 1)
    new = pre + START + "\n" + build_block(data) + END + post
    open(README, "w", encoding="utf-8").write(new)
    print(f"README.md updated: {len(data['questions'])} questions rendered")


if __name__ == "__main__":
    main()
