# pieter414.github.io

Personal site of Pieter Christy Yan Yudhistira, built on the [Academic Pages](https://academicpages.github.io/) Jekyll template.

## Updating

- Bio and interests: `_pages/about.md`
- News: add entries to `_data/news.yml`, newest first.
- Navigation: edit `_data/navigation.yml`. The Research link targets the Selected Research heading on the home page.
- Projects: add an entry to `_data/projects.yml`. Set `selected: true` to show it on the home page. An optional `credit` (role and venue) replaces the date in the project listing.
- CV: `_pages/cv.md`; the PDF download is the Google Drive link at the top
- Sidebar (bio line, links): `author:` in `_config.yml`

## Running locally

```bash
bundle config set --local path 'vendor/bundle'
bundle install
bundle exec jekyll serve -l -H localhost   # http://localhost:4000
```

Or `docker compose up`.
