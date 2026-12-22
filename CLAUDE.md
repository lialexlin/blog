# blog

Jekyll site, published by GitHub Pages on push to `main`, with no staging: ship through a PR, whose `Pages build` check runs the production engine. The test, locally: `bundle exec jekyll build && $(command -v python || command -v python3) .github/check.py`. What it enforces, frontmatter keys included, is in `.github/checks.md`.

- Everything committed at the repo root is served publicly unless `_config.yml` excludes it. Nothing private belongs here.
- A root filename is the URL slug. Renaming a published post breaks its inbound links.
- `styles.css` takes its tokens from Alex's claude.ai/design project `019dd1ca-a689-7f36-a153-a15ba8d705f5`: re-sync from it, never change a token value here.
