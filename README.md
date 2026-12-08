# Lightkeeper

<!-- site-summary:start -->
<!-- This section is this project's card on https://patmendus.com and is copied there daily.
     Keep it true of what's on main: one plain-text summary line (max 160 characters), then 1-6 short bullets.
     See CLAUDE.md ("Site summary"). -->
A map and catalogue of more than 900 US lighthouses with sourced histories, keepers' records and places you can stay the night.

- Browse lighthouses on a map, or search the list by name, place or state.
- Filter to lighthouses you can stay the night at, from keeper's house rentals and B&Bs to volunteer keeper programs, with booking details.
- Each lighthouse has key facts, public links, scanned keeper logbooks where an archive holds them and, where a source has one, a short history.
- Every fact is cited to a numbered source, such as Wikidata, Wikipedia or the US Lighthouse Society, with the date it was read.
- Each lighthouse has its own shareable link.
- Works on phones, with the map, list and details on their own tabs.
<!-- site-summary:end -->

<!-- site-icon: public/favicon.svg -->
<!-- site-screenshot: docs/screenshot.jpg -->
![Screenshot of Lightkeeper](docs/screenshot.jpg)

A catalogue of US lighthouses: a map, a short sourced history of each one, where its keepers' logs and journals are held, links to public sites about it, and booking details for lighthouses and keeper's quarters that offer overnight stays.

**Live site:** https://patmendus.com/Lightkeeper/

## Data rules

- Every fact, history and booking link cites a source in `data/lighthouses.json`, with the date it was read.
- Nothing is written from memory. If a source doesn't say it, it isn't in the data.
- The bulk of the catalogue is imported from Wikidata: every item that is a lighthouse in the US and has coordinates. Its facts cite the Wikidata item. Its history is quoted, not paraphrased, from the opening of the English Wikipedia article and cites it; that text is CC BY-SA 4.0 and is marked as a quote in the app. Lighthouses without a Wikipedia article have facts only.
- Copyrighted sites (Lighthouse Digest, Lighthouse Friends and similar) are linked, not copied.
- Booking details change. Each stay carries a `checked` date so stale links can be found and rechecked.

To refresh the import, run `python3 scripts/fetch-wikidata.py WORKDIR` (downloads from Wikidata and Wikipedia, about an hour) and then `python3 scripts/import-wikidata.py WORKDIR` (needs `beautifulsoup4`). The import rebuilds the imported entries and leaves hand-checked ones alone. Booking details added to an imported entry are kept across re-imports. Then run `python3 scripts/apply-uslhs.py` to re-add the US Lighthouse Society catalogue links, citations and logbooks, which the import drops. The cross-check behind them is written up in [docs/uslhs-crosscheck.md](docs/uslhs-crosscheck.md).

`npm run validate` checks the data (coordinates, source ids, https links, dates) and runs before every build.

## Development

```sh
npm install
npm run dev      # local dev server
npm run build    # validate data, type-check, build to dist/
```

## Deployment

`.github/workflows/deploy.yml` builds every pull request and deploys `main` to GitHub Pages. In the repository settings, Pages must be set to deploy from **GitHub Actions**.

## Stack

Vite, React, TypeScript, Leaflet with OpenStreetMap tiles. Data lives as versioned JSON in `data/`.
