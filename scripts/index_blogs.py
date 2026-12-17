#!/usr/bin/env python3
"""Index Linkjob AI blog/guide posts from the sitemaps + RSS and verify each URL live.
Writes data/linkjob_blogs.json"""
import json, re, sys, html, concurrent.futures as cf, urllib.request, urllib.error, datetime

UA = {"User-Agent": "Mozilla/5.0 (compatible; linkjob-repo-indexer/1.0)"}
def get(url, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read().decode("utf-8", "replace"), r.geturl()

def locs(url):
    _, body, _ = get(url)
    return re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", body)

sources = {}
for sm in ["https://www.linkjob.ai/interview-questions/sitemap.xml",
           "https://www.linkjob.ai/hub/sitemap.xml",
           "https://www.linkjob.ai/sitemap-0.xml"]:
    for u in locs(sm):
        sources.setdefault(u, set()).add(sm)

rss_meta = {}
try:
    _, rss, _ = get("https://www.linkjob.ai/interview-questions/rss")
    for item in re.findall(r"<item>(.*?)</item>", rss, re.S):
        link = re.search(r"<link>\s*([^<\s]+)", item)
        title = re.search(r"<title>(.*?)</title>", item, re.S)
        date = re.search(r"<pubDate>(.*?)</pubDate>", item, re.S)
        if link:
            t = title.group(1) if title else ""
            t = re.sub(r"<!\[CDATA\[|\]\]>", "", t.strip())
            rss_meta[link.group(1).strip()] = {"title": html.unescape(t), "pubDate": date.group(1).strip() if date else None}
except Exception as e:
    print("rss error", e, file=sys.stderr)

def check(u):
    try:
        st, body, final = get(u)
    except urllib.error.HTTPError as e:
        return u, e.code, None, None, None
    except Exception as e:
        return u, str(e), None, None, None
    t = re.search(r"<title[^>]*>(.*?)</title>", body, re.S)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S)
    clean = lambda m: html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else None
    return u, st, clean(t), clean(h1), final

urls = sorted(sources)
results = {}
with cf.ThreadPoolExecutor(8) as ex:
    for u, st, t, h1, final in ex.map(check, urls):
        results[u] = (st, t, h1, final)

posts = []
for u in urls:
    st, t, h1, final = results[u]
    path = u.replace("https://www.linkjob.ai", "")
    is_cat = "/category/" in path
    section = path.strip("/").split("/")[0] if path.strip("/") else "home"
    rm = rss_meta.get(u) or rss_meta.get(u.rstrip("/"))
    posts.append({
        "url": u,
        "section": section,
        "is_category_page": is_cat,
        "status": st,
        "final_url": final,
        "title": (rm or {}).get("title") or h1 or t,
        "h1": h1,
        "html_title": t,
        "pubDate": (rm or {}).get("pubDate"),
        "slug": path.strip("/").split("/")[-1] if path.strip("/") else "",
        "sources": sorted(sources[u]),
    })

out = {
    "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
    "note": "https://www.linkjob.ai/blog returns 404; Linkjob AI's blog/guide content lives under /interview-questions/ (RSS: /interview-questions/rss) and /hub/.",
    "counts": {},
    "posts": posts,
}
for p in posts:
    k = p["section"] + ("_category" if p["is_category_page"] else "")
    out["counts"][k] = out["counts"].get(k, 0) + 1
out["counts"]["rss_items"] = len(rss_meta)
out["counts"]["total_urls"] = len(posts)
out["counts"]["status_200"] = sum(1 for p in posts if p["status"] == 200)
json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else "data/linkjob_blogs.json", "w"), indent=2, ensure_ascii=False)
print(json.dumps(out["counts"], indent=1))
bad = [(p["url"], p["status"]) for p in posts if p["status"] != 200]
print("non-200:", bad)
