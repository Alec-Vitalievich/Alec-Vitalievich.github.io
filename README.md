# Alec Vitalievich’s portfolio

GitHub Pages serves the Jekyll site in `docs/`. The homepage and Projects page use the same release catalog.

## Publishing software

Publish a stable GitHub Release in a public, active, non-fork repository owned by Alec-Vitalievich. [Refresh app portfolio](https://github.com/Alec-Vitalievich/Alec-Vitalievich.github.io/actions/workflows/catalog.yml) checks every 15 minutes and can also run manually. GitHub may delay scheduled runs. Drafts, prereleases and repositories without a stable release are excluded.

Each eligible repository gets one card with its latest release tag and date, repository description, platform inferred from downloadable assets and links to the source and current release. The workflow writes `docs/_data/releases.json` only when data changes and requests a Pages build. The last successful catalog remains available if GitHub is unreachable.

For custom artwork and copy, add an entry to `docs/_data/apps.yml` using the exact repository slug and put its icon at `docs/assets/SLUG.png`. The curated iOS apps link to their project sites and installation sections. Stilltime uses a dedicated preview and the stable release asset name `Stilltime-Mac.zip`. New repositories work without any manual styling.
