---
title = "Blog"
layout = "layouts/base.html"
description = "All blog posts"
---

# Blog

{% for post in site.blog %}
<article class="card">
<h3><a href="{{ post.url }}">{{ post.title }}</a></h3>
{% if post.date %}<time>{{ post.date }}</time>{% endif %}
{% if post.description %}<p>{{ post.description }}</p>{% endif %}
</article>
{% endfor %}
{% if not site.blog %}
<p>No posts yet.</p>
{% endif %}
