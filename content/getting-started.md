---
title = "Getting Started"
layout = "layouts/base.html"
description = "Learn how to build your first site with Layora"
---

# Getting Started with Layora

Layora turns Markdown and HTML files into a complete static website using Jinja2 templates. No JavaScript framework. No build toolchain. Just Python.

---

## 1. Install

Requires Python 3.10+.

```bash
git clone https://github.com/Anooppandikashala/layora.git
cd layora
pip install -e .
```

Verify the install:

```bash
layora --help
```

---

## 2. Project structure

A Layora project needs these folders:

```
my-site/
├── content/       ← your pages (Markdown or HTML)
├── templates/     ← Jinja2 layouts, partials, components
├── static/        ← CSS, JS, images — copied as-is
├── config.toml    ← site name, base URL, options
└── output/        ← generated site (created on build)
```

---

## 3. Configure your site

Edit `config.toml`:

```toml
site_name   = "My Site"
base_url    = "https://example.com"
description = "My first Layora site"
author      = "Your Name"
```

Any key you add here is accessible in templates as `{{ site.your_key }}`.

---

## 4. Create your first page

Pages live in `content/`. Use the CLI to scaffold one:

```bash
layora new page about
```

This creates `content/about.md`:

```markdown
---
title = "About"
layout = "layouts/base.html"
---

# About

Write content here. Use **Markdown** freely.
You can also use template variables: {{ site.site_name }}
```

The `layout` field points to a template in `templates/layouts/`.

---

## 5. Create a blog post

```bash
layora new post hello-world
```

Creates `content/blog/hello-world.md`. Any subfolder in `content/` is a **collection** — automatically available in templates as `site.blog`, `site.docs`, etc.

---

## 6. Build

```bash
layora build
```

Output goes to `output/`. Each page gets a clean URL:

| Content file | URL |
|---|---|
| `content/index.md` | `/` |
| `content/about.md` | `/about/` |
| `content/blog/hello-world.md` | `/blog/hello-world/` |

---

## 7. Serve with live reload

```bash
layora serve --port 3000
```

- Builds the site
- Starts a server at `http://localhost:3000`
- Watches for file changes and rebuilds automatically
- Refreshes the browser on every save

---

## 8. Templates

Layouts live in `templates/layouts/`. Your content is injected via `{{ content }}`:

```html
<!DOCTYPE html>
<html>
<head>
  <title>{{ page.title }} — {{ site.site_name }}</title>
  <link rel="stylesheet" href="{{ url('css/style.css') }}">
</head>
<body>
  {% include "partials/navbar.html" %}
  <main>{{ content }}</main>
  {% include "partials/footer.html" %}
</body>
</html>
```

**Key variables:**

| Variable | Value |
|---|---|
| `{{ page.title }}` | frontmatter `title` |
| `{{ page.url }}` | page URL like `/about/` |
| `{{ page.date }}` | frontmatter `date` |
| `{{ page.tags }}` | frontmatter `tags` list |
| `{{ site.site_name }}` | from `config.toml` |
| `{{ site.blog }}` | all posts in `content/blog/` |
| `{{ content }}` | rendered page body |
| `{{ url('path') }}` | path prefixed with `base_path` |

---

## 9. Use components

Loop over a collection and render a card:

```html
{% for post in site.blog %}
{% include "components/card.html" %}
{% endfor %}
```

Inside the loop, `post` is available in `card.html` as a `Page` object.

---

## 10. Deploy

```bash
layora build
```

Upload the `output/` directory to any static host:

- **Netlify / Vercel** — set build command to `layora build`, publish dir to `output`
- **GitHub Pages** — copy `output/` to `docs/` and push
- **S3 / Cloudflare Pages / any CDN** — upload `output/` contents directly

---

## CLI quick reference

```bash
layora build                    # full build
layora build --incremental      # rebuild only changed files
layora serve --port 3000        # build + live reload server
layora watch                    # watch and rebuild (no server)
layora clean                    # delete output/ and cache/
layora new page <name>          # scaffold a new page
layora new post <name>          # scaffold a new blog post
```

---

Next: explore `templates/` in this project to see working layouts, partials, and components.
