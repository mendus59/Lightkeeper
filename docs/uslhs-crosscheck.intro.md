# Cross-check against the U.S. Lighthouse Society (USLHS)

Checked 2026-12-08 against [uslhs.org](https://uslhs.org/) and its [Lighthouse Research Catalog](https://archives.uslhs.org/). USLHS text and images are copyrighted, so nothing was copied: the catalogue is cited and linked, and only titles, years and measurements are compared. Where the two sides disagree, both values are listed below and our data was left as it was.

## Summary

- **704 of our 938 lighthouses** were matched to a catalogue record (same state, same name, or a partial name match within 2 km). Each now links to its record.
- **322** of those have no conflicting year or height, so the catalogue record is also cited as a fact source.
- **382** have at least one difference, listed in the tables below: 134 established years, 157 first-lit years, 178 heights, 59 deactivation years and 43 coordinate gaps over 2 km. Most look like differences of definition (station founded vs current tower, structure height vs focal height), not errors, but each one names both values so it can be checked.
- **75 keeper and station logbooks** that the catalogue holds as scans, at 41 lighthouses, were added to those lighthouses' keeper journals and records.
- **Overnight stays:** 51 of our 58 stays are listed by USLHS and now cite it. 12 stays were added from USLHS listings after checking each operator's own page, and 8 were corrected. See below.
- 234 lighthouses had no confident match; they are listed at the end.

## How the match was made

uslhs.org cannot be reached from the cloud build environment, so the catalogue was read in a browser on 2026-12-08. All 1,202 records the catalogue files as light stations were read, and each of ours was matched within its state by name (ignoring words like "Light" and "Lighthouse"), using alternate names, and preferring the nearest record. The result is kept in `data/uslhs/catalog-matches.tsv` and applied by `scripts/apply-uslhs.py`, which must be run again after a Wikidata re-import. These tables are written by `scripts/uslhs-report.py`.

Matches by partial name (79) were only accepted within 2 km. Six were corrected or removed by hand: Cape Fear, Crown Point and Cape Elizabeth's western tower now point at the right record, and Charleston Light and the two New Castle range lights were removed as uncertain. Trinity Shoal Light matched a record USLHS marks "never built"; it is kept but should be checked.

## Overnight stays

USLHS lists stays in 13 states and Canada ([accommodations](https://uslhs.org/travel/accommodations)). Each listing was compared with our stays, and every change below was checked on the operator's own site on 2026-12-08.

**Added (12):** Carquinez Strait (CA, rental of the house at the Glen Cove Marina lighthouse), Bakers Island (MA, members' overnights), West Dennis (MA, the Lighthouse Inn), St. Helena Island (MI, GLLKA keeper program), Au Sable (MI, NPS month-long volunteers), Forty Mile Point (MI, RV guest keepers), South Fox Island (MI, volunteer work weeks), Port Washington (WI, resident keeper program), and Raspberry Island, Devils Island, Michigan Island and Sand Island (WI, Apostle Islands NPS volunteer keepers; at Sand Island volunteers live in a cabin, not the lighthouse). Devils and Michigan Island come from the NPS page, not USLHS.

**Corrected (8):**
- Charity Island (MI): booking link was a travel-site listing; now the owners' rental page (six-night minimum; its rates are from 2022).
- Brown's Point (WA): link was Wikipedia; now the Points Northeast Historical Society rental page. That page no longer describes the renter as an honorary keeper, which USLHS and earlier reports do; the note says so.
- Big Sable, Little Sable, Ludington, Manistee and White River (MI): link was a TV news story; now Lakeshore Keepers' volunteer page, which says resident keeper places for 2027 were full as of Nov 2, 2026.
- Burnt Coat Harbor (ME): now the station's own rental page rather than an American Lighthouse Foundation page.
- Pemaquid Point (ME): now the rental agency's booking page. USLHS says the apartment has a queen bed; the agency says a double bed plus a sofa bed.
- Seguin Island (ME): added the members-only guest quarters and campground that USLHS and the Friends of Seguin list, alongside the volunteer caretakers.
- Pottawatomie (WI): added the Friends of Rock Island docent page (applications due December 31).

**Listed by USLHS but not added:**
- Thacher and Straitsmouth Islands (MA): the association's site says keepers live on the islands June to August but no longer describes a volunteer keeper program or how to apply.
- Eagle River and the Sand Hills fog signal house (MI): USLHS points only to private Airbnb listings, which could not be checked.
- Frying Pan Tower (NC): the operator's trip calendar page is gone (404) and its volunteer page no longer mentions overnight stays.
- Cape Hatteras National Seashore and Oregon State Parks volunteer hosts: these are general park volunteer programs, not stays at a named lighthouse.
- Cheboygan River Front Range (MI) and Smithfield Station (VA) are not in our catalogue.

**Out of date on USLHS:** the South Fox Island link (southfox.org) is a 404; the association is now at southfoxlighthouse.org. The NPS Apostle Islands link moved to a new address. GLLKA's volunteer list still names the Sable Points Lighthouse Keepers Association, now Lakeshore Keepers.

Stays we list that USLHS does not name: Browns Head, Burnt Island and Goose Rocks (ME), Haig Point (SC), Manistee (MI), and Devils and Michigan Island (WI). That is not a sign they are wrong.

## Histories and keeper records

- **Histories** are quoted Wikipedia lead paragraphs. USLHS publishes no per-lighthouse history text on its site; its catalogue holds scans of Keeper's Log magazine articles (about 380), which are copyrighted and were not compared sentence by sentence. The dates in our histories were checked indirectly through the year comparisons below.
- **Keeper records:** the catalogue holds Registers of Lighthouse Keepers scans for about 560 stations and keeper lists for about 670. These are reachable through the new catalogue link on each lighthouse. Only documents USLHS catalogues as logbooks were added as journal entries (payroll pages, a shipwreck report, a petition and a visitors' log that USLHS files under that type were left out).
- Our existing journal entries point to the National Archives (RG 26 station logs); none conflicted with USLHS.
