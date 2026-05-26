# Layora

A modern, lightweight, HTML-first static site generator built in Python.

---

## What is Layora?

Layora compiles content files (Markdown or HTML) into a clean static website using Jinja2 templates, reusable layouts, partial includes, and an automatic collections system — with no JavaScript framework, no build toolchain, and no complexity.

---

## Installation

**Requirements:** Python 3.10+

```bash
git clone https://github.com/Anooppandikashala/layora.git
cd layora
pip install -e .
```

Verify:

```bash
layora --help
```

---

## Quick Start

```bash
# 1. Create a new project directory
mkdir my-site && cd my-site

# 2. Copy the example structure from Layora
cp -r /path/to/layora/{content,templates,static,config.toml} .

# 3. Build
layora build

# 4. Serve with live reload
layora serve --port 3000
```

Open `http://localhost:3000` in your browser. Edit any file in `content/` or `templates/` — the browser refreshes automatically.

---

## Project Structure

```
my-site/
├── content/                  # Your pages and posts
│   ├── index.md              # Home page
│   ├── about.md              # Regular page
│   └── blog/                 # Blog collection (any subfolder = collection)
│       ├── index.md          # Blog listing page
│       └── first-post.md     # Blog post
│
├── templates/                # Jinja2 templates
│   ├── layouts/
│   │   ├── base.html         # Base layout
│   │   └── blog.html         # Blog post layout (extends base)
│   ├── partials/
│   │   ├── navbar.html       # Reusable navbar
│   │   └── footer.html       # Reusable footer
│   └── components/
│       └── card.html         # Reusable card component
│
├── static/                   # Copied as-is to output/
│   └── css/
│       └── style.css
│
├── plugins/                  # Optional Python plugins
│   └── sitemap.py
│
├── config.toml               # Site configuration
└── output/                   # Generated site (do not edit)
```

---

## Creating Content

### Markdown page

```markdown
---
title = "About"
layout = "layouts/base.html"
description = "About this site"
---

# About Us

Write **Markdown** here. You can also use `{{ site.site_name }}` and other template variables.
```

### HTML page

```html
---
title = "Contact"
layout = "layouts/base.html"
---

<h1>Contact</h1>
<form action="/submit" method="POST">
  <input type="email" name="email">
  <button type="submit">Send</button>
</form>
```

### HTML page with full Jinja2 inheritance

If your page starts with `{% extends %}`, Layora renders it as a full Jinja2 template and skips the layout frontmatter:

```html
{% extends "layouts/base.html" %}

{% block content %}
<h1>Custom Page</h1>
<p>Full control over the layout.</p>
{% endblock %}
```

---

## Frontmatter Reference

Frontmatter uses TOML syntax between `---` delimiters at the top of the file.

```toml
---
title = "Page Title"                   # Required for <title> tag
layout = "layouts/base.html"           # Which layout to use
description = "Short description"      # Used in meta description
date = "2024-01-15"                    # Used for sorting collections
tags = ["python", "tutorial"]          # Tag list
draft = true                           # Exclude from build
---
```

Any extra field you add is accessible in templates as `{{ page.metadata.your_field }}`.

---

## Layouts

Layouts live in `templates/layouts/`. They wrap your content.

### Base layout example (`templates/layouts/base.html`)

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <title>{{ page.title }} — {{ site.site_name }}</title>
  <link rel="stylesheet" href="{{ url('css/style.css') }}">
  {% block head %}{% endblock %}
</head>
<body>
  {% include "partials/navbar.html" %}
  <main>
    {% block content %}
    {{ content }}
    {% endblock %}
  </main>
  {% include "partials/footer.html" %}
</body>
</html>
```

### Extending a layout (`templates/layouts/blog.html`)

```html
{% extends "layouts/base.html" %}

{% block content %}
<article>
  <h1>{{ page.title }}</h1>
  <time>{{ page.date }}</time>
  <div class="content">{{ content }}</div>
