# What the checks enforce, and why

`.github/check.py` runs after a build into `_site`; the `Pages build` workflow runs it on every PR after building with GitHub Pages' own engine, so a change that breaks the live build fails on the PR instead of on `main`. The workflow only builds, never deploys; retire it when Pages moves to an Actions deploy that builds PRs the same way.

## Frontmatter

A post at the root or in `zh/` needs `layout: post`, `title` and `date`. Any other key than these is vault-only frontmatter and must be stripped before publishing:

- `lang`, `permalink`: a Chinese post needs `lang: zh` and `permalink: /zh/<filename without .md>`, because published Chinese URLs are extensionless and changing them breaks inbound links. Its `date` matches the English post of the same name.
- `wip`: English, listed under Work in progress; Chinese, unlisted until removed.
- `index: false`: on no listing.
- `hide_toc`: no table of contents.
- `hide_date`: no date above the title.
- `source`: the vault note the post is generated from.

## Post bodies

- No `[[wiki]]` links and no `dataview` blocks; neither renders here.
- A heading right after a list item, quote or indented line needs a blank line before it, or kramdown nests the heading inside that block.

## Built site

- `CLAUDE.md`, `AGENTS.md`, `README.md` and `Gemfile*` must not appear in `_site`: Pages renders a Markdown file without frontmatter to `.html`. The match is by case-sensitive prefix, because Windows globs ignore case and would catch `claude-code-*`.
- Every local `<img>` resolves to a file in `_site`.
- Each listing (English published, English work in progress, Chinese published) shows exactly the posts frontmatter says, newest first, with matching post counts.
- `liquid.strict_filters` in `_config.yml` is on so that a filter Pages' Jekyll 3 lacks fails the build instead of rendering blank.
