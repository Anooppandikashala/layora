---
title = "Getting Started with Layora"
date = "2024-01-15"
layout = "layouts/blog.html"
tags = ["tutorial", "layora"]
description = "A quick guide to building your first site with Layora."
---

# Getting Started with Layora

Layora is a modern, lightweight, HTML-first static site generator built in Python.

## Installation

```bash
pip install layora
```

## Create a new site

```bash
mkdir my-site && cd my-site
layora new page index
layora new post hello-world
```

## Build

```bash
layora build
```

## Serve with live reload

```bash
layora serve
```

Your site will be available at `http://localhost:3000`.

## Folder structure

```
my-site/
├── content/        # Markdown and HTML pages
├── templates/      # Jinja2 layouts and partials
├── static/         # CSS, JS, images
├── config.toml     # Site configuration
└── output/         # Generated output (git-ignored)
```

That's it! Happy building.