</article>
{% endblock %}
```

In a content page, select a layout with frontmatter:

```toml
layout = "layouts/blog.html"
```

---

## Partials

Reusable HTML fragments. Include them anywhere in a layout or content page:

```html
{% include "partials/navbar.html" %}
{% include "partials/footer.html" %}
```

Partials have access to the same `page` and `site` variables as layouts.

---

## Components

Components live in `templates/components/`. They work the same as partials but are intended for reusable UI blocks.

```html
{% for post in site.blog %}
{% include "components/card.html" %}
{% endfor %}
```

Inside the loop, `post` is available in `card.html`.

---

## Collections

Any subfolder in `content/` automatically becomes a collection.

```
content/blog/first-post.md   →  site.blog
content/docs/intro.md        →  site.docs
```

**`index.md` files inside a collection folder are excluded from the collection** — they serve as the collection's listing page.

Loop over a collection in any template or content file:

```html
{% for post in site.blog %}
<a href="{{ post.url }}">{{ post.title }}</a>
{% endfor %}
```

Available on each item: `post.title`, `post.url`, `post.date`, `post.tags`, `post.description`, `post.draft`, `post.slug`, `post.metadata`.

Collections are sorted by `date` descending, then `title`.

---

## Template Variables

### `site` object

| Variable | Source |
|---|---|
| `site.site_name` | `config.toml` |
| `site.base_url` | `config.toml` |
| `site.base_path` | derived from `base_url` |
| `site.description` | `config.toml` |
| `site.blog` | content/blog/ collection |
| `site.docs` | content/docs/ collection |
| `site.YOUR_KEY` | any extra key in `config.toml` |

### `page` object

| Variable | Source |
|---|---|
| `page.title` | frontmatter `title` |
| `page.description` | frontmatter `description` |
| `page.date` | frontmatter `date` |
| `page.tags` | frontmatter `tags` |
| `page.url` | computed from file path |
| `page.slug` | filename without extension |
| `page.draft` | frontmatter `draft` |
| `page.metadata` | full frontmatter dict |

### `content` variable

The rendered HTML of the current page body. Output it in your layout:

```html
{{ content }}
```

### `url()` helper

Prepends `base_path` to any path. Use for all asset and internal links:

```html
<link rel="stylesheet" href="{{ url('css/style.css') }}">
<a href="{{ url('/about/') }}">About</a>
```

---

## Config Reference (`config.toml`)

```toml
site_name    = "My Site"           # Site title
base_url     = "https://example.com"  # Full URL (sets base_path automatically)
description  = "My site description"
author       = "Your Name"         # Accessible as site.author

# Optional overrides
default_layout = "layouts/base.html"
pretty_urls    = true              # content/about.md → /about/
output_dir     = "output"
content_dir    = "content"
templates_dir  = "templates"
static_dir     = "static"
```

Any key not listed above is accessible in templates as `site.your_key`.

---

## CLI Reference

```bash
layora build                   # Full build
layora build --incremental     # Rebuild only changed content files
layora serve                   # Build + serve with live reload (default port 3000)
layora serve --port 8080       # Custom port
layora watch                   # Watch and rebuild without server
layora clean                   # Delete output/ and cache/
layora new page about          # Create content/about.md
layora new post my-first-post  # Create content/blog/my-first-post.md
```

---

## URL Structure

With `pretty_urls = true` (default):

| Content file | Output file | URL |
|---|---|---|
| `content/index.md` | `output/index.html` | `/` |
| `content/about.md` | `output/about/index.html` | `/about/` |
| `content/blog/first-post.md` | `output/blog/first-post/index.html` | `/blog/first-post/` |
| `content/blog/index.md` | `output/blog/index.html` | `/blog/` |

---

## Static Assets

Everything in `static/` is copied as-is to `output/`:

```
static/css/style.css   →   output/css/style.css   →   /css/style.css
static/js/app.js       →   output/js/app.js        →   /js/app.js
static/images/logo.png →   output/images/logo.png  →   /images/logo.png
```

Reference in templates using `url()`:

```html
<link rel="stylesheet" href="{{ url('css/style.css') }}">
<img src="{{ url('images/logo.png') }}" alt="Logo">
```

---

## Plugins

Create a `.py` file in `plugins/`. Any class inheriting from `layora.plugins.Plugin` is loaded automatically.

```python
from layora.plugins import Plugin
from pathlib import Path

class MyPlugin(Plugin):
    name = "my-plugin"

    def on_site_init(self, config):
        pass  # Called once before the build starts

    def on_page_parsed(self, page):
        pass  # Called after each page is parsed (before render)

    def on_page_rendered(self, page):
        pass  # Called after each page is rendered

    def on_build_complete(self, pages, output_dir: Path):
        pass  # Called after all pages are built
```

A working `plugins/sitemap.py` is included in the example site — it generates `output/sitemap.xml` on every build.

---

## Incremental Builds

Layora caches MD5 hashes of all content files in `cache/hashes.json`.

- **Content file changed** → only that page rebuilds
- **Template file changed** → all pages rebuild (templates have no per-page dependency tracking yet)
- **Static file changed** → that file is copied

```bash
layora build --incremental
```

---

## Development Workflow

```bash
layora serve --port 3000
```

1. Opens a live-reload server at `http://localhost:3000`
2. Watches `content/`, `templates/`, and `static/` for changes
3. Rebuilds automatically on every save
4. Refreshes the browser

---

## Deployment

The `output/` directory is a complete, self-contained static site. Deploy it anywhere:

**Netlify / Vercel**
```
Build command: layora build
Publish dir:   output
```

**GitHub Pages**
```bash
layora build
cp -r output/* docs/
git add docs && git commit -m "deploy" && git push
```

**Any static host (S3, Cloudflare Pages, etc.)**
Upload the contents of `output/` directly.

---

## Project Philosophy

- **HTML-first** — no React, no hydration, no virtual DOM
- **Simple** — one config file, predictable folder structure
- **Fast** — incremental builds, minimal dependencies
- **Extensible** — plugins for anything else
