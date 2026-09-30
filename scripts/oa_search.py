"""Search OpenAlex for open-access works and save the hits as a search log.

Usage: python3 scripts/oa_search.py LOG.json < queries.txt
Each input line is "key<TAB>query". Prints year, OA status, licence,
citation count, DOI and title per hit, and writes all hits to LOG.json.
"""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HEADERS = {"User-Agent": "teaproject/0.1"}


def search(query, per_page=15, tries=6):
    """Return OpenAlex open-access works for a query, retrying on rate limits and server errors."""
    url = ("https://api.openalex.org/works?per-page=%d&filter=open_access.is_oa:true&search=%s"
           % (per_page, urllib.parse.quote(query)))
    for attempt in range(tries):
        try:
            request = urllib.request.Request(url, headers=HEADERS)
            return json.load(urllib.request.urlopen(request, timeout=60))["results"]
        except urllib.error.HTTPError as error:
            if error.code not in (429, 500, 502, 503) or attempt == tries - 1:
                raise
            wait = error.headers.get("Retry-After")
            wait = int(wait) if wait and wait.isdigit() else 15 * (attempt + 1)
            if wait > 300:
                raise
            time.sleep(wait)


def summary(work):
    """Reduce an OpenAlex work to the fields kept in the log."""
    location = work.get("best_oa_location") or {}
    source = (work.get("primary_location") or {}).get("source") or {}
    return {"doi": work.get("doi"), "title": work.get("title"), "year": work.get("publication_year"),
            "oa": work["open_access"]["oa_status"], "lic": location.get("license"),
            "cites": work.get("cited_by_count"), "venue": source.get("display_name")}


def main():
    """Run every query from stdin and write the log, keeping hits from queries that succeeded."""
    log = {}
    for line in sys.stdin:
        if "\t" not in line:
            continue
        key, query = line.rstrip("\n").split("\t", 1)
        try:
            log[key] = [summary(work) for work in search(query)]
        except urllib.error.HTTPError as error:
            print("##", key, "FAILED", error.code)
            continue
        print("##", key)
        for hit in log[key]:
            print("  %s %-7s %-12s %4s %-38s %s" % (hit["year"], hit["oa"], hit["lic"], hit["cites"],
                                                   (hit["doi"] or "")[16:], (hit["title"] or "")[:95]))
        time.sleep(2)
    with open(sys.argv[1], "w") as handle:
        json.dump(log, handle, indent=1)


if __name__ == "__main__":
    main()
