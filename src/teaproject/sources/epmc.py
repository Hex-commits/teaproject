import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HEADERS = {"User-Agent": "teaproject/0.1"}
BASE = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"


def search(query, page_size=15, tries=4):
    """Return Europe PMC open-access results for a query, retrying on server errors."""
    params = {"query": "(%s) AND OPEN_ACCESS:y" % query, "format": "json",
              "resultType": "core", "pageSize": page_size}
    url = BASE + "?" + urllib.parse.urlencode(params)
    for attempt in range(tries):
        try:
            request = urllib.request.Request(url, headers=HEADERS)
            return json.load(urllib.request.urlopen(request, timeout=60))["resultList"]["result"]
        except urllib.error.HTTPError as error:
            if error.code not in (429, 500, 502, 503) or attempt == tries - 1:
                raise
            time.sleep(10 * (attempt + 1))
        except OSError:
            if attempt == tries - 1:
                raise
            time.sleep(10 * (attempt + 1))


def summary(work):
    """Reduce a Europe PMC record to the fields kept in the log."""
    return {"doi": work.get("doi"), "pmcid": work.get("pmcid"), "title": work.get("title"),
            "year": work.get("pubYear"), "lic": work.get("license"), "cites": work.get("citedByCount"),
            "venue": (work.get("journalInfo") or {}).get("journal", {}).get("title")}


def main(log_path):
    """Run every query from stdin and write the log, keeping hits from queries that succeeded.

    Args:
        log_path: JSON file the hits are written to.
    """
    log = {}
    for line in sys.stdin:
        if "\t" not in line:
            continue
        key, query = line.rstrip("\n").split("\t", 1)
        try:
            log[key] = [summary(work) for work in search(query)]
        except OSError as error:
            print("##", key, "FAILED", error)
            continue
        print("##", key)
        for hit in log[key]:
            print("  %s %-12s %4s %-11s %-34s %s" % (hit["year"], hit["lic"], hit["cites"], hit["pmcid"],
                                                   hit["doi"] or "", (hit["title"] or "")[:90]))
        time.sleep(1)
    with open(log_path, "w") as handle:
        json.dump(log, handle, indent=1)
