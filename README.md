# andyaltahawisec.com

Static site for Andy Altahawi: capital markets, exchange listings and SEC filing services. Deployed on Render as a static site (no build step); the repo root is the publish path.

- `tools/build-pages.py` regenerates the 13 inner pages from the retired WordPress theme's content (local paths; run on the build machine only).
- `css/tokens.css` is the design system source of truth; `design.md` describes the locked system.
- The record and Longfin pages reproduce andyaltahawi.com's regulatory pages verbatim and canonicalize there. Do not edit them except to mirror the source.
