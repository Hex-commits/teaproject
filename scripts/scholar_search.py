"""Search Google Scholar and save parsed results as JSON.

Usage: python3 scripts/scholar_search.py OUT.json "query one" "query two" ...
Sleeps between queries to avoid rate limiting. Exits with "CAPTCHA" if Scholar blocks the request.
"""
import re, html, json, sys, time, random, urllib.parse, urllib.request
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0 Safari/537.36"
def clean(s): return html.unescape(re.sub(r'<[^>]+>', '', s)).strip()
def search(q):
    url = "https://scholar.google.com/scholar?hl=en&q=" + urllib.parse.quote_plus(q)
    t = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30).read().decode('utf8', 'ignore')
    if 'gs_captcha' in t or 'unusual traffic' in t: raise SystemExit("CAPTCHA")
    out = []
    for blk in re.findall(r'<div class="gs_r gs_or gs_scl".*?(?=<div class="gs_r gs_or gs_scl"|<div id="gs_bdy_ftr"|$)', t, re.S):
        h3 = re.search(r'<h3 class="gs_rt".*?</h3>', blk, re.S)
        link = re.search(r'<h3 class="gs_rt"[^>]*>.*?<a[^>]*href="([^"]+)"', blk, re.S)
        pdf = re.search(r'<div class="gs_or_ggsm".*?href="([^"]+)"', blk, re.S)
        meta = re.search(r'<div class="gs_a">(.*?)</div>', blk, re.S)
        cited = re.search(r'>Cited by (\d+)<', blk)
        out.append({"title": clean(h3.group(0)) if h3 else None, "url": html.unescape(link.group(1)) if link else None,
                    "fulltext": html.unescape(pdf.group(1)) if pdf else None, "meta": clean(meta.group(1)) if meta else None,
                    "cited_by": int(cited.group(1)) if cited else 0})
    return out
res = {}
for q in sys.argv[2:]:
    res[q] = search(q); time.sleep(random.uniform(6, 11))
json.dump(res, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
for q, r in res.items():
    print("\n##", q)
    for x in r: print(f"- [{x['cited_by']}] {x['title']}\n    {x['meta']}\n    url={x['url']}\n    ft={x['fulltext']}")
