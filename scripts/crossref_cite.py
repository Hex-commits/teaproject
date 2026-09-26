"""Resolve DOIs or free-text references to APA-style citations via Crossref.

Usage: reads lines of "key DOI-or-query" from stdin, prints "key :: citation".
"""
import json, sys, urllib.request, urllib.parse, re
H={"User-Agent":"teaproject-citations/0.1"}
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=30))['message']
def apa(m):
    au=m.get('author',[])
    names=[f"{a.get('family','')}, {' '.join(p[0]+'.' for p in re.split(r'[\s-]+',a.get('given','')) if p)}".strip(', ') for a in au]
    if len(names)>20: names=names[:19]+['… '+names[-1]]
    a=', '.join(names[:-1])+(', & ' if len(names)>1 else '')+names[-1] if names else ''
    y=(m.get('published-print') or m.get('published-online') or m.get('issued'))['date-parts'][0][0]
    t=re.sub('<[^>]+>','',m['title'][0]); j=(m.get('container-title') or [''])[0]
    vi=m.get('volume',''); iss=f"({m['issue']})" if m.get('issue') else ''; pg=m.get('page') or m.get('article-number','')
    return f"{a} ({y}). {t}. *{j}*" + (f", *{vi}*{iss}" if vi else '') + (f", {pg}" if pg else '') + f". https://doi.org/{m['DOI']}"
out={}
for line in sys.stdin:
    k,q=line.strip().split(' ',1)
    try:
        m=get("https://api.crossref.org/works/"+urllib.parse.quote(q)) if q.startswith('10.') else get("https://api.crossref.org/works?rows=1&query.bibliographic="+urllib.parse.quote(q))['items'][0]
        out[k]=apa(m)
    except Exception as e: out[k]=f"ERR {e}"
    print(k,'::',out[k])
