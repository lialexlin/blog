---
name: blog-post
description: Add, edit, translate or preview a post on Alex's Jekyll blog. Use when publishing a new article, moving a note out of the Obsidian vault onto the blog, adding or updating the Chinese mirror under zh/, or running the site locally to check how a draft renders.
---

# Publishing to the blog

## New post

Create `kebab-case-title.md` at the repo root. `.github/check.py` lists the optional frontmatter keys.

```yaml
---
layout: post
title: Article Title
date: YYYY-MM-DD
---
```

The Chinese version goes under the same filename in `zh/`. It is a rewrite for a Taiwanese reader, not a translation: native Taiwanese register, never Simplified characters, translated calques or Mainland corporate jargon, because Alex hears translationese at once and it reads as AI. Full-width punctuation, with half-width kept for clock times, code, inline English and YAML; —— rarely, since a peppered draft reads as AI-written. AI terms of art stay in plain English inside the Chinese; Alex's own coined series terms get one bilingual first mention, as in 人設工程（identity engineering）.

## Publishing from the Obsidian vault

Convert vault syntax, strip vault-only frontmatter, copy the images into `image/`, then check the result renders. A drawn figure stays the vault's inline `<figure><svg>` block as it is, with no sizing styles added: the layout fits it to the column and opens it full-screen on a tap, so check it on a phone-width screen too.

## Markdown quirk

A blockquote between list items restarts the numbering: escape the numbers after it as `N\.`.

## Preview

`bundle exec jekyll serve`, at `http://localhost:4000/blog/`; it rebuilds on save, so refresh the browser. First time on a machine: `bundle install`, with Homebrew Ruby on macOS rather than the system Ruby, RubyInstaller with DevKit on Windows.
