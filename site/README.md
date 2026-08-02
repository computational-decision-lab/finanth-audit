# Reviewer Reading Site

This directory is the static, English reviewer-reading surface for the public
FinAuth-Audit release. It is dependency-free and is deployed by
`.github/workflows/pages.yml`.

The page follows one reader-first route: real-world problem, plain-language
concepts, experiment design, mechanism interaction, evidence results,
limitations, engineering applications, and materials.

## Preview Locally

```bash
cd site
python -m http.server 4173
```

Open `http://localhost:4173/`. The canonical deployment URL is
`https://computational-decision-lab.github.io/finanth-audit/`.

## Public Boundary

Only public release assets may be referenced here. Do not add keys, hidden
material, restricted rows, internal review material, or absolute workspace
paths. The Pages workflow rejects key/hidden filenames and private-workspace
references before upload.
