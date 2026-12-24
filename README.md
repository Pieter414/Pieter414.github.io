# pieter414.github.io

Personal site of Pieter Christy Yan Yudhistira, built on the [Academic Pages](https://academicpages.github.io/) Jekyll template.

## Updating

- Bio and interests: `_pages/about.md`
- News: add entries to `_data/news.yml`, newest first.
- Navigation: edit `_data/navigation.yml`. Research opens `/research/`.
- Projects: add an entry to `_data/projects.yml`. Set `selected: true` to show it on the home page. An optional `credit` (role and venue) replaces the date in the project listing.
- Research portfolio: `_pages/research.html` lists projects with a `case_study` in data-file order. Keep the `id` stable for links from the home and projects pages. The `finding` appears in both summaries and case studies. For a citation, add `publication` directly to the project alongside `links`, with a `paper` link. `scores` and `pipelines` inside a case study supply both the tables and their bars.
- Selected research notes: add `portfolio: true` to a note with a `scope` describing its status.
- CV: `_pages/cv.md` links to the full CV, research PDF and earlier portfolio.
- Sidebar (bio line, links): `author:` in `_config.yml`

## Running locally

```bash
bundle config set --local path 'vendor/bundle'
bundle install
bundle exec jekyll serve -l -H localhost   # http://localhost:4000
```

Or `docker compose up`.

## Research portfolio PDF

On `/research/`, **Download PDF** serves the checked-in file. **Print / Save as PDF** prints the current page using `assets/css/portfolio-print.css`. Select A4 portrait, 100% scale, default margins and turn off browser headers and footers. Printed site links use `production_url` in `_config.yml`, even in Docker.

After changing the portfolio, start the local site and regenerate the download from the repository root:

```bash
uv run --with playwright==1.66.1 playwright install chromium
uv run _scripts/export_portfolio.py
```

Use `--port` for a different local port or `--chromium /path/to/chromium` to use an existing browser instead of installing one. The script checks page count, size, searchable sections and link destinations before writing the file named by `portfolio_pdf`. Review the three pages for wrapping and page breaks, then commit the PDF alongside the source changes. GitHub Pages serves this file as-is.
