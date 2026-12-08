"""Add U.S. Lighthouse Society (USLHS) cross-check results to data/lighthouses.json.

Inputs (made 2026-12-08 from archives.uslhs.org, which the cloud build environment cannot reach,
so they are kept in the repo rather than re-fetched):

  data/uslhs/catalog-matches.tsv  one row per lighthouse matched to a USLHS Lighthouse Research Catalog
                                  record, with the fields that disagree ("flags") and both sides' values
  data/uslhs/logbooks.tsv         keeper/station logbooks the catalogue holds, by USLHS record slug

What it does, idempotently (safe to re-run, and needed again after scripts/import-wikidata.py,
which rebuilds links, journals and fact sources):

  - adds a "USLHS Lighthouse Research Catalog" link to every matched lighthouse;
  - cites the catalogue record as a fact source where none of its year or height fields
    conflict with ours (coordinate differences are ignored: many USLHS coordinates are wrong);
  - lists the catalogue's logbooks under the lighthouse's keeper journals and records.

Nothing is copied from USLHS beyond record titles, years and links.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "lighthouses.json"
ACCESSED = "2026-12-08"
CATALOG = "https://archives.uslhs.org"
LINK_LABEL = "USLHS Lighthouse Research Catalog"
HOLDER = "U.S. Lighthouse Society, Lighthouse Research Catalog"

data = json.loads(DATA.read_text())
by_id = {l["id"]: l for l in data["lighthouses"]}
sources = {s["id"]: s for s in data["sources"]}

with open(ROOT / "data/uslhs/catalog-matches.tsv", newline="") as f:
    matches = [r for r in csv.reader(f, delimiter="\t")][1:]
with open(ROOT / "data/uslhs/logbooks.tsv", newline="") as f:
    logbooks = [r for r in csv.reader(f, delimiter="\t")][1:]

slug_to_ids = {}
linked = cited = 0
for row in matches:
    lid, slug, flags = row[0], row[1], set(filter(None, (row[4] if len(row) > 4 else "").split(",")))
    l = by_id.get(lid)
    if not l:
        print(f"skip {lid}: not in catalogue")
        continue
    slug_to_ids.setdefault(slug, []).append(lid)
    url = f"{CATALOG}/places/{slug}"
    sid = f"uslhs-rc-{slug}"
    sources.setdefault(sid, {
        "id": sid,
        "title": f"U.S. Lighthouse Society, Lighthouse Research Catalog: {l['name']}",
        "url": url,
        "accessed": ACCESSED,
    })
    if not any(k["url"] == url for k in l["links"]):
        l["links"].append({"label": LINK_LABEL, "url": url})
        linked += 1
    if not (flags - {"geo"}) and sid not in l["factSources"]:
        l["factSources"].append(sid)
        cited += 1

added_logs = 0
for slug, title, year, node in logbooks:
    url = CATALOG + node
    for lid in slug_to_ids.get(slug, []):
        l = by_id[lid]
        if any(j["url"] == url for j in l["journals"]):
            continue
        l["journals"].append({
            "title": title,
            "holder": HOLDER,
            "url": url,
            "note": "Scanned station record, catalogued by USLHS as a logbook.",
        })
        added_logs += 1

data["sources"] = sorted(sources.values(), key=lambda s: s["id"])
DATA.write_text(json.dumps(data, indent=1, ensure_ascii=False))
print(f"links added {linked}, USLHS cited for facts on {cited}, logbooks added {added_logs}")
