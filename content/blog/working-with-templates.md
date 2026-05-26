---
title = "Working with Templates"
date = "2024-02-01"
layout = "layouts/blog.html"
tags = ["templates", "jinja2"]
description = "How to use Jinja2 layouts, partials, and components in Layora."
---

# Working with Templates

Layora uses **Jinja2** for all templating.

## Layout inheritance

Create a base layout in `templates/layouts/base.html`:

```html
<!DOCTYPE html>
<html>
<head><title>{{ page.title }}</title></head>
<body>
  {% block content %}{{ content }}{% endblock %}
</body>
</html>
```

Then extend it in another layout:

```html
{% extends "layouts/base.html" %}

{% block content %}
<article>{{ content }}</article>
{% endblock %}
```

## Partial includes

Break shared UI into partials:

```html
{% include "partials/navbar.html" %}
{% include "partials/footer.html" %}
```

## Components

Reusable components live in `templates/components/`:

```html
{% include "components/card.html" %}
```

## Template variables

Access site config and page metadata anywhere:

```html
<title>{{ page.title }} — {{ site.site_name }}</title>
<meta name="description" content="{{ page.description }}">
```

## Collections

Loop over blog posts or docs:

```html
{% for post in site.blog %}
  <a href="{{ post.url }}">{{ post.title }}</a>
{% endfor %}
```
