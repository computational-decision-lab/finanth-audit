# Reviewer Reading Site

This directory is the static, English reviewer-reading surface for the public
FinAuth-Audit release. It is dependency-free and is deployed by
`.github/workflows/pages.yml`.

## Preview Locally

```bash
cd site
python -m http.server 4173
```

Open `http://localhost:4173/`. The canonical deployment URL is
`https://colin-wang-research.github.io/finanth-audit/`.

## Public Boundary

Only public release assets may be referenced here. Do not add keys, hidden
material, restricted rows, internal review material, or absolute workspace
paths. The Pages workflow rejects key/hidden filenames and private-workspace
references before upload.
