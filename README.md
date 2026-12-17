# Wormhole — Documentation

Source for the public documentation site of **Wormhole**, seamless graphical and physical portals for URP.

Built with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/).

## Local preview

```bash
pip install -r requirements.txt
mkdocs serve
```

Open http://127.0.0.1:8000.

## Publish

Pushing to `main` builds the site and deploys it to GitHub Pages via `.github/workflows/deploy-docs.yml`.
Enable Pages once: **Settings > Pages > Build and deployment > Source: GitHub Actions**.

## Structure

- `docs/` — the pages (Markdown).
- `mkdocs.yml` — site config and navigation.
- `docs/api-reference.md` — generated from the package's public types.
