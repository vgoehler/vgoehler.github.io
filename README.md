# goehlerit.eu

Personal academic homepage of Volker Göhler, built with [Quarto](https://quarto.org/) and served by GitHub Pages at https://goehlerit.eu.

## Layout

| Path | Content |
|---|---|
| `index.qmd`, `research.qmd`, `publications.qmd`, `talks.qmd`, `teaching.qmd` | English pages |
| `de/` | German pages (`index`, `forschung`, `publikationen`, `vortraege`, `lehre`) |
| `data/publications.yml` | Publication list, used by both languages |
| `data/talks.yml` | Talks and outreach, used by both languages |
| `images/` | Portrait |
| `_quarto.yml` | Shared settings |
| `_quarto-en.yml`, `_quarto-de.yml` | Language profiles with navbar and page list |
| `CNAME` | Custom domain, copied to `docs/` on every render |

## Building

```bash
./render.sh
```

Quarto clears `docs/` on every full render, so the English profile renders into `docs/`, the German profile into `_site_de/`, and the script copies `_site_de/de/` to `docs/de/`.
The GitHub Actions workflow runs the same script on every push to `main` and commits `docs/`.

## Adding a publication or talk

Add an entry to `data/publications.yml` or `data/talks.yml`.
The `date` sorts the list, `categories` feed the filter on the right.
