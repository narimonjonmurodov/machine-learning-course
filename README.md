# Model Fieldnotes

Model Fieldnotes is a static, source-grounded learning site for the 34-part machine learning course. It presents the supplied topic notes as responsive fieldnotes, links to the 445-page `MLCourseSlides.pdf`, provides prerequisite-aware navigation, browser-local progress, and interactive quizzes from the source quiz text.

The audience is expected to know basic Python. The site is in English and has no server or build-time dependencies.

## Source availability

This checkout contains the complete 34-note roadmap, the original slide deck, and a safe subset of the course practice materials:

- `topics/*.md` — all 34 source topic notes
- `MLCourseSlides.pdf` — the 445-page slide deck
- `MLCourse/` — 109 practice files (notebooks, scripts, datasets, and examples)

The site links each chapter to the matching materials that are present, including notebook downloads and GitHub views. Some referenced source material was intentionally withheld from this public bundle for privacy or safety; chapter pages identify unavailable materials without linking to excluded content.

## Use the site

Open `index.htm` directly or serve the repository locally:

```bash
python3 -m http.server 8000
```

Visit `http://localhost:8000/index.htm`. Progress and theme preferences are stored in browser `localStorage`; no account or network service is required.

To run a bundled lab, clone or download the repository, install the notebook's dependencies, and open the `.ipynb` file from the `MLCourse/` folder in Jupyter. The chapter resource panel also links each notebook to its GitHub file view. Notebooks and scripts may need course-specific packages, API credentials, or datasets; review their setup cells before running them.

## Publish with GitHub Pages

1. Open **Settings → Pages**.
2. Set **Source** to **Deploy from a branch** and choose the `main` branch and `/(root)`.
3. Save.
The site will be available at `https://<owner>.github.io/machine-learning-course/`.

The site uses relative paths and both `index.htm` and `index.html` entry points, so pages, assets, notebooks, and the PDF work at a GitHub Pages repository subpath.

## Project structure

```text
index.htm                 Root site entry
index.html                Compatibility redirect to index.htm
styles.css                Editorial scientific visual system
app.js                    Progress, theme, navigation, and quiz behavior
assets/logo-mark.svg      Brand mark
topics/*.md               Preserved source notes
topics/*.htm              Generated browser-readable fieldnotes
MLCourseSlides.pdf        Preserved 445-page source deck
MLCourse/                 Bundled notebooks, scripts, datasets, and examples
scripts/build_site.py     Deterministic static-page generator
tests/test_build_site.py  Standard-library site generation checks
```

Regenerate topic pages after source-note edits:

```bash
python3 scripts/build_site.py
python3 -m unittest discover -s tests
```

## Recommended repository description

**Model Fieldnotes — a source-grounded, GitHub Pages-ready field guide through 34 chapters of statistics, machine learning, deep learning, and generative AI.**

## Recommended topics

`machine-learning`, `python`, `data-science`, `deep-learning`, `generative-ai`, `education`, `github-pages`, `statistics`, `tensorflow`, `open-source-course`

## Contributors

- [@narimonjonmurodov](https://github.com/narimonjonmurodov) — repository creator and course author
- GitHub Copilot — implementation, rebuilding, and documentation assistance

## License

See [LICENSE](LICENSE). Original course materials remain attributed to their respective sources; this repository does not claim ownership of the supplied course slide deck or topic material.