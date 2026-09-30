"""Check open-access status, licence and Europe PMC id for papers.

Usage: reads lines of "key DOI-or-title" from stdin and prints
key, OA status, licence, DOI, PMCID, year and title (tab-separated).
Uses the OpenAlex API (no key needed) and the Europe PMC search API.
"""
import json
import sys
import urllib.parse
import urllib.request

HEADERS = {"User-Agent": "teaproject/0.1"}


def get(url):
    """Fetch a URL and parse the JSON body."""
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=30))


def lookup(query):
    """Return the OpenAlex work for a DOI or the best title match."""
    if query.startswith("10."):
        return get("https://api.openalex.org/works/doi:" + query)
    return get("https://api.openalex.org/works?per-page=1&search=" + urllib.parse.quote(query))["results"][0]


def pmcid(doi):
    """Return the Europe PMC PMCID for a DOI, or '-'."""
    if not doi:
        return "-"
    url = ("https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=lite&query=DOI:%22"
           + urllib.parse.quote(doi) + "%22")
    hits = get(url)["resultList"]["result"]
    return hits[0].get("pmcid") or "-" if hits else "-"


def main():
    """Print one line per input key."""
    for line in sys.stdin:
        if not line.strip():
            continue
        key, query = line.strip().split(" ", 1)
        try:
            work = lookup(query)
            doi = (work.get("doi") or "").replace("https://doi.org/", "")
            best = work.get("best_oa_location") or {}
            print(f"{key}\t{work['open_access']['oa_status']}\tlic={best.get('license')}\t{doi}\t"
                  f"pmc={pmcid(doi)}\t{work.get('publication_year')}\t| {work['title'][:80]}")
        except Exception as exc:
            print(key, "ERR", exc)


if __name__ == "__main__":
    main()
