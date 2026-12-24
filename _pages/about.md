---
permalink: /
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

I study **multilingual NLP and multimodal AI**, especially for Indonesian and other underrepresented languages. One question drives my work: why would a model give different answers about the same X-ray in English and Indonesian?

I'm a final-year Computer Science student at [Brawijaya University](https://ub.ac.id) and lead coordinator of research assistants at the [Intelligent System Laboratory](https://labsc.ub.ac.id/). My first-author papers cover multilingual radiology questions and context-aware subtitle translation.

I want to use **mechanistic interpretability** to study which parts of a language model cause its answer to change when a question is translated.

[Research portfolio](/research/) ([PDF]({{ site.portfolio_pdf | relative_url }})) · [CV](/cv/) · [Google Scholar]({{ site.author.googlescholar }}) · [GitHub](https://github.com/{{ site.author.github }}) · [Email](mailto:{{ site.author.email }})

## Selected Research

{% assign selected = site.data.projects | where: "selected", true %}
{% include projects.html projects=selected %}

[All projects →](/projects/) · [Research notes →](/blog/)

I also work part-time as an AI engineer at RAINS, building tools to organize and retrieve company records. I welcome research opportunities in multilingual AI and industry internships in machine learning and data science. [Email me](mailto:{{ site.author.email }}).

## Recent News

{% assign news_limit = 4 %}
{% include news.html limit=news_limit %}

{% if site.data.news.size > news_limit %}
<details class="earlier-news">
  <summary>Show earlier news ({{ site.data.news.size | minus: news_limit }})</summary>
  {% include news.html offset=news_limit %}
</details>
{% endif %}
