---
permalink: /
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

I study **multilingual NLP and multimodal AI**. One question drives my recent work: when a medical AI model answers a question about an X-ray correctly in English, does it still get it right in Indonesian?

I'm a final-year Computer Science student at [Brawijaya University](https://ub.ac.id) and lead coordinator of research assistants at the [Intelligent System Laboratory](https://labsc.ub.ac.id/). I also work on context-aware subtitle translation and instruction tuning for Indonesian language models.

Alongside my research, I work part-time as an AI engineer at RAINS, building tools to help teams organize and retrieve company records.

**I'm especially interested in research opportunities in multilingual NLP and multimodal AI.** I also welcome industry internships in machine learning and data science. [Email me](mailto:pieterchristyan7@gmail.com).

## Selected Research

{% assign selected = site.data.projects | where: "selected", true %}
{% include projects.html projects=selected %}

[All projects →](/projects/) · [Publications on Google Scholar →](https://scholar.google.com/citations?user=oSXyhJEAAAAJ)

## Recent News

{% assign news_limit = 10 %}
{% include news.html limit=news_limit %}

{% if site.data.news.size > news_limit %}
<details class="earlier-news">
  <summary>Show earlier news ({{ site.data.news.size | minus: news_limit }})</summary>
  {% include news.html offset=news_limit %}
</details>
{% endif %}
