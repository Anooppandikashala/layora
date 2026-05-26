---
title = "Home"
layout = "layouts/base.html"
description = "Welcome to my Layora site"
---

<section class="hero">
<h1>Welcome to {{ site.site_name }}</h1>
<p>Build fast, beautiful static websites with <strong>Layora</strong> — the modern, HTML-first static site generator.</p>
</section>

## Latest Posts

{% for post in site.blog %}
<article class="card">
<h3><a href="{{ post.url }}">{{ post.title }}</a></h3>
{% if post.date %}<time>{{ post.date }}</time>{% endif %}
{% if post.description %}<p>{{ post.description }}</p>{% endif %}
</article>
{% endfor %}
{% if not site.blog %}
<p>No posts yet. Run <code>layora new post my-first-post</code> to create one.</p>
{% endif %}
