# pieter414.github.io

Personal site of Pieter Christy Yan Yudhistira, built on the [Academic Pages](https://academicpages.github.io/) Jekyll template.

## Updating

- Bio and interests: `_pages/about.md`
- News: add entries to `_data/news.yml`, newest first.
- Navigation: edit `_data/navigation.yml`. Research opens `/research/`.
- Projects: add an entry to `_data/projects.yml`. Set `selected: true` to show it on the home page. An optional `credit` (role and venue) replaces the date in the project listing.
- Research portfolio: `_pages/research.html` lists projects with a `case_study` in data-file order. Keep the `id` stable for links from the home and projects pages. The `finding` appears in both summaries and case studies. Use the optional `publication` fields for papers and include a `paper` link.
- Selected research notes: add `portfolio: true` to a note with a `scope` describing its status.
- CV: `_pages/cv.md`; the PDF download is the Google Drive link at the top
- Sidebar (bio line, links): `author:` in `_config.yml`

## Running locally

```bash
bundle config set --local path 'vendor/bundle'
bundle install
bundle exec jekyll serve -l -H localhost   # http://localhost:4000
```

Or `docker compose up`.
