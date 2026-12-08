"""Write the field-by-field part of docs/uslhs-crosscheck.md from data/uslhs/catalog-matches.tsv.

The hand-written part of the report (method, stays, keeper records) lives in
docs/uslhs-crosscheck.intro.md; this script appends the generated tables after it.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
data = json.loads((ROOT / "data/lighthouses.json").read_text())
by_id = {l["id"]: l for l in data["lighthouses"]}
rows = list(csv.reader(open(ROOT / "data/uslhs/catalog-matches.tsv", newline=""), delimiter="\t"))[1:]
CAT = "https://archives.uslhs.org/places/"


def parts(r):
    vals = r[5] if len(r) > 5 else ""
    if "~|~" not in vals:
        return None, None
    ours, theirs = vals.split("~|~")  # written as "a~b~c~d~|~e~f~..." by the browser export
    o = dict(zip(["established", "firstLit", "heightFt", "deactivated"], ours.split("~")))
    t = dict(zip(["est", "tower", "ht", "focal", "disc", "active"], theirs.split("~")))
    return o, t


def name(r):
    l = by_id[r[0]]
    return f"[{l['name']}]({CAT}{r[1]}) ({l['state']})"


def table(title, intro, header, flag, cells):
    sel = [r for r in rows if flag in (r[4] if len(r) > 4 else "").split(",")]
    out = [f"## {title} ({len(sel)})", "", intro, "", "| Lighthouse | " + " | ".join(header) + " |",
           "|---|" + "---|" * len(header)]
    for r in sorted(sel, key=lambda r: (by_id[r[0]]["state"], by_id[r[0]]["name"])):
        o, t = parts(r)
        out.append(f"| {name(r)} | " + " | ".join(c or "–" for c in cells(r, o, t)) + " |")
    return "\n".join(out) + "\n"


matched = {r[0] for r in rows}
slug_count = {}
for r in rows:
    slug_count.setdefault(r[1], []).append(r[0])
dups = {s: ids for s, ids in slug_count.items() if len(ids) > 1}
unmatched = sorted((l for l in data["lighthouses"] if l["id"] not in matched), key=lambda l: (l["state"], l["name"]))

sections = [
    table("Coordinates more than 2 km apart",
          "Distance between our coordinates and the catalogue's. Most large gaps are errors on the USLHS side "
          "(for example Boston Light's latitude is given as 40° rather than 42°), so our coordinates were not changed. "
          "Gaps of a few kilometres are worth a look.",
          ["Distance (km)"], "geo", lambda r, o, t: [r[3]]),
    table("Station established year differs",
          "Our `established` (Wikidata inception) against the catalogue's year established and tower years. "
          "Many differ by a year or two, or because one side counts the first tower and the other the current one.",
          ["Ours", "USLHS established", "USLHS tower"], "est",
          lambda r, o, t: [o["established"], t["est"], t["tower"]]),
    table("First-lit year not among the catalogue's years",
          "Our `firstLit` (Wikidata service entry) does not match the catalogue's year established or any tower year.",
          ["Ours", "USLHS established", "USLHS tower"], "lit",
          lambda r, o, t: [o["firstLit"], t["est"], t["tower"]]),
    table("Height differs by more than 3 ft",
          "Our `heightFt` (structure height from Wikidata) against the catalogue's height to the lantern and focal "
          "height above water. These measure different things, so a difference is not necessarily an error.",
          ["Ours (ft)", "USLHS base to lantern", "USLHS focal height"], "ht",
          lambda r, o, t: [o["heightFt"], t["ht"], t["focal"]]),
    table("Deactivation year differs",
          "Our `deactivated` (Wikidata service retirement) against the catalogue's year discontinued.",
          ["Ours", "USLHS discontinued"], "disc", lambda r, o, t: [o["deactivated"], t["disc"]]),
]

dup_lines = [f"## Several of our entries match one USLHS record ({len(dups)})", "",
             "These may be duplicates in our catalogue (often one Wikidata item per tower), or USLHS may treat "
             "range lights or successive towers as one station.", ""]
for s, ids in sorted(dups.items()):
    dup_lines.append(f"- [{s}]({CAT}{s}): " + ", ".join(f"{by_id[i]['name']} (`{i}`)" for i in ids))

un_lines = [f"## Not matched to a USLHS record ({len(unmatched)})", "",
            "No catalogue record with the same name in the same state, or only a partial name match that was too "
            "uncertain to use. Many are private aids, replicas, crib lights or entries the catalogue files under "
            "another name.", "",
            ", ".join(f"{l['name']} ({l['state']})" for l in unmatched)]

intro = (ROOT / "docs/uslhs-crosscheck.intro.md").read_text().rstrip() + "\n\n"
(ROOT / "docs/uslhs-crosscheck.md").write_text(
    intro + "\n".join(sections) + "\n" + "\n".join(dup_lines) + "\n\n" + "\n".join(un_lines) + "\n")
print("flags:", {f: sum(f in r[4].split(",") for r in rows if len(r) > 4) for f in ["geo", "est", "lit", "ht", "disc"]},
      "dups", len(dups), "unmatched", len(unmatched))
