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

## Coordinates more than 2 km apart (43)

Distance between our coordinates and the catalogue's. Most large gaps are errors on the USLHS side (for example Boston Light's latitude is given as 40° rather than 42°), so our coordinates were not changed. Gaps of a few kilometres are worth a look.

| Lighthouse | Distance (km) |
|---|---|
| [Cape St. Elias Light](https://archives.uslhs.org/places/cape-st-elias) (AK) | 131.3 |
| [Choctaw Point Light](https://archives.uslhs.org/places/choctaw-point) (AL) | 3.3 |
| [Carquinez Strait Light](https://archives.uslhs.org/places/carquinez-strait) (CA) | 13.5 |
| [Punta Gorda Light](https://archives.uslhs.org/places/punta-gorda) (CA) | 27.1 |
| [Liston Range Front Light](https://archives.uslhs.org/places/liston-range-front) (DE) | 5.2 |
| [Marcus Hook Range Front Light](https://archives.uslhs.org/places/marcus-hook-range-front) (DE) | 3.6 |
| [Reedy Island Range Rear Light](https://archives.uslhs.org/places/reedy-island-range-rear) (DE) | 10.7 |
| [Alligator Reef Light](https://archives.uslhs.org/places/alligator-reef) (FL) | 5.6 |
| [Cape Florida Light](https://archives.uslhs.org/places/cape-florida) (FL) | 7.3 |
| [Cape San Blas Light](https://archives.uslhs.org/places/cape-san-blas) (FL) | 16.5 |
| [Cape St. George Light](https://archives.uslhs.org/places/cape-st-george) (FL) | 19.7 |
| [St. Johns Light](https://archives.uslhs.org/places/st-johns) (FL) | 38.3 |
| [St. Johns River Light](https://archives.uslhs.org/places/st-johns-river) (FL) | 39.9 |
| [Tybee Island Range Front Light](https://archives.uslhs.org/places/tybee-island-range-front) (GA) | 6.7 |
| [Ship Shoal Light](https://archives.uslhs.org/places/ship-shoal) (LA) | 185.2 |
| [Bakers Island Light](https://archives.uslhs.org/places/bakers-island) (MA) | 284.3 |
| [Boston Light](https://archives.uslhs.org/places/boston) (MA) | 222.3 |
| [Long Island Head Light](https://archives.uslhs.org/places/long-island-head) (MA) | 4.4 |
| [Race Point Light](https://archives.uslhs.org/places/race-point) (MA) | 174.5 |
| [Fog Point Light](https://archives.uslhs.org/places/fog-point) (MD) | 3.3 |
| [Seven Foot Knoll Light](https://archives.uslhs.org/places/seven-foot-knoll) (MD) | 22.5 |
| [Bear Island Light](https://archives.uslhs.org/places/bear-island) (ME) | 38.1 |
| [Blue Hill Bay Light](https://archives.uslhs.org/places/blue-hill-bay) (ME) | 48.4 |
| [Grindel Point Light](https://archives.uslhs.org/places/grindle-point) (ME) | 982.6 |
| [Winter Harbor Light](https://archives.uslhs.org/places/winter-harbor) (ME) | 52.4 |
| [Middle Island Light](https://archives.uslhs.org/places/middle-island) (MI) | 5186.7 |
| [Minneapolis Shoal Light Station](https://archives.uslhs.org/places/minneapolis-shoal) (MI) | 5.1 |
| [Squaw Island Light](https://archives.uslhs.org/places/squaw-island) (MI) | 130.0 |
| [Split Rock Lighthouse](https://archives.uslhs.org/places/split-rock) (MN) | 23.0 |
| [Roanoke River Light](https://archives.uslhs.org/places/roanoke-river) (NC) | 14.5 |
| [Cross Ledge Light](https://archives.uslhs.org/places/cross-ledge) (NJ) | 5.2 |
| [Blackwell Island Light](https://archives.uslhs.org/places/blackwell-island) (NY) | 3.9 |
| [Oswego Harbor West Pierhead Light](https://archives.uslhs.org/places/oswego-harbor-west-pierhead) (NY) | 44.8 |
| [Shinnecock Light](https://archives.uslhs.org/places/shinnecock) (NY) | 29.2 |
| [Toledo Harbor Light](https://archives.uslhs.org/places/toledo-harbor) (OH) | 9.4 |
| [Morris Island Light](https://archives.uslhs.org/places/morris-island-old-charleston) (SC) | 8.0 |
| [Sabine Bank Light](https://archives.uslhs.org/places/sabine-bank) (TX) | 35.5 |
| [Chesapeake Light](https://archives.uslhs.org/places/chesapeake) (VA) | 111.2 |
| [Lambert Point Light](https://archives.uslhs.org/places/lambert-point) (VA) | 36026.8 |
| [Colchester Reef Light](https://archives.uslhs.org/places/colchester-reef) (VT) | 96.1 |
| [Ediz Hook Light](https://archives.uslhs.org/places/ediz-hook) (WA) | 3.6 |
| [Skunk Bay Lighthouse](https://archives.uslhs.org/places/skunk-bay) (WA) | 2.0 |
| [Slip Point Light](https://archives.uslhs.org/places/slip-point) (WA) | 73.7 |

## Station established year differs (134)

Our `established` (Wikidata inception) against the catalogue's year established and tower years. Many differ by a year or two, or because one side counts the first tower and the other the current one.

| Lighthouse | Ours | USLHS established | USLHS tower |
|---|---|---|---|
| [Cape Sarichef Light](https://archives.uslhs.org/places/cape-sarichef) (AK) | 1979 | 1904 | 1950 |
| [Guard Island Light](https://archives.uslhs.org/places/guard-island) (AK) | 1904 | 1903 | 1924 |
| [Scotch Cap Light](https://archives.uslhs.org/places/scotch-cap) (AK) | 1940 | 1903 | 1950 |
| [Scotch Cap Light](https://archives.uslhs.org/places/scotch-cap) (AK) | 1971 | 1903 | 1950 |
| [Tree Point Light](https://archives.uslhs.org/places/tree-point) (AK) | 1905 | 1903 | 1935 |
| [Point Conception Light](https://archives.uslhs.org/places/point-conception) (CA) | 1856 | 1855 | 1882 |
| [St. George Reef Light](https://archives.uslhs.org/places/st-george-reef) (CA) | 1892 | 1891 | 1891 |
| [Trinidad Head Light](https://archives.uslhs.org/places/trinidad-head) (CA) | 1866 | 1871 | 1871 |
| [Black Rock Harbor Light](https://archives.uslhs.org/places/black-rock-harbor) (CT) | 1823 | 1809 | 1817 |
| [Bridgeport Harbor Light](https://archives.uslhs.org/places/bridgeport-harbor) (CT) | 1953 | 1851 | 1851 |
| [Five Mile Point Light](https://archives.uslhs.org/places/five-mile-point) (CT) | 1847 | 1805 | 1845 |
| [New London Harbor Light](https://archives.uslhs.org/places/new-london-harbor) (CT) | 1760 | 1789 | 1801 |
| [Cape Henlopen Light](https://archives.uslhs.org/places/cape-henlopen) (DE) | 1767 | 1764 | 1764 |
| [Fourteen Foot Bank Light](https://archives.uslhs.org/places/fourteen-foot-bank) (DE) | 1886 | 1887 | 1887 |
| [Harbor of Refuge Light](https://archives.uslhs.org/places/harbor-refuge-south-breakwater) (DE) | 1908 | 1901 | 1901 |
| [Mahon River Light](https://archives.uslhs.org/places/mahon-river) (DE) | 1903 | 1831 | 1875 |
| [Marcus Hook Range Rear Light](https://archives.uslhs.org/places/marcus-hook-range-rear) (DE) | 1915 | 1920 | 1920 |
| [Amelia Island Light](https://archives.uslhs.org/places/amelia-island) (FL) | 1838 | 1839 | 1839 |
| [Amelia Island North Range Light](https://archives.uslhs.org/places/amelia-island-north-range-rear) (FL) | 1858 | 1872 | 1872 |
| [Cape Canaveral Light](https://archives.uslhs.org/places/cape-canaveral) (FL) | 1859 | 1848 | 1868 |
| [Cape San Blas Light](https://archives.uslhs.org/places/cape-san-blas) (FL) | 1848 | 1849 | 1885 |
| [Pensacola Light](https://archives.uslhs.org/places/pensacola) (FL) | 1858 | 1825 | 1859 |
| [Cockspur Island Light](https://archives.uslhs.org/places/cockspur-island) (GA) | 1837 | 1849 | 1857 |
| [St. Simons Island Light](https://archives.uslhs.org/places/st-simons-island-range-rear) (GA) | 1810 | 1811 | 1872 |
| [Diamond Head Light](https://archives.uslhs.org/places/diamond-head) (HI) | 1898 | 1899 | 1918 |
| [Waukegan Harbor Light](https://archives.uslhs.org/places/waukegan-harbor-pierhead) (IL) | 1889 | 1899 | 1899 |
| [New Canal Light](https://archives.uslhs.org/places/new-canal) (LA) | 1838 | 1839 | 1839 |
| [Pass Manchac Light](https://archives.uslhs.org/places/pass-manchac) (LA) | 1837 | 1839 | 1839 |
| [South Pass Range Lights](https://archives.uslhs.org/places/south-pass-range-rear) (LA) | 1832 | 1831 | 1881 |
| [Southwest Reef Light](https://archives.uslhs.org/places/southwest-reef) (LA) | 1848 | 1859 | 1858 |
| [West Rigolets Light](https://archives.uslhs.org/places/west-rigolets) (LA) | 1854 | 1855 | 1855 |
| [Bakers Island Light](https://archives.uslhs.org/places/bakers-island) (MA) | 1791 | 1798 | 1821 |
| [Borden Flats Light](https://archives.uslhs.org/places/borden-flats) (MA) | 1875 | 1881 | 1881 |
| [Eastern Point Light](https://archives.uslhs.org/places/eastern-point) (MA) | 1833 | 1832 | 1890 |
| [Great Point Light](https://archives.uslhs.org/places/great-point) (MA) | 1769 | 1784 | 1784 |
| [Mayo Beach Light](https://archives.uslhs.org/places/mayo-beach) (MA) | 1837 | 1839 | 1880 |
| [Nobska Light](https://archives.uslhs.org/places/nobska-point) (MA) | 1828 | 1829 | 1876 |
| [Tarpaulin Cove Light](https://archives.uslhs.org/places/tarpaulin-cove) (MA) | 1818 | 1759 | 1891 |
| [The Graves Light](https://archives.uslhs.org/places/graves) (MA) | 1903 | 1905 | 1905 |
| [Clay Island Light](https://archives.uslhs.org/places/clay-island) (MD) | 1892 | 1832 | 1832 |
| [Fort Washington Light](https://archives.uslhs.org/places/fort-washington) (MD) | 1882 | 1857 | 1857 |
| [Hooper Island Light](https://archives.uslhs.org/places/hooper-island) (MD) | 1901 | 1902 | 1902 |
| [Fort Point Light](https://archives.uslhs.org/places/fort-point-me) (ME) | 1836 | 1837 | 1857 |
| [Little River Light](https://archives.uslhs.org/places/little-river) (ME) | 1846 | 1847 | 1876 |
| [Rockland Harbor Breakwater Light](https://archives.uslhs.org/places/rockland-breakwater) (ME) | 1888 | 1827 | 1902 |
| [Whitehead Light](https://archives.uslhs.org/places/whitehead-island) (ME) | 1804 | 1807 | 1852 |
| [Whitlocks Mill Light](https://archives.uslhs.org/places/whitlocks-mill) (ME) | 1892 | 1909 | 1909 |
| [Alpena Light](https://archives.uslhs.org/places/alpena) (MI) | 1875 | 1877 | 1914 |
| [Copper Harbor Light](https://archives.uslhs.org/places/copper-harbor) (MI) | 1848 | 1849 | 1866 |
| [Forty Mile Point Light](https://archives.uslhs.org/places/forty-mile-point) (MI) | 1896 | 1897 | 1897 |
| [Fourteen Foot Shoal Light](https://archives.uslhs.org/places/fourteen-foot-shoal) (MI) | 1929 | 1930 | 1930 |
| [Granite Island Lighthouse](https://archives.uslhs.org/places/granite-island) (MI) | 1868 | 1869 | 1869 |
| [Holland Harbor Light](https://archives.uslhs.org/places/holland-harbor-south-pierhead) (MI) | 1872 | 1873 | 1936 |
| [Keweenaw Waterway Lower Entrance Light](https://archives.uslhs.org/places/keweenaw-waterway-portage-river-lower-entrance) (MI) | 1919 | 1868 | 1920 |
| [Lake St. Clair light](https://archives.uslhs.org/places/lake-saint-clair) (MI) | 1938 | 1941 | – |
| [Ludington Light](https://archives.uslhs.org/places/ludington-north-breakwater) (MI) | 1871 | 1870 | 1924 |
| [Marquette Harbor Light](https://archives.uslhs.org/places/marquette-harbor) (MI) | 1852 | 1853 | 1866 |
| [Mendota Light](https://archives.uslhs.org/places/mendota-bete-grise) (MI) | 1869 | 1870 | 1895 |
| [Minneapolis Shoal Light Station](https://archives.uslhs.org/places/minneapolis-shoal) (MI) | 1934 | 1935 | 1935 |
| [Muskegon South Pierhead Light](https://archives.uslhs.org/places/muskegon-south-pierhead) (MI) | 1851 | 1903 | 1903 |
| [Ontonagon Light](https://archives.uslhs.org/places/ontonagon) (MI) | 1853 | 1852 | 1866 |
| [Point Iroquois Light](https://archives.uslhs.org/places/point-iroquois) (MI) | 1856 | 1855 | 1871 |
| [Pointe aux Barques Light](https://archives.uslhs.org/places/pointe-aux-barques) (MI) | 1848 | 1847 | 1857 |
| [Poverty Island Light Station](https://archives.uslhs.org/places/poverty-island) (MI) | 1875 | 1874 | 1874 |
| [Round Island Light](https://archives.uslhs.org/places/round-island) (MI) | 1895 | 1896 | 1896 |
| [Round Island Passage Light](https://archives.uslhs.org/places/round-island-passage) (MI) | 1947 | 1948 | 1948 |
| [Saginaw River Rear Range Light](https://archives.uslhs.org/places/saginaw-river-range-rear) (MI) | 1839 | 1841 | 1876 |
| [Stannard Rock Light](https://archives.uslhs.org/places/stannard-rock) (MI) | 1883 | 1882 | 1882 |
| [Sturgeon Point Light](https://archives.uslhs.org/places/sturgeon-point) (MI) | 1869 | 1870 | 1870 |
| [Thunder Bay Island Light](https://archives.uslhs.org/places/thunder-bay-island) (MI) | 1831 | 1832 | 1832 |
| [Waugoshance Light](https://archives.uslhs.org/places/waugoshance) (MI) | 1850 | 1851 | 1851 |
| [Grand Marais Light](https://archives.uslhs.org/places/grand-marais-mn) (MN) | 1886 | 1885 | 1885 |
| [Merrill Shell Bank Light](https://archives.uslhs.org/places/merrill-shell-bank) (MS) | 1860 | 1847 | 1847 (lightship) 1883 |
| [Cape Hatteras Light](https://archives.uslhs.org/places/cape-hatteras) (NC) | 1802 | 1798 | 1870 |
| [Oak Island Light](https://archives.uslhs.org/places/oak-island-new) (NC) | 1957 | 1958 | 1958 |
| [Ocracoke Light](https://archives.uslhs.org/places/ocracoke-island) (NC) | 1798 | 1828 | 1828 |
| [Isles of Shoals Light](https://archives.uslhs.org/places/isles-shoals) (NH) | 1790 | 1821 | 1859 |
| [Absecon Light](https://archives.uslhs.org/places/absecon) (NJ) | 1856 | 1857 | 1857 |
| [Romer Shoal Light](https://archives.uslhs.org/places/romer-shoal) (NJ) | 1838 | 1886 | 1898 |
| [Blackwell Island Light](https://archives.uslhs.org/places/blackwell-island) (NY) | 1872 | 1904 | 1904 |
| [Dunkirk Light](https://archives.uslhs.org/places/dunkirk-point-gratiot) (NY) | 1826 | 1827 | 1876 |
| [Eatons Neck Light](https://archives.uslhs.org/places/eatons-neck) (NY) | 1798 | 1799 | 1799 |
| [Execution Rocks Light](https://archives.uslhs.org/places/execution-rocks) (NY) | 1849 | 1850 | 1850 |
| [Fire Island Light](https://archives.uslhs.org/places/fire-island) (NY) | 1826 | 1827 | 1858 |
| [Jeffrey's Hook Light](https://archives.uslhs.org/places/jeffreys-hook) (NY) | 1921 | 1889 | 1918 |
| [Latimer Reef Light](https://archives.uslhs.org/places/latimer-reef) (NY) | 1804 | 1884 | 1884 |
| [Old Field Point Light](https://archives.uslhs.org/places/old-field-point) (NY) | 1823 | 1824 | 1869 |
| [Oswego Harbor West Pierhead Light](https://archives.uslhs.org/places/oswego-harbor-west-pierhead) (NY) | 1880 | 1934 | 1934 |
| [Princes Bay Light](https://archives.uslhs.org/places/princes-bay) (NY) | 1864 | 1828 | 1828 |
| [Sands Point Light](https://archives.uslhs.org/places/sands-point) (NY) | 1806 | 1809 | 1868 |
| [Sodus Point Light](https://archives.uslhs.org/places/sodus-point-old) (NY) | 1825 | 1837 | 1871 |
| [Split Rock Point Light](https://archives.uslhs.org/places/split-rock-point) (NY) | 1835 | 1838 | 1867 |
| [Sunken Rock Light](https://archives.uslhs.org/places/sunken-rock) (NY) | 1847 | 1848 | 1848 |
| [Cedar Point Light](https://archives.uslhs.org/places/cedar-point-range-rear) (OH) | 1862 | 1839 | 1839 |
| [Cleveland West Pierhead Light](https://archives.uslhs.org/places/cleveland-harbor-main-entrance) (OH) | 1884 | 1911 | 1911 |
| [Conneaut Harbor Light](https://archives.uslhs.org/places/conneaut-harbor-west-breakwater) (OH) | 1905 | 1906 | 1906 / 1920 / 1936 |
| [Huron Harbor Light](https://archives.uslhs.org/places/huron-harbor-oh) (OH) | 1939 | 1835 | 1936 |
| [Lorain West Breakwater Light](https://archives.uslhs.org/places/lorain-west-breakwater) (OH) | 1917 | 1919 | 1919 |
| [Marblehead Light](https://archives.uslhs.org/places/marblehead-sandusky-bay-oh) (OH) | 1822 | 1821 | 1821 |
| [South Bass Island Light](https://archives.uslhs.org/places/south-bass-island) (OH) | 1895 | 1897 | 1897 |
| [Toledo Harbor Light](https://archives.uslhs.org/places/toledo-harbor) (OH) | 1901 | 1904 | 1904 |
| [Coquille River Light](https://archives.uslhs.org/places/coquille-river-bandon) (OR) | 1895 | 1896 | 1896 |
| [Desdemona Sands Light](https://archives.uslhs.org/places/desdemona-sands-light) (OR) | 1901 | 1902 | 1902 |
| [Warrior Rock Light](https://archives.uslhs.org/places/warrior-rock) (OR) | 1877 | 1888 | 1931 |
| [Presque Isle Light](https://archives.uslhs.org/places/presque-isle-pa) (PA) | 1872 | 1873 | 1873 |
| [Hog Island Shoal Light](https://archives.uslhs.org/places/hog-island-shoal) (RI) | 1886 | 1901 | 1901 |
| [Poplar Point Light](https://archives.uslhs.org/places/poplar-point) (RI) | 1765 | 1831 | 1831 |
| [Watch Hill Light](https://archives.uslhs.org/places/watch-hill) (RI) | 1808 | 1807 | 1857 |
| [Cape Romain Lighthouse](https://archives.uslhs.org/places/cape-romain) (SC) | 1857 | 1827 | 1827 & 1858 |
| [Hilton Head Range Rear Light](https://archives.uslhs.org/places/hilton-head-range-rear-leamington) (SC) | 1879 | 1877 | 1880 |
| [Morris Island Light](https://archives.uslhs.org/places/morris-island-old-charleston) (SC) | 1767 | 1768 | 1876 |
| [Fort Point Light](https://archives.uslhs.org/places/fort-point-tx) (TX) | 1881 | 1882 | 1882 |
| [Point Isabel Lighthouse](https://archives.uslhs.org/places/port-isabel) (TX) | 1852 | 1853 | 1853 |
| [Sabine Bank Light](https://archives.uslhs.org/places/sabine-bank) (TX) | 1904 | 1906 | 1906 |
| [Cape Charles Light](https://archives.uslhs.org/places/cape-charles) (VA) | 1828 | 1827 | 1895 |
| [Old Plantation Flats Light](https://archives.uslhs.org/places/old-plantation-flats-light) (VA) | 1962 | 1886 | 1886 |
| [Old Point Comfort Light](https://archives.uslhs.org/places/old-point-comfort) (VA) | 1803 | 1802 | 1802 |
| [Point of Shoals Light](https://archives.uslhs.org/places/point-shoals) (VA) | 1855 | 1854 | 1854 |
| [Smith Point Light](https://archives.uslhs.org/places/smith-point) (VA) | 1897 | 1898 | 1898 |
| [Buck Island Lighthouse](https://archives.uslhs.org/places/buck-island) (VI) | 1990 | 1913 | 1913 |
| [Isle La Motte Light](https://archives.uslhs.org/places/isle-la-motte) (VT) | 1856 | 1829 | 1881 |
| [Cape Flattery Light](https://archives.uslhs.org/places/cape-flattery) (WA) | 1854 | 1857 | 1857 |
| [Mukilteo Light](https://archives.uslhs.org/places/mukilteo) (WA) | 1905 | 1906 | 1906 |
| [North Head Light](https://archives.uslhs.org/places/north-head) (WA) | 1897 | 1898 | 1898 |
| [Point Robinson Light](https://archives.uslhs.org/places/point-robinson) (WA) | 1887 | 1885 | 1915 |
| [Algoma Pierhead Light](https://archives.uslhs.org/places/algoma-pierhead) (WI) | 1908 | 1893 | 1932 |
| [Baileys Harbor Light](https://archives.uslhs.org/places/baileys-harbor) (WI) | 1852 | 1853 | 1853 |
| [Baileys Harbor Range Front Light](https://archives.uslhs.org/places/baileys-harbor-range-front) (WI) | 1869 | 1870 | – |
| [Baileys Harbor Range Rear Light](https://archives.uslhs.org/places/baileys-harbor-range-rear) (WI) | 1870 | 1853 | 1869 |
| [La Pointe Light](https://archives.uslhs.org/places/la-pointe-long-island) (WI) | 1896 | 1858 | 1897 |
| [Plum Island Range rear light](https://archives.uslhs.org/places/plum-island-range-rear) (WI) | 1896 | 1897 | 1897 |
| [Port Washington Breakwater Light](https://archives.uslhs.org/places/port-washington-breakwater) (WI) | 1889 | 1935 | – |
| [Port Washington Light](https://archives.uslhs.org/places/port-washington-old) (WI) | 1849 | 1850 | 1860 |
| [Pottawatomie Light](https://archives.uslhs.org/places/pottawatomie-rock-island) (WI) | 1836 | 1837 | 1858 |

## First-lit year not among the catalogue's years (157)

Our `firstLit` (Wikidata service entry) does not match the catalogue's year established or any tower year.

| Lighthouse | Ours | USLHS established | USLHS tower |
|---|---|---|---|
| [Lincoln Rock Light](https://archives.uslhs.org/places/lincoln-rock) (AK) | 1968 | 1903 | 1903 |
| [Point Retreat Light](https://archives.uslhs.org/places/point-retreat) (AK) | 1923 | 1904 | 1924 |
| [Point Sherman Light](https://archives.uslhs.org/places/point-sherman) (AK) | 1981 | 1904 | 1904 |
| [Ano Nuevo light station](https://archives.uslhs.org/places/ano-nuevo-island) (CA) | 1914 | 1872 | 1890 |
| [Ballast Point Light](https://archives.uslhs.org/places/ballast-point) (CA) | 1891 | 1890 | 1890 |
| [Carquinez Strait Light](https://archives.uslhs.org/places/carquinez-strait) (CA) | 1963 | 1908 | 1910 |
| [Lime Point Light](https://archives.uslhs.org/places/lime-point-fog-signal) (CA) | 1961 | 1883 | 1900 |
| [Mile Rocks Light](https://archives.uslhs.org/places/mile-rocks) (CA) | 1966 | 1906 | 1906 |
| [Point Arguello Light](https://archives.uslhs.org/places/point-arguello) (CA) | 1967 | 1901 | 1901 |
| [Point San Luis Light](https://archives.uslhs.org/places/san-luis-obispo) (CA) | 1974 | 1890 | 1890 |
| [Santa Barbara Light](https://archives.uslhs.org/places/santa-barbara) (CA) | 1935 | 1856 | 1856 |
| [Southampton Shoal Light](https://archives.uslhs.org/places/southampton-shoal) (CA) | 1960 | 1905 | 1905 |
| [St. George Reef Light](https://archives.uslhs.org/places/st-george-reef) (CA) | 2012 | 1891 | 1891 |
| [Five Mile Point Light](https://archives.uslhs.org/places/five-mile-point) (CT) | 1847 | 1805 | 1845 |
| [Bellevue Range Rear Light](https://archives.uslhs.org/places/bellevue-range-rear) (DE) | 2000 | 1909 | 1909 |
| [Cape Henlopen Light](https://archives.uslhs.org/places/cape-henlopen) (DE) | 1769 | 1764 | 1764 |
| [Cherry Island Range Rear Light](https://archives.uslhs.org/places/cherry-island-range-rear) (DE) | 1970 | 1880 | 1880 |
| [Fourteen Foot Bank Light](https://archives.uslhs.org/places/fourteen-foot-bank) (DE) | 1888 | 1887 | 1887 |
| [Harbor of Refuge Light](https://archives.uslhs.org/places/harbor-refuge-south-breakwater) (DE) | 1926 | 1901 | 1901 |
| [Liston Range Front Light](https://archives.uslhs.org/places/liston-range-front) (DE) | 1953 | 1906 | 1877 |
| [Liston Range Rear Light](https://archives.uslhs.org/places/liston-range-rear) (DE) | 1906 | – | 1904 |
| [Mahon River Light](https://archives.uslhs.org/places/mahon-river) (DE) | 1955 | 1831 | 1875 |
| [Reedy Island Range Rear Light](https://archives.uslhs.org/places/reedy-island-range-rear) (DE) | 1910 | 1904 | 1904 |
| [Cape Florida Light](https://archives.uslhs.org/places/cape-florida) (FL) | 1847 | 1825 | 1846 |
| [Dames Point Light](https://archives.uslhs.org/places/dames-point) (FL) | 1857 | 1872 | 1872 lighthouse |
| [Dog Island Light](https://archives.uslhs.org/places/dog-island) (FL) | 1839 | 1838 | 1852 |
| [Dog Island Light](https://archives.uslhs.org/places/dog-island) (FL) | 1843 | 1838 | 1852 |
| [Dog Island Light](https://archives.uslhs.org/places/dog-island) (FL) | 1851 | 1838 | 1852 |
| [Key West lighthouse](https://archives.uslhs.org/places/key-west) (FL) | 1849 | 1825 | 1847 |
| [Northwest Passage Light](https://archives.uslhs.org/places/northwest-passage) (FL) | 1855 | 1838 | 1838 (light vessel), 1879 |
| [St. Johns River Light](https://archives.uslhs.org/places/st-johns-river) (FL) | 1858 | 1830 | 1859 |
| [Tybee Island Range Front Light](https://archives.uslhs.org/places/tybee-island-range-front) (GA) | 1878 | 1822 | 1822 |
| [Diamond Head Light](https://archives.uslhs.org/places/diamond-head) (HI) | 1917 | 1899 | 1918 |
| [Waukegan Harbor Light](https://archives.uslhs.org/places/waukegan-harbor-pierhead) (IL) | 1905 | 1899 | 1899 |
| [Pass Manchac Light](https://archives.uslhs.org/places/pass-manchac) (LA) | 1857 | 1839 | 1839 |
| [Point Au Fer Reef Light](https://archives.uslhs.org/places/point-au-fer-reef) (LA) | 1975 | 1916 | 1916 |
| [Annisquam Harbor Light](https://archives.uslhs.org/places/annisquam-harbor) (MA) | 1898 | 1801 | 1897 |
| [Bishop and Clerks Light](https://archives.uslhs.org/places/bishop-and-clerks) (MA) | 1998 | 1858 | – |
| [Cuttyhunk Light](https://archives.uslhs.org/places/cuttyhunk) (MA) | 1947 | 1823 | 1860 |
| [Deer Island Light](https://archives.uslhs.org/places/deer-island) (MA) | 2015 | 1890 | 1890 |
| [Derby Wharf Light](https://archives.uslhs.org/places/derby-wharf) (MA) | 1983 | 1871 | 1871 |
| [East Chop Light](https://archives.uslhs.org/places/east-chop) (MA) | 1878 | 1869 | 1877 |
| [Egg Rock Light](https://archives.uslhs.org/places/egg-rock-ma) (MA) | 1898 | 1856 | – |
| [Fort Pickering Light](https://archives.uslhs.org/places/fort-pickering) (MA) | 1983 | 1871 | 1871 |
| [Great Point Light](https://archives.uslhs.org/places/great-point) (MA) | 1986 | 1784 | 1784 |
| [Marblehead Light](https://archives.uslhs.org/places/marblehead-ma) (MA) | 1895 | 1835 | 1896 |
| [Palmer Island Light](https://archives.uslhs.org/places/palmer-island) (MA) | 1999 | 1849 | 1849 |
| [Choptank River Light](https://archives.uslhs.org/places/choptank-river) (MD) | 1864 | 1870 | 1870 (lightship), 1871 |
| [Clay Island Light](https://archives.uslhs.org/places/clay-island) (MD) | 1892 | 1832 | 1832 |
| [Cobb Point Bar Light](https://archives.uslhs.org/places/cobb-point-bar) (MD) | 1940 | 1889 | 1889 |
| [Fort Washington Light](https://archives.uslhs.org/places/fort-washington) (MD) | 1901 | 1857 | 1857 |
| [Great Shoals Light](https://archives.uslhs.org/places/great-shoals) (MD) | 1966 | 1884 | 1884 |
| [Hawkins Point Light](https://archives.uslhs.org/places/hawkins-point-brewerton-channel) (MD) | 1964 | 1868 | 1868 |
| [Holland Island Bar Light](https://archives.uslhs.org/places/holland-island-bar) (MD) | 1960 | 1889 | 1889 |
| [Leading Point Light](https://archives.uslhs.org/places/leading-point) (MD) | 1924 | 1868 | 1868 |
| [Ragged Point Light](https://archives.uslhs.org/places/ragged-point) (MD) | 1962 | 1910 | 1910 |
| [Seven Foot Knoll Light](https://archives.uslhs.org/places/seven-foot-knoll) (MD) | 1987 | 1855 | 1855 |
| [Sharkfin Shoal Light](https://archives.uslhs.org/places/sharkfin-shoal) (MD) | 1964 | 1892 | 1892 |
| [Avery Rock Light](https://archives.uslhs.org/places/avery-rock) (ME) | 1947 | 1875 | 1875 |
| [Blue Hill Bay Light](https://archives.uslhs.org/places/blue-hill-bay) (ME) | 1935 | 1857 | 1857 |
| [Eagle Island Light](https://archives.uslhs.org/places/eagle-island) (ME) | 1858 | 1838 | 1838 |
| [Hendricks Head Light](https://archives.uslhs.org/places/hendricks-head) (ME) | 1975 | 1829 | 1875 |
| [Indian Island Light](https://archives.uslhs.org/places/indian-island) (ME) | 1875 | 1850 | 1874 |
| [Libby Island Light](https://archives.uslhs.org/places/libby-island) (ME) | 1848 | 1822 | 1822 |
| [Marshall Point Light](https://archives.uslhs.org/places/marshall-point) (ME) | 1858 | 1832 | 1857 |
| [Matinicus Rock Light](https://archives.uslhs.org/places/matinicus-rock-twin-towers) (ME) | 1846 | 1827 | 1857 |
| [Nash Island Light](https://archives.uslhs.org/places/nash-island) (ME) | 1873 | 1838 | 1874 |
| [Pemaquid Point Light](https://archives.uslhs.org/places/pemaquid-point) (ME) | 1857 | 1827 | 1835 |
| [Pumpkin Island Light](https://archives.uslhs.org/places/pumpkin-island) (ME) | 1855 | 1854 | 1854 |
| [Saint Croix River Light](https://archives.uslhs.org/places/st-croix-river) (ME) | 1976 | 1857 | 1901 |
| [Eagle River Light](https://archives.uslhs.org/places/eagle-river) (MI) | 1884 | 1858 | 1874 |
| [Fourteen Foot Shoal Light](https://archives.uslhs.org/places/fourteen-foot-shoal) (MI) | 1848 | 1930 | 1930 |
| [Grand Island East Channel Light](https://archives.uslhs.org/places/grand-island-east-channel) (MI) | 1868 | 1870 | 1870 |
| [Huron Island Light](https://archives.uslhs.org/places/huron-island) (MI) | 1877 | 1868 | 1868 |
| [Manitou Island Light Station](https://archives.uslhs.org/places/manitou-island) (MI) | 1862 | 1850 | 1861 |
| [North Manitou Island Light](https://archives.uslhs.org/places/north-manitou-island) (MI) | 1899 | 1896 fog signal 1898 tower | 1898 |
| [Ontonagon Light](https://archives.uslhs.org/places/ontonagon) (MI) | 1853 | 1852 | 1866 |
| [Point Betsie Light](https://archives.uslhs.org/places/point-betsie) (MI) | 1859 | 1858 | 1858 |
| [Point Iroquois Light](https://archives.uslhs.org/places/point-iroquois) (MI) | 1870 | 1855 | 1871 |
| [Poverty Island Light Station](https://archives.uslhs.org/places/poverty-island) (MI) | 1875 | 1874 | 1874 |
| [Rock Harbor Light](https://archives.uslhs.org/places/rock-harbor) (MI) | 1856 | 1855 | 1855 |
| [Rock of Ages Light](https://archives.uslhs.org/places/rock-ages) (MI) | 1910 | 1908 | 1908 |
| [Round Island Light](https://archives.uslhs.org/places/round-island) (MI) | 1895 | 1896 | 1896 |
| [Sand Point Light](https://archives.uslhs.org/places/sand-point-escanaba) (MI) | 1868 | 1867 | 1867 |
| [South Fox Island Light](https://archives.uslhs.org/places/south-fox-island-old) (MI) | 1934 | 1867 | 1867 |
| [Stannard Rock Light](https://archives.uslhs.org/places/stannard-rock) (MI) | 1883 | 1882 | 1882 |
| [Sturgeon Point Light](https://archives.uslhs.org/places/sturgeon-point) (MI) | 1869 | 1870 | 1870 |
| [Tawas Point Light](https://archives.uslhs.org/places/tawas-point-ottawa-point) (MI) | 1877 | 1853 | 1876 |
| [Thunder Bay Island Light](https://archives.uslhs.org/places/thunder-bay-island) (MI) | 1857 | 1832 | 1832 |
| [White River Light](https://archives.uslhs.org/places/white-river) (MI) | 1872 | 1875 | 1875 |
| [Grand Marais Light](https://archives.uslhs.org/places/grand-marais-mn) (MN) | 1922 | 1885 | 1885 |
| [Ship Island Light](https://archives.uslhs.org/places/ship-island) (MS) | 1971 | 1853 | 1853, 1886 |
| [Cape Hatteras Lighthouse](https://archives.uslhs.org/places/cape-hatteras) (NC) | 1871 | 1798 | 1870 |
| [Ocracoke Light](https://archives.uslhs.org/places/ocracoke-island) (NC) | 1823 | 1828 | 1828 |
| [Roanoke River Light](https://archives.uslhs.org/places/roanoke-river) (NC) | 1867 | 1887 | 1903 |
| [Isles of Shoals Light](https://archives.uslhs.org/places/isles-shoals) (NH) | 1865 | 1821 | 1859 |
| [Barnegat Lighthouse](https://archives.uslhs.org/places/barnegat) (NJ) | 1857 | 1835 | 1858 |
| [Elbow of Cross Ledge Light](https://archives.uslhs.org/places/elbow-cross-ledge) (NJ) | 1954 | 1910 | 1953 |
| [Tinicum Island Range Front Light](https://archives.uslhs.org/places/tinicum-island-range-front) (NJ) | 1980 | 1880 | 1880 |
| [Blackwell Island Light](https://archives.uslhs.org/places/blackwell-island) (NY) | 1872 | 1904 | 1904 |
| [Bluff Point Light](https://archives.uslhs.org/places/bluff-point) (NY) | 2002 | 1874 | 1874 |
| [Braddock Point Light](https://archives.uslhs.org/places/braddock-point) (NY) | 1996 | 1896 | 1896 |
| [Cape Vincent Light](https://archives.uslhs.org/places/cape-vincent) (NY) | 1912 | 1901 | 1901 |
| [Charlotte-Genesee Lighthouse](https://archives.uslhs.org/places/charlotte-genesee-port-genesee) (NY) | 2014 | 1822 | 1822 |
| [Crossover Island Light](https://archives.uslhs.org/places/crossover-island) (NY) | 1882 | 1848 | 1848 |
| [Dunkirk Light](https://archives.uslhs.org/places/dunkirk-point-gratiot) (NY) | 1875 | 1827 | 1876 |
| [Galloo Island Light](https://archives.uslhs.org/places/galloo-island) (NY) | 1867 | 1820 | 1820 |
| [Horse Island Light](https://archives.uslhs.org/places/sacketts-harbor) (NY) | 1870 | 1831 | 1831 |
| [Jeffrey's Hook Light](https://archives.uslhs.org/places/jeffreys-hook) (NY) | 1921 | 1889 | 1918 |
| [Oak Orchard Light](https://archives.uslhs.org/places/oak-orchard) (NY) | 2010 | 1871 | 1871 |
| [Plum Gut Lighthouse](https://archives.uslhs.org/places/plum-island-ny) (NY) | 1870 | 1827 | 1869 |
| [Princes Bay Light](https://archives.uslhs.org/places/princes-bay) (NY) | 2006 | 1828 | 1828 |
| [Race Rock Light](https://archives.uslhs.org/places/race-rock) (NY) | 1879 | 1878 | 1878 |
| [Sunken Rock Light](https://archives.uslhs.org/places/sunken-rock) (NY) | 1884 | 1848 | 1848 |
| [Thirty Mile Point Light](https://archives.uslhs.org/places/thirty-mile-point) (NY) | 1998 | 1876 | 1876 |
| [Throgs Neck Light](https://archives.uslhs.org/places/throgs-neck) (NY) | 1934 | 1827 | 1906 Skeleton Tower |
| [Ashtabula Harbor Light](https://archives.uslhs.org/places/ashtabula-harbor-west-breakwater) (OH) | 1905 | 1904 | 1916 |
| [Lorain West Breakwater Light](https://archives.uslhs.org/places/lorain-west-breakwater) (OH) | 2001 | 1919 | 1919 |
| [Marblehead Light](https://archives.uslhs.org/places/marblehead-sandusky-bay-oh) (OH) | 1822 | 1821 | 1821 |
| [Turtle Island Light](https://archives.uslhs.org/places/turtle-island-ruins) (OH) | 1866 | 1831 | 1831 |
| [Desdemona Sands Light](https://archives.uslhs.org/places/desdemona-sands-light) (OR) | 1965 | 1902 | 1902 |
| [Yaquina Bay Light](https://archives.uslhs.org/places/yaquina-bay) (OR) | 1996 | 1871 | 1871 |
| [Cape San Juan Light](https://archives.uslhs.org/places/cape-san-juan) (PR) | 1882 | 1885 | 1885 |
| [Mona Island Light](https://archives.uslhs.org/places/mona-island) (PR) | 1976 | 1900 | 1900 |
| [Puerto Ferro Light](https://archives.uslhs.org/places/puerto-ferro) (PR) | 1896 | 1899 | 1899 |
| [Block Island Southeast Light](https://archives.uslhs.org/places/block-island-southeast) (RI) | 1994 | 1875 | 1875 |
| [Fuller Rock Light](https://archives.uslhs.org/places/fuller-rock) (RI) | 1997 | 1872 | 1872 |
| [Ida Lewis Light](https://archives.uslhs.org/places/ida-lewis-rock-formerly-lime-rock) (RI) | 1927 | 1854 | 1854 |
| [Musselbed Shoals Light](https://archives.uslhs.org/places/mussel-bed-shoals) (RI) | 1939 | 1873 | 1873 |
| [Newport Harbor Light](https://archives.uslhs.org/places/newport-harbor-goat-island) (RI) | 1842 | 1823 | 1823 |
| [Plum Beach Light](https://archives.uslhs.org/places/plum-beach) (RI) | 2003 | 1897 | 1897 |
| [Pomham Rocks Light](https://archives.uslhs.org/places/pomham-rocks) (RI) | 2006 | 1871 | 1871 |
| [Prudence Island Light](https://archives.uslhs.org/places/prudence-island-sandy-point) (RI) | 1823 | 1852 | 1824 |
| [Sakonnet Light](https://archives.uslhs.org/places/sakonnet) (RI) | 1997 | 1884 | 1884 |
| [Wickford Harbor Light](https://archives.uslhs.org/places/wickford-harbor) (RI) | 1930 | 1882 | 1882 |
| [Bells Rock Light](https://archives.uslhs.org/places/bells-rock) (VA) | 1928 | 1881 | 1881 |
| [Bowlers Rock Light](https://archives.uslhs.org/places/bowlers-rock) (VA) | 1921 | 1868 | 1868 |
| [Hog Island Light](https://archives.uslhs.org/places/hog-island) (VA) | 1853 | 1852 | 1896 |
| [Jordan Point Light](https://archives.uslhs.org/places/jordan-point) (VA) | 1941 | 1855 | 1875 |
| [Old Point Comfort Light](https://archives.uslhs.org/places/old-point-comfort) (VA) | 1804 | 1802 | 1802 |
| [Point of Shoals Light](https://archives.uslhs.org/places/point-shoals) (VA) | 1871 | 1854 | 1854 |
| [Stingray Point Light](https://archives.uslhs.org/places/stingray-point) (VA) | 1965 | 1858 | 1858 |
| [Tue Marshes Light](https://archives.uslhs.org/places/tue-marshes) (VA) | 1960 | 1875 | 1875 |
| [Hams Bluff Light](https://archives.uslhs.org/places/hams-bluff) (VI) | 2010 | 1915 | 1915 |
| [Windmill Point Light](https://archives.uslhs.org/places/windmill-point-vt) (VT) | 2002 | 1830 | 1858 |
| [Marrowstone Point Light](https://archives.uslhs.org/places/marrowstone-point-indian-island) (WA) | 1912 | 1888 | 1914 |
| [Point No Point Light](https://archives.uslhs.org/places/point-no-point-wa) (WA) | 1880 | 1879 | 1879 |
| [Smith Island Light](https://archives.uslhs.org/places/smith-island-ruins) (WA) | 1957 | 1858 | 1858 |
| [Baileys Harbor Range Rear Light](https://archives.uslhs.org/places/baileys-harbor-range-rear) (WI) | 2015 | 1853 | 1869 |
| [Chambers Island Light](https://archives.uslhs.org/places/chambers-island) (WI) | 1961 | 1868 | 1868 |
| [Chequamegon Point Light](https://archives.uslhs.org/places/chequamegon-point) (WI) | 1987 | 1897 | 1896 |
| [Devils Island Light](https://archives.uslhs.org/places/devils-island) (WI) | 1901 | 1891 | 1898 |
| [La Pointe Light](https://archives.uslhs.org/places/la-pointe-long-island) (WI) | 1896 | 1858 | 1897 |
| [Michigan Island Light](https://archives.uslhs.org/places/michigan-island-old) (WI) | 1869 | 1857 | 1857 |
| [Port Washington Light](https://archives.uslhs.org/places/port-washington-old) (WI) | 1859 | 1850 | 1860 |
| [Racine North Breakwater Light](https://archives.uslhs.org/places/racine-north-breakwater) (WI) | 1831 | 1872 | 1872 |
| [Racine Reef Light](https://archives.uslhs.org/places/racine-reef) (WI) | 2008 | 1899 | 1906 |

## Height differs by more than 3 ft (178)

Our `heightFt` (structure height from Wikidata) against the catalogue's height to the lantern and focal height above water. These measure different things, so a difference is not necessarily an error.

| Lighthouse | Ours (ft) | USLHS base to lantern | USLHS focal height |
|---|---|---|---|
| [Anacapa Island Light](https://archives.uslhs.org/places/anacapa-island) (CA) | 46 | 40 | 277 |
| [Battery Point Light](https://archives.uslhs.org/places/battery-point-crescent-city) (CA) | 46 | 35 | 77 |
| [East Brother Island Light](https://archives.uslhs.org/places/east-brother-island) (CA) | 48 | 37.5 | 61 |
| [Farallon Island Light](https://archives.uslhs.org/places/farallon-island) (CA) | 39 | 29 | 358 |
| [Piedras Blancas Light Station](https://archives.uslhs.org/places/piedras-blancas) (CA) | 69 | 90 | 168 |
| [Pigeon Point Lighthouse](https://archives.uslhs.org/places/pigeon-point) (CA) | 115 | 100 | 148 |
| [Point Bonita Lighthouse](https://archives.uslhs.org/places/point-bonita) (CA) | 33 | 21 | 124 |
| [Point Conception Light](https://archives.uslhs.org/places/point-conception) (CA) | 52 | 39 | 133 |
| [Point Fermin Light](https://archives.uslhs.org/places/point-fermin) (CA) | 30 | 50 | 154 |
| [Point Pinos Lighthouse](https://archives.uslhs.org/places/point-pinos) (CA) | 43 | 35 | 89 |
| [Point Reyes Lighthouse](https://archives.uslhs.org/places/point-reyes) (CA) | 35 | 23 | 294 |
| [Point San Luis Light](https://archives.uslhs.org/places/san-luis-obispo) (CA) | 39 | 30 | 130 |
| [Point Sur Lighthouse](https://archives.uslhs.org/places/point-sur) (CA) | 49 | 38.5 | 270 |
| [Santa Barbara Light](https://archives.uslhs.org/places/santa-barbara) (CA) | 24 | 34 | 178 |
| [Santa Cruz Lighthouse](https://archives.uslhs.org/places/santa-cruz) (CA) | 39 | 35 | 67 |
| [Southampton Shoal Light](https://archives.uslhs.org/places/southampton-shoal) (CA) | 33 | – | 52.5 |
| [Table Bluff Light](https://archives.uslhs.org/places/table-bluff) (CA) | 36 | 30 | 176 |
| [Five Mile Point Light](https://archives.uslhs.org/places/five-mile-point) (CT) | 80 | 70 feet | 93 feet above water |
| [Great Captain Island Light](https://archives.uslhs.org/places/great-captain-island) (CT) | 51 | 46 feet | 73 feet above water |
| [Greens Ledge Light](https://archives.uslhs.org/places/greens-ledge) (CT) | 52 | 58 feet | 62 feet above water |
| [Morgan Point Light](https://archives.uslhs.org/places/morgan-point) (CT) | 52 | 44 feet | 60 feet above water |
| [Southwest Ledge Light](https://archives.uslhs.org/places/southwest-ledge) (CT) | 46 | 32 feet | 54 feet above water |
| [Stratford Shoal Light](https://archives.uslhs.org/places/stratford-shoal-middle-ground) (CT) | 36 | 40 feet | 60 feet above water |
| [Cape Henlopen Light](https://archives.uslhs.org/places/cape-henlopen) (DE) | 69 | 82 feet | 164 feet above water |
| [Cherry Island Range Rear Light](https://archives.uslhs.org/places/cherry-island-range-rear) (DE) | 36 | 40 feet | 120 feet above water |
| [Fourteen Foot Bank Light](https://archives.uslhs.org/places/fourteen-foot-bank) (DE) | 39 | 59 feet | 59 feet above water |
| [Harbor of Refuge Light](https://archives.uslhs.org/places/harbor-refuge-south-breakwater) (DE) | 75 | 57 feet | 61 feet from water |
| [Liston Range Rear Light](https://archives.uslhs.org/places/liston-range-rear) (DE) | 121 | 171 feet | 176 feet above water |
| [Mispillion Light](https://archives.uslhs.org/places/mispillion-new) (DE) | 65 | 45 feet | 48 feet from water |
| [Reedy Island Range Rear Light](https://archives.uslhs.org/places/reedy-island-range-rear) (DE) | 112 | 102 | 134 |
| [Amelia Island Light](https://archives.uslhs.org/places/amelia-island) (FL) | 64 | 58 | 107 |
| [Cape Canaveral Light](https://archives.uslhs.org/places/cape-canaveral) (FL) | 151 | 134 | 137 |
| [Crooked River Light](https://archives.uslhs.org/places/crooked-river-rear) (FL) | 100 | 96.5 | 115 |
| [Dog Island Light](https://archives.uslhs.org/places/dog-island) (FL) | 40 | 44 | 48 |
| [Dog Island Light](https://archives.uslhs.org/places/dog-island) (FL) | 40 | 44 | 48 |
| [Dry Tortugas Light](https://archives.uslhs.org/places/dry-tortugas-loggerhead-key) (FL) | 157 | 145.5 | 150.67 |
| [Garden Key Light](https://archives.uslhs.org/places/tortugas-harbor-fort-jefferson) (FL) | 82 | 25 | 67 |
| [Jupiter Inlet Light](https://archives.uslhs.org/places/jupiter-inlet) (FL) | 105 | 94 | 146 |
| [Ponce de Leon Inlet Light](https://archives.uslhs.org/places/ponce-de-leon-mosquito-inlet) (FL) | 175 | 152 | 159 |
| [St. Johns River Light](https://archives.uslhs.org/places/st-johns-river) (FL) | 82 | 74 | 77 |
| [Cockspur Island Light](https://archives.uslhs.org/places/cockspur-island) (GA) | 46 | 20 | 22 |
| [Sapelo Island Light](https://archives.uslhs.org/places/sapelo-island-range-rear) (GA) | 66 | 97 | 100 |
| [Barbers Point Light](https://archives.uslhs.org/places/barbers-point-hi) (HI) | 72 | 36 feet | 50 feet above water |
| [Kauhola Point Light](https://archives.uslhs.org/places/kauhola-point) (HI) | 86 | 34 | 65 |
| [Pass Manchac Light](https://archives.uslhs.org/places/pass-manchac) (LA) | 40 | 30 | 31 |
| [South Pass Range Lights](https://archives.uslhs.org/places/south-pass-range-rear) (LA) | 115 | 105 | 108 |
| [Bishop and Clerks Light](https://archives.uslhs.org/places/bishop-and-clerks) (MA) | 30 | 65 | – |
| [Derby Wharf Light](https://archives.uslhs.org/places/derby-wharf) (MA) | 13 | – | 25 |
| [East Chop Light](https://archives.uslhs.org/places/east-chop) (MA) | 46 | 40 | 79 |
| [Minot's Ledge Light](https://archives.uslhs.org/places/minots-ledge) (MA) | 89 | 85 | 114 |
| [Sandy Neck Light](https://archives.uslhs.org/places/sandy-neck) (MA) | 52 | 40 | 47 |
| [West Chop Light](https://archives.uslhs.org/places/west-chop) (MA) | 46 | 52 | 84 |
| [Cove Point Light](https://archives.uslhs.org/places/cove-point) (MD) | 52 | 39 | 46 |
| [Fort Washington Light](https://archives.uslhs.org/places/fort-washington) (MD) | 28 | 12 | 17 feet above sea |
| [Hooper Island Light](https://archives.uslhs.org/places/hooper-island) (MD) | 34 | 63 | 63 feet above water |
| [Lazaretto Point Light](https://archives.uslhs.org/places/lazaretto-point) (MD) | 31 | – | 35 feet from water |
| [Point No Point Light](https://archives.uslhs.org/places/point-no-point-md) (MD) | 39 | 52 | 52 feet above water |
| [Sandy Point Shoal Light](https://archives.uslhs.org/places/sandy-point-shoal) (MD) | 36 | 51 feet | 51 feet from water |
| [Seven Foot Knoll Light](https://archives.uslhs.org/places/seven-foot-knoll) (MD) | 52 | 43 | 43 feet from water |
| [Solomons Lump Light](https://archives.uslhs.org/places/solomons-lump) (MD) | 38 | 47 | 47 feet from water |
| [Turkey Point Light](https://archives.uslhs.org/places/turkey-point) (MD) | 38 | 30 | 65 feet above water |
| [Portland Breakwater Light](https://archives.uslhs.org/places/portland-breakwater) (ME) | 25 | 13 | 13 |
| [Pumpkin Island Light](https://archives.uslhs.org/places/pumpkin-island) (ME) | 22 | 28 | 43 |
| [Whaleback Light](https://archives.uslhs.org/places/whaleback) (ME) | 49 | 65 | 69 |
| [Alpena Light](https://archives.uslhs.org/places/alpena) (MI) | 33 | 44 | – |
| [Au Sable Light](https://archives.uslhs.org/places/au-sable-point) (MI) | 89 | 78 | 107 |
| [Big Sable Point Light](https://archives.uslhs.org/places/big-sable-point-grand-point-au-sable) (MI) | 112 | 100 FT | 106 FT above water |
| [Detroit River Light](https://archives.uslhs.org/places/detroit-river-bar-point-shoal) (MI) | 49 | 44 | 55 |
| [Eagle Harbor Light](https://archives.uslhs.org/places/eagle-harbor) (MI) | 44 | 38 | 58 |
| [Forty Mile Point Light](https://archives.uslhs.org/places/forty-mile-point) (MI) | 52 | 46 | 66 |
| [Gravelly Shoal Light](https://archives.uslhs.org/places/gravelly-shoal) (MI) | 66 | 72 | 75 |
| [Gull Rock Light Station](https://archives.uslhs.org/places/gull-rock) (MI) | 46 | 39 feet | 50 feet above water |
| [Holland Harbor Light](https://archives.uslhs.org/places/holland-harbor-south-pierhead) (MI) | 43 | 32 | 52 |
| [Huron Island Light](https://archives.uslhs.org/places/huron-island) (MI) | 39 | 34 FT | 197 FT above water |
| [Isle Royale Light](https://archives.uslhs.org/places/isle-royale) (MI) | 62 | 55 | 75 |
| [Keweenaw Waterway Lower Entrance Light](https://archives.uslhs.org/places/keweenaw-waterway-portage-river-lower-entrance) (MI) | 62 | 31 | 68 |
| [Lake St. Clair light](https://archives.uslhs.org/places/lake-saint-clair) (MI) | 39 | 48 | 52 |
| [Marquette Harbor Light](https://archives.uslhs.org/places/marquette-harbor) (MI) | 39 | 33 FT | 77 FT above water |
| [Muskegon South Pierhead Light](https://archives.uslhs.org/places/muskegon-south-pierhead) (MI) | 48 | 30 | 53 |
| [Ontonagon Light](https://archives.uslhs.org/places/ontonagon) (MI) | 33 | 39 | 47 |
| [Poe Reef Light](https://archives.uslhs.org/places/poe-reef) (MI) | 56 | 60 | 71 |
| [Point Iroquois Light](https://archives.uslhs.org/places/point-iroquois) (MI) | 66 | 55 | 72 |
| [Port Austin Light](https://archives.uslhs.org/places/port-austin-reef) (MI) | 59 | 53 | 75.5 |
| [Port Sanilac Light](https://archives.uslhs.org/places/port-sanilac) (MI) | 59 | 52 | 69 |
| [South Manitou Island Lighthouse](https://archives.uslhs.org/places/south-manitou-island) (MI) | 66 | 91 FT | 104 FT above water |
| [Spectacle Reef Light](https://archives.uslhs.org/places/spectacle-reef) (MI) | 79 | – | 86 |
| [Stannard Rock Light](https://archives.uslhs.org/places/stannard-rock) (MI) | 98 | – | 102 |
| [Tawas Point Light](https://archives.uslhs.org/places/tawas-point-ottawa-point) (MI) | 66 | 61.5 FT | 70.5 FT above water |
| [Thunder Bay Island Light](https://archives.uslhs.org/places/thunder-bay-island) (MI) | 62 | 50 | 56 |
| [Windmill Point Light](https://archives.uslhs.org/places/windmill-point-range-front-new-light) (MI) | 45 | 37 | – |
| [Grand Marais Light](https://archives.uslhs.org/places/grand-marais-mn) (MN) | 33 | 37.5 | 38 |
| [Two Harbors Lighthouse](https://archives.uslhs.org/places/two-harbors) (MN) | 49 | 43.5 FT | 78 FT ABOVE WATER |
| [Ship Island Light](https://archives.uslhs.org/places/ship-island) (MS) | 79 | 50 | 73 |
| [Cape Hatteras Lighthouse](https://archives.uslhs.org/places/cape-hatteras) (NC) | 210 | 189 | 191 |
| [Cape Lookout Lighthouse](https://archives.uslhs.org/places/cape-lookout) (NC) | 161 | 150 | 156 |
| [Roanoke River Light](https://archives.uslhs.org/places/roanoke-river) (NC) | 36 | 40 Feet | 40 Feet |
| [Absecon Light](https://archives.uslhs.org/places/absecon) (NJ) | 171 | 159 feet | 167 feet above water |
| [Barnegat Lighthouse](https://archives.uslhs.org/places/barnegat) (NJ) | 171 | 150 feet | 163feet above water |
| [Brandywine Shoal Light](https://archives.uslhs.org/places/brandywine-shoal) (NJ) | 46 | 65 feet | 65 feet above water |
| [Finns Point Range Light](https://archives.uslhs.org/places/finns-point-range-rear) (NJ) | 115 | 95 feet | 105 above water |
| [Miah Maull Shoal Light](https://archives.uslhs.org/places/miah-maull-shoal) (NJ) | 46 | 59 feet | 59 above water |
| [Sea Girt Light](https://archives.uslhs.org/places/sea-girt) (NJ) | 43 | 38 feet | 52 feet above water |
| [Blackwell Island Light](https://archives.uslhs.org/places/blackwell-island) (NY) | 49 | – | 44 feet above water |
| [Braddock Point Light](https://archives.uslhs.org/places/braddock-point) (NY) | 49 | 86 | 93 |
| [Charlotte-Genesee Lighthouse](https://archives.uslhs.org/places/charlotte-genesee-port-genesee) (NY) | 39 | 30 | 83 |
| [Dunkirk Light](https://archives.uslhs.org/places/dunkirk-point-gratiot) (NY) | 61 | 53.5 | 82 |
| [Eatons Neck Light](https://archives.uslhs.org/places/eatons-neck) (NY) | 72 | 63 feet | 144 feet above water |
| [Esopus Meadows Light](https://archives.uslhs.org/places/esopus-meadows) (NY) | 56 | 37 feet | 52 feet above water |
| [Execution Rocks Light](https://archives.uslhs.org/places/execution-rocks) (NY) | 59 | 47 feet | 55 feet above water |
| [Horse Island Light](https://archives.uslhs.org/places/sacketts-harbor) (NY) | 69 | 50 feet | 57 feet above water |
| [Horton Point Light](https://archives.uslhs.org/places/horton-point) (NY) | 59 | 35 | 103 |
| [Huntington Harbor Light](https://archives.uslhs.org/places/huntington-harbor) (NY) | 43 | 34 | 37 |
| [Latimer Reef Light](https://archives.uslhs.org/places/latimer-reef) (NY) | 49 | 44 | 55 |
| [Little Gull Island Light](https://archives.uslhs.org/places/little-gull-island) (NY) | 82 | 74 | 91 |
| [Montauk Point Light](https://archives.uslhs.org/places/montauk-point) (NY) | 112 | 97 | 168 |
| [New Dorp Light](https://archives.uslhs.org/places/new-dorp-range-rear) (NY) | 79 | 40 | 190 |
| [Oak Orchard Light](https://archives.uslhs.org/places/oak-orchard) (NY) | 34 | 27 | 29.75 |
| [Old Field Point Light](https://archives.uslhs.org/places/old-field-point) (NY) | 36 | 46 | 76 |
| [Orient Point Light](https://archives.uslhs.org/places/orient-point) (NY) | 52 | 45 | 64 |
| [Oswego Harbor West Pierhead Light](https://archives.uslhs.org/places/oswego-harbor-west-pierhead) (NY) | 39 | 57 | 57 |
| [Race Rock Light](https://archives.uslhs.org/places/race-rock) (NY) | 46 | 40 | 67 |
| [Rock Island Light](https://archives.uslhs.org/places/rock-island) (NY) | 30 | 45 | 50 |
| [Rondout Light](https://archives.uslhs.org/places/rondout-creek) (NY) | 49 | 32 | 40.5 |
| [Saugerties Lighthouse](https://archives.uslhs.org/places/saugerties) (NY) | 46 | 32 | 40.5 |
| [Sodus Point Light](https://archives.uslhs.org/places/sodus-point-old) (NY) | 46 | 70 | 70 |
| [Stony Point Light](https://archives.uslhs.org/places/stony-point-henderson) (NY) | 72 | 53.25 | 58 |
| [Stony Point Light](https://archives.uslhs.org/places/stony-point) (NY) | 30 | 24 | 178 |
| [Tarrytown Light](https://archives.uslhs.org/places/tarrytown) (NY) | 59 | 44 | 54.5 |
| [Throgs Neck Light](https://archives.uslhs.org/places/throgs-neck) (NY) | 56 | 35 | 69 |
| [Tibbetts Point Light](https://archives.uslhs.org/places/tibbetts-point) (NY) | 59 | 52.5 | 68.75 |
| [Conneaut Harbor Light](https://archives.uslhs.org/places/conneaut-harbor-west-breakwater) (OH) | 39 | 60 | 80 |
| [Huron Harbor Light](https://archives.uslhs.org/places/huron-harbor-oh) (OH) | 72 | 30.25 feet | 40.25 Ft Above Water |
| [South Bass Island Light](https://archives.uslhs.org/places/south-bass-island) (OH) | 69 | 40 | 60.5 |
| [Cape Blanco Light](https://archives.uslhs.org/places/cape-blanco) (OR) | 59 | 50 | 252 |
| [Cape Meares Lighthouse](https://archives.uslhs.org/places/cape-meares) (OR) | 38 | 23 | 220 |
| [Heceta Head Light](https://archives.uslhs.org/places/heceta-head) (OR) | 56 | 50 | 204 |
| [Tillamook Rock Light](https://archives.uslhs.org/places/tillamook-rock) (OR) | 62 | 48 | 132 |
| [Umpqua River Light](https://archives.uslhs.org/places/umpqua-river) (OR) | 66 | 50 | 164 |
| [Willamette River Light](https://archives.uslhs.org/places/willamette-river) (OR) | 23 | – | 31 |
| [Yaquina Head Light](https://archives.uslhs.org/places/yaquina-head) (OR) | 92 | 81 | 161 |
| [Presque Isle Light](https://archives.uslhs.org/places/presque-isle-pa) (PA) | 69 | 64.33 | 73.33 |
| [Arecibo Light](https://archives.uslhs.org/places/arecibo) (PR) | 46 | 40 | 120 |
| [Cape San Juan Light](https://archives.uslhs.org/places/cape-san-juan) (PR) | 46 | 39 | 260 |
| [Cardona Island Light](https://archives.uslhs.org/places/cardona-island) (PR) | 36 | 31 | 46 |
| [Mona Island Light](https://archives.uslhs.org/places/mona-island) (PR) | 39 | 52 | 231 |
| [Punta Borinquen Light](https://archives.uslhs.org/places/punta-borinquen) (PR) | 59 | 40 | 65 |
| [Block Island Southeast Light](https://archives.uslhs.org/places/block-island-southeast) (RI) | 52 | 48 Feet | 201 feet above water |
| [Dutch Island Light](https://archives.uslhs.org/places/dutch-island) (RI) | 43 | 35 feet | 54 feet above water |
| [Hog Island Shoal Light](https://archives.uslhs.org/places/hog-island-shoal) (RI) | 59 | 54 feet | 54 feet above water |
| [Newport Harbor Light](https://archives.uslhs.org/places/newport-harbor-goat-island) (RI) | 36 | 29 feet | 31 feet above water |
| [Point Judith Light](https://archives.uslhs.org/places/point-judith) (RI) | 52 | 46 feet | 65 feet above water |
| [Wickford Harbor Light](https://archives.uslhs.org/places/wickford-harbor) (RI) | 15 | 42 feet | 50 feet above water |
| [Georgetown Light](https://archives.uslhs.org/places/georgetown) (SC) | 89 | 82 Feet | 85 Feet |
| [Morris Island Light](https://archives.uslhs.org/places/morris-island-old-charleston) (SC) | 161 | 150 | 155 |
| [Matagorda Island Lighthouse](https://archives.uslhs.org/places/matagorda-island) (TX) | 79 | 84 feet | 85.25 |
| [Chesapeake Light](https://archives.uslhs.org/places/chesapeake) (VA) | 121 | 117 | 400 |
| [Jordan Point Light](https://archives.uslhs.org/places/jordan-point) (VA) | 59 | 33 Feet | 33 Feet |
| [Newport News Middle Ground Light](https://archives.uslhs.org/places/newport-news-middle-ground) (VA) | 69 | 52 | 52 |
| [Old Point Comfort Light](https://archives.uslhs.org/places/old-point-comfort) (VA) | 57 | 40 | 48 above water |
| [Buck Island Lighthouse](https://archives.uslhs.org/places/buck-island) (VI) | 39 | 25 | 138 |
| [Burrows Island Light](https://archives.uslhs.org/places/burrows-island) (WA) | 33 | 27 | 57 |
| [Cape Disappointment Light](https://archives.uslhs.org/places/cape-disappointment-cape-hancock) (WA) | 52 | 40 | 233 |
| [Destruction Island Light](https://archives.uslhs.org/places/destruction-island) (WA) | 95 | 80 | 147 |
| [Grays Harbor Light](https://archives.uslhs.org/places/grays-harbor) (WA) | 108 | 92.66 | 122 |
| [New Dungeness Light](https://archives.uslhs.org/places/new-dungeness) (WA) | 62 | 89 | 90.75 |
| [North Head Light](https://archives.uslhs.org/places/north-head) (WA) | 62 | 50 | 192.5 |
| [Patos Island Lighthouse](https://archives.uslhs.org/places/patos-island) (WA) | 26 | 35 | 52 |
| [Point No Point Light](https://archives.uslhs.org/places/point-no-point-wa) (WA) | 30 | 20 | 23 |
| [Point Robinson Light](https://archives.uslhs.org/places/point-robinson) (WA) | 36 | 40 | 40 |
| [Smith Island Light](https://archives.uslhs.org/places/smith-island-ruins) (WA) | 49 | 35 | 87 |
| [Baileys Harbor Range Rear Light](https://archives.uslhs.org/places/baileys-harbor-range-rear) (WI) | 30 | 21 | 22 |
| [Devils Island Light](https://archives.uslhs.org/places/devils-island) (WI) | 72 | 60 FT | 87 FT ABOVE WATER |
| [Kenosha Light](https://archives.uslhs.org/places/kenosha-southport) (WI) | 49 | 55 FT | 76 FT above water |
| [La Pointe Light](https://archives.uslhs.org/places/la-pointe-long-island) (WI) | 66 | 60.75 | 70 |
| [Michigan Island Light](https://archives.uslhs.org/places/michigan-island-old) (WI) | 118 | 64 FT | 129 FT above water |
| [Outer Island Light](https://archives.uslhs.org/places/outer-island) (WI) | 89 | 78 | 130 |
| [Port Washington Light](https://archives.uslhs.org/places/port-washington-old) (WI) | 36 | 40 FT | 113 FT above water |
| [Sand Island Light](https://archives.uslhs.org/places/sand-island-wi) (WI) | 43 | 37 FT | 56 FT ABOVE WATER |

## Deactivation year differs (59)

Our `deactivated` (Wikidata service retirement) against the catalogue's year discontinued.

| Lighthouse | Ours | USLHS discontinued |
|---|---|---|
| [Cape Sarichef Light](https://archives.uslhs.org/places/cape-sarichef) (AK) | 1950 | 1979 |
| [Fairway Island Light](https://archives.uslhs.org/places/fairway-island) (AK) | 1917 | 1911 |
| [Point Sherman Light](https://archives.uslhs.org/places/point-sherman) (AK) | 1917 | 1932 |
| [Choctaw Point Light](https://archives.uslhs.org/places/choctaw-point) (AL) | 1862 | 1860s |
| [Cape Mendocino Light](https://archives.uslhs.org/places/cape-mendocino) (CA) | 2013 | 1951 |
| [Santa Barbara Light](https://archives.uslhs.org/places/santa-barbara) (CA) | 1925 | 1926 |
| [Bellevue Range Rear Light](https://archives.uslhs.org/places/bellevue-range-rear) (DE) | 2000 | 2001 |
| [Cherry Island Range Rear Light](https://archives.uslhs.org/places/cherry-island-range-rear) (DE) | 1970 | 1971 |
| [Mahon River Light](https://archives.uslhs.org/places/mahon-river) (DE) | 1955 | 1949 |
| [Dog Island Light](https://archives.uslhs.org/places/dog-island) (FL) | 1843 | 1873 |
| [Dog Island Light](https://archives.uslhs.org/places/dog-island) (FL) | 1851 | 1873 |
| [Dog Island Light](https://archives.uslhs.org/places/dog-island) (FL) | 1872 | 1873 |
| [Garden Key Light](https://archives.uslhs.org/places/tortugas-harbor-fort-jefferson) (FL) | 1924 | 1921 |
| [Key West lighthouse](https://archives.uslhs.org/places/key-west) (FL) | 1969 | 1915 |
| [Northwest Passage Light](https://archives.uslhs.org/places/northwest-passage) (FL) | 1971 | 1921 |
| [Sand Key Light](https://archives.uslhs.org/places/sand-key) (FL) | 2015 | 1989-1998 |
| [Sapelo Island Light](https://archives.uslhs.org/places/sapelo-island-range-rear) (GA) | 1905 | 1899-1998 |
| [Sapelo Island Range Front Light](https://archives.uslhs.org/places/sapelo-island-range-front) (GA) | 1898 | 1899 |
| [Frank's Island Light](https://archives.uslhs.org/places/franks-island) (LA) | 1855 | 1856 |
| [Billingsgate Island Light](https://archives.uslhs.org/places/billingsgate-island) (MA) | 1915 | 1922 |
| [Point Gammon Light](https://archives.uslhs.org/places/point-gammon) (MA) | 1858 | 1855 |
| [Choptank River Light](https://archives.uslhs.org/places/choptank-river) (MD) | 1964 | 1918 |
| [Fishing Battery Light](https://archives.uslhs.org/places/fishing-battery-island) (MD) | 1925 | 1921 |
| [Fort Carroll Light](https://archives.uslhs.org/places/fort-carroll) (MD) | 1931 | 1950s |
| [Great Shoals Light](https://archives.uslhs.org/places/great-shoals) (MD) | 1966 | 1965 |
| [Mathias Point Light](https://archives.uslhs.org/places/mathias-point-shoal) (MD) | 1961 | 1963 |
| [North Point Range Lights](https://archives.uslhs.org/places/north-point-range) (MD) | 1873 | 1886 |
| [Somers Cove Light](https://archives.uslhs.org/places/somers-cove) (MD) | 1932 | 1930S |
| [Crisp Point Light](https://archives.uslhs.org/places/crisp-point) (MI) | 1992 | 1947 |
| [Eagle River Light](https://archives.uslhs.org/places/eagle-river) (MI) | 1908 | 1909 |
| [Grand Island East Channel Light](https://archives.uslhs.org/places/grand-island-east-channel) (MI) | 1908 | 1913 |
| [Poverty Island Light Station](https://archives.uslhs.org/places/poverty-island) (MI) | 1976 | C.1990 |
| [South Fox Island Light](https://archives.uslhs.org/places/south-fox-island-old) (MI) | 1959 | 1934 |
| [Minnesota Point Light](https://archives.uslhs.org/places/minnesota-point-ruins) (MN) | 1913 | 1878 |
| [Cat Island Light](https://archives.uslhs.org/places/cat-island-light) (MS) | 1937 | 1938 |
| [Merrill Shell Bank Light](https://archives.uslhs.org/places/merrill-shell-bank) (MS) | 1945 | 1944 |
| [Cross Ledge Light](https://archives.uslhs.org/places/cross-ledge) (NJ) | 1910 | 1907 |
| [Coxsackie Light](https://archives.uslhs.org/places/coxsackie) (NY) | 1940 | 1939 |
| [Rock Island Light](https://archives.uslhs.org/places/rock-island) (NY) | 1956 | 1930S |
| [Selkirk Light](https://archives.uslhs.org/places/selkirk) (NY) | 1858 | 1859 |
| [Lorain West Breakwater Light](https://archives.uslhs.org/places/lorain-west-breakwater) (OH) | 1965 | 1966 |
| [Port Clinton Light](https://archives.uslhs.org/places/port-clinton-old-oh) (OH) | 1952 | 1870 |
| [Desdemona Sands Light](https://archives.uslhs.org/places/desdemona-sands-light) (OR) | 1965 | 1964 |
| [Gull Rocks Light](https://archives.uslhs.org/places/gull-rocks) (RI) | 1969 | 1928 |
| [Musselbed Shoals Light](https://archives.uslhs.org/places/mussel-bed-shoals) (RI) | 1938 | 1939 |
| [Plum Beach Light](https://archives.uslhs.org/places/plum-beach) (RI) | 1999 | 1941 |
| [Sabin Point Light](https://archives.uslhs.org/places/sabin-point) (RI) | 1968 | 1969 |
| [Sabine Bank Light](https://archives.uslhs.org/places/sabine-bank) (TX) | 2001 | 2002 |
| [Back River Light](https://archives.uslhs.org/places/back-river) (VA) | 1956 | 1936 |
| [Cherrystone Bar Light](https://archives.uslhs.org/places/cherrystone-bar) (VA) | 1919 | 1964 |
| [Lambert Point Light](https://archives.uslhs.org/places/lambert-point) (VA) | 1911 | 1892 |
| [White Shoal Light](https://archives.uslhs.org/places/white-shoal-va) (VA) | 1935 | 1936 |
| [York Spit Light](https://archives.uslhs.org/places/york-spit) (VA) | 1960 | 1965 |
| [Slip Point Light](https://archives.uslhs.org/places/slip-point) (WA) | 1951 | 1950's |
| [Willapa Bay Light](https://archives.uslhs.org/places/willapa-bay) (WA) | 1938 | 1940 |
| [Baileys Harbor Light](https://archives.uslhs.org/places/baileys-harbor) (WI) | 1869 | 1870 |
| [Baileys Harbor Range Rear Light](https://archives.uslhs.org/places/baileys-harbor-range-rear) (WI) | 1969 | 1960S |
| [Long Tail Point Light](https://archives.uslhs.org/places/tail-point-light-ruins) (WI) | 1973 | 1859 |
| [Racine Harbor Lighthouse and Life Saving Station](https://archives.uslhs.org/places/racine-root-river) (WI) | 1903 | 1865 |

## Several of our entries match one USLHS record (4)

These may be duplicates in our catalogue (often one Wikidata item per tower), or USLHS may treat range lights or successive towers as one station.

- [buck-island](https://archives.uslhs.org/places/buck-island): Buck Island Lighthouse (`buck-island-lighthouse`), Buck Island Lighthouse (`buck-island-lighthouse-vi`)
- [cape-hatteras](https://archives.uslhs.org/places/cape-hatteras): Cape Hatteras Lighthouse (`cape-hatteras`), Cape Hatteras Light (`cape-hatteras-light`)
- [dog-island](https://archives.uslhs.org/places/dog-island): Dog Island Light (`dog-island-light`), Dog Island Light (`dog-island-light-fl`), Dog Island Light (`dog-island-light-q110227930`)
- [scotch-cap](https://archives.uslhs.org/places/scotch-cap): Scotch Cap Light (`scotch-cap-light`), Scotch Cap Light (`scotch-cap-light-ak`), Scotch Cap Light (`scotch-cap-light-q112136941`), Scotch Cap Light (`scotch-cap-light-q2590327`)

## Not matched to a USLHS record (234)

No catalogue record with the same name in the same state, or only a partial name match that was too uncertain to use. Many are private aids, replicas, crib lights or entries the catalogue files under another name.

Five Finger Islands Light (AK), Vanderbilt Reef Beacon (AK), Middle Bay Light (AL), Desert Lighthouse (CA), Fort Point Light, San Francisco (CA), Humboldt Harbor Light (CA), Lions Lighthouse (CA), Long Beach Light (CA), New Point Loma Lighthouse (CA), Oakland Harbor Light (CA), Old Point Loma lighthouse (CA), Point Diablo Light (CA), Point Stuart Light (CA), Rubicon Point Light (CA), Santa Cruz Breakwater Light (CA), Sugar Pine Point Light (CA), Avery Point Light (CT), Chester Rock Light (CT), Essex Reef Light (CT), Falkner Island Light (CT), Mystic Seaport Light (CT), Noank Light 5 (CT), Baker Shoal Range Front Light (DE), Baker Shoal Range Rear Light (DE), Christiana North Jetty Light (DE), Deepwater Point Range Front Light (DE), Deepwater point Range Rear Light (DE), Delaware Breakwater Range Front Light (DE), New Castle Range Front Light (DE), New Castle Range Rear Light (DE), Anclote Keys Light (FL), Boca Chita Key Lighthouse (FL), Cedar Key Light (FL), Gasperilla Island Lighthouse (FL), Kissimmee Lighthouse (FL), Smih Shoal Light (FL), Tampa Bay Watch Light (FL), Unmanned reef lights of the Florida Keys (FL), Old Harbor Light (GA), Savannah Light (GA), Tybee Island Lighthouse and Museum (GA), Aloha Tower (HI), Daniel K. Inouye Kīlauea Point Lighthouse (HI), Lehua Rock Lighthouse (HI), Mahukona Lighthouse (HI), Mahukona Lighthouse (HI), Ninini Point Lighthouse (HI), 68th Street Crib Light (IL), Chicago Harbor Southeast Guidewall Light (IL), Four Mile Crib Light (IL), William E. Dever Crib Light (IL), Wilson Avenue Crib Light (IL), Michigan City Breakwater Light (IN), Old Michigan City Light (IN), Milneberg Lighthouse (LA), Pass A L'Outre Light (LA), Tchefuncte River Range Front Light (LA), Tchefuncte River Range Lights (LA), Tchefuncte River Range Rear Light (LA), Broad Sound Channel Inner Range Lights (MA), Dumpling Rocks Light (MA), Fairhaven Bridge Light (MA), Falmouth Inner Light (MA), Hyannis Rear Range Light (MA), Ipswich Range Front Light (MA), Ipswich Range Lights (MA), Nantucket Beacon (MA), Nantucket Cliff Front Range Light (MA), Nantucket Cliff Range Lights (MA), Nantucket Cliff Rear Range Light (MA), Nantucket Harbor Range Lights (MA), Nantucket Range Rear Light (MA), Nantucket Reef Range Front Light (MA), Ned Point Light (MA), Newburyport Harbor Front Range Light (MA), Newburyport Harbor Rear Range Light (MA), Old Scituate Light (MA), Thacher Island North Light (MA), Bodkin Island Light (MD), Cedar Point Light (MD), Craighill Channel Upper Range Front Light (MD), Craighill Channel Upper Range Rear Light (MD), Triton Light (MD), Doubling Point Front Range Light (ME), Doubling Point Rear Range Light (ME), Ladies Delight Light (ME), Little Mark Island Monument (ME), Beaver Island Head Light (MI), Caseville Harbor Light (MI), Charlevoix South Pier Light Station (MI), Copper Harbor Front Range Light (MI), Grand Haven North Pierhead Light (MI), Grand Haven South Pierhead Entrance Light (MI), Grand Haven South Pierhead Inner Light (MI), Grand Island Harbor Front Range Light (MI), Grand Island Harbor Rear Range Light (MI), Grand Marais Harbor of Refuge Inner and Outer Lights (MI), Grand Marais Harbor of Refuge Outer Light (MI), Ile Aux Galets (MI), Jacobsville Lighthouse (MI), Lansing Shoals Light Station (MI), Manistee Pierhead lights (MI), Manning Memorial Light (MI), Munising Front Range Light (MI), Munising Rear Range Light (MI), Muskegon Breakwater Light (MI), New Presque Isle Light (MI), Old Mackinac Point Light (MI), Old Presque Isle Light (MI), Peche Island Rear Range Light (MI), Peninsula Point Lighthouse (MI), Pentwater Light (MI), Pentwater North Pierhead Light (MI), Pentwater South Pierhead Light (MI), Presque Isle Harbor Breakwater Light (MI), Saugatuck Harbor Lights (MI), Saugatuck Harbour lighthouse (MI), St. Clair Flats Front and Rear Range Light (MI), St. Clair Flats Range Front Light (MI), St. Clair Flats Rear Range Light (MI), St. Joseph North Pier Inner Light (MI), St. Joseph North Pier Outer Light (MI), Wawatam Lighthouse (MI), William Livingstone Memorial Light (MI), Duluth Harbor North Pier Light (MN), Duluth South Breakwater Inner Light (MN), Duluth South Breakwater Outer Light (MN), Two Harbors Breakwater Light (MN), Japanese Lighthouse (MP), Gulfport Harbor Light (MS), Lake Borgne Light (MS), Q68907302 (MS), Round Island Light (MS), St. Joseph Island Light (MS), Bald Head Lighthouse (NC), Diamond Shoal Light (NC), Price Creek Light (NC), Lake Minatare Lighthouse (NE), Brigantine Lighthouse (NJ), Chapel Hill Rear Range Light (NJ), Finn's Point Rear Range Light (NJ), Ludlam's Beach Light (NJ), Navesink north lighthouse (NJ), Navesink south lighthouse (NJ), Q80114927 (NJ), Tinicum Island Rear Range Light (NJ), Waackaack Rear Range Light (NJ), Ambrose Light (NY), Barber's Point Light (NY), Buffalo Harbor North and South entrance Lights (NY), Buffalo Harbor South Entrance Light (NY), Buffalo Main Light (NY), Buffalo North Breakwater East End Light (NY), Buffalo North Breakwater South End Light (NY), East Charity Shoal Light (NY), Elm Tree Beacon Light (NY), Frenchman Island Lighthouse (NY), Gardiner Island Lighthouse (NY), Hudson–Athens lighthouse (NY), Kings Point Light (NY), Orient Long Beach Bar Light (NY), Plum Island Light (NY), Sodus Outer Light (NY), South Buffalo North Side Light (NY), Cleveland East Pierhead Light (OH), Grand Lake St. Marys Lighthouse (OH), Green Island Light (OH), Lorain East Breakwater Light (OH), Perry's Victory and International Peace Memorial (OH), Perry's memorial lighthouse (OH), Q81154951 (OH), Vermilion Light (OH), Cleft of the Rock Light (OR), Horn Island Light (OR), Pelican Bay Light (OR), Erie Harbor North Pier Light (PA), Erie Yacht Club Light (PA), Turtle Rock Light (PA), Caja de Muertos Light (PR), El Morro or Port San Juan Light (PR), Faro Los Morrillos de Cabo Rojo (PR), Guánica Light (PR), Isla Cabras Light (PR), Punta Higüero Light (PR), Punta Mulas Light (PR), Punta Tuna Light (PR), Punta de las Figuras Light (PR), Block Island North Light (RI), Bullock's Point Light (RI), Charleston Light (SC), Fort Sumter Range Lights (SC), Haig Point Range Lights (SC), Haig Point Range front light (SC), Haig Point Range rear light (SC), Harbour Town Lighthouse (SC), Old Cape Romain Lighthouse (SC), Point Bolivar Lighthouse (TX), Port Aransas Light Station (TX), Texas Maritime Museum Light (TX), Aeronautic Lighthouse (UM), Baker Island Day Beacon (UM), Jarvis Island Lighthouse (UM), Sand Island Light (UM), Dutch Gap Canal Lights (VA), Killock Shoal Light (VA), Old Cape Henry Lighthouse (VA), Savana Island Lighthouse (VI), Burlington Breakwater North Light (VT), Burlington Breakwater South Light (VT), Clover Island Light (WA), Ashland Harbor Breakwater Light (WI), Asylum Light (WI), Baileys Harbor Directional Light (WI), Calumet Light (WI), Fond du Lac Light (WI), Grassy Island Range Lights (WI), Green Island Light (WI), Gull Island Light (WI), Kenosha North Pier Light (WI), Kevich Light (WI), Kewaunee Pierhead Lighthouse (WI), Manitowoc Breakwater Light (WI), Milwaukee Breakwater Light (WI), Milwaukee Pierhead Light (WI), Neenah Light (WI), North Point Light (WI), Plum Island Range Lights (WI), Plum Island Range front light (WI), Rockwell Light (WI), Sheboygan Breakwater Light (WI), Sheboygan Lighthouse (WI), Sturgeon Bay Canal Light (WI), Sturgeon Bay Canal North Pierhead Light (WI), Wisconsin Point Light (WI)
