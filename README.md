# Layora

<p align="center">
  <strong>A lightweight, HTML-first static site generator built with Python.</strong>
</p>

<p align="center">
  <img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white">
  <img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-green?style=flat-square">
  <img alt="Static Site Generator" src="https://img.shields.io/badge/Type-Static%20Site%20Generator-blue?style=flat-square">
  <img alt="HTML First" src="https://img.shields.io/badge/HTML-first-orange?style=flat-square">
</p>

Layora compiles Markdown and HTML content into clean static websites using Jinja2 layouts, reusable partials, components, collections, static assets, and Python plugins. It is built for developers who want maintainable multi-page sites without a JavaScript framework, hydration layer, or heavy build toolchain.

## Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [CLI Commands](#cli-commands)
- [Content Example](#content-example)
- [Templates](#templates)
- [Collections](#collections)
- [Configuration](#configuration)
- [Plugins](#plugins)
- [Deployment](#deployment)
- [Contributing](#contributing)

## Features

- Markdown and HTML content pages
- TOML frontmatter for page metadata
- Jinja2 layouts, blocks, partials, and components
- Automatic collections from content folders such as `content/blog/`
- Static asset copying from `static/` to `output/`
- Incremental builds backed by cached file hashes
- Live reload development server
- Python plugin hooks for custom build behavior
- Pure static output that can be deployed anywhere

## Installation

Requirements:

- Python 3.10+
- `pip`

```bash
git clone https://github.com/Anooppandikashala/layora.git
cd layora
pip install -e .
```

Verify the installation:

```bash
layora --help
```

## Quick Start

This repository includes a ready-to-build sample site.

```bash
layora build
layora serve --port 3000
```

Open `http://localhost:3000`, then edit files in `content/`, `templates/`, or `static/`.

## Project Structure

```text
.
├── layora/              # Core Python package
├── content/             # Markdown and HTML pages
├── templates/           # Jinja2 layouts, partials, and components
├── static/              # CSS, images, scripts, and other static files
├── plugins/             # Optional Python build plugins
├── output/              # Generated static site
├── cache/               # Incremental build cache
├── config.toml          # Site configuration
└── pyproject.toml       # Package metadata and dependencies
```

## CLI Commands

```bash
layora build                   # Build the site into output/
layora build --incremental     # Rebuild changed content where possible
layora serve --port 3000       # Build, serve, watch, and live reload
layora watch                   # Watch and rebuild without serving
layora clean --yes             # Remove output/ and cache/
layora new page about          # Create content/about.md
layora new post hello-world    # Create content/blog/hello-world.md
```

## Content Example

Create Markdown or HTML files in `content/` with TOML frontmatter.

```markdown
---
title = "About"
layout = "layouts/base.html"
description = "About this site"
---

# About

Write your Markdown content here.
```

HTML pages are supported too:

```html
---
title = "Contact"
layout = "layouts/base.html"
---

<h1>Contact</h1>
<p>Send us a message.</p>
```

## Templates

Layouts live in `templates/layouts/` and wrap page content.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <title>{{ page.title }} - {{ site.site_name }}</title>
  <link rel="stylesheet" href="{{ url('css/style.css') }}">
</head>
<body>
  {% include "partials/navbar.html" %}
  <main>{{ content }}</main>
  {% include "partials/footer.html" %}
</body>
</html>
```

Use `templates/partials/` for shared fragments and `templates/components/` for reusable UI sections.

## Collections

Every subdirectory in `content/` becomes a collection:

```text
content/blog/first-post.md -> site.blog
content/docs/intro.md     -> site.docs
```

Collection `index.md` files act as listing pages and are excluded from collection items.

```html
{% for post in site.blog %}
  <a href="{{ post.url }}">{{ post.title }}</a>
{% endfor %}
```

## Configuration

Configure your site in `config.toml`.

```toml
site_name = "My Layora Site"
base_url = "https://example.com"
description = "A fast, beautiful static site built with Layora"
author = "Your Name"
```

Common optional settings:

```toml
default_layout = "layouts/base.html"
pretty_urls = true
output_dir = "output"
content_dir = "content"
templates_dir = "templates"
static_dir = "static"
```

Any extra key is available in templates through the `site` object.

## Plugins

Create Python plugins in `plugins/`. Any class inheriting from `layora.plugins.Plugin` is loaded automatically.

```python
from pathlib import Path
from layora.plugins import Plugin

class SitemapPlugin(Plugin):
    name = "sitemap"

    def on_build_complete(self, pages, output_dir: Path):
        pass
```

The included `plugins/sitemap.py` demonstrates build-complete generation of `output/sitemap.xml`.

## Deployment

Build the site:

```bash
layora build
```

Deploy the contents of `output/` to any static host, including Netlify, Vercel, GitHub Pages, Cloudflare Pages, S3, or a traditional web server.

Typical static host settings:

```text
Build command: layora build
Publish directory: output
```

## Contributing

Contributions are welcome. Before opening a pull request:

1. Install the project with `pip install -e .`.
2. Make focused changes in `layora/`, `content/`, `templates/`, or documentation.
3. Run `layora build` to verify the sample site still builds.
4. Include a short summary and validation notes in the pull request.

There is currently no committed test suite. If you add tests, place them in `tests/` and use `test_*.py` naming.

## License

This project is licensed under the MIT License.
