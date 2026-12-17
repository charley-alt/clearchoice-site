# Clear Choice Utilities website

Static site for clearchoiceutilities.co.uk, hosted on Cloudflare Pages (project `clearchoice-site`, https://clearchoice-site-cde.pages.dev).

- `site/` is what gets published (Cloudflare Pages build output directory: `site`, no build command).
- `build.py` regenerates the HTML pages in `site/` with the shared header and footer: `python3 build.py site`.
- Every push to `main` deploys automatically.

The contact form sends through FormSubmit to info@clearchoiceutilities.co.uk (the first enquiry triggers a one-time activation email to that inbox).

Pushes to `main` auto-deploy via the Cloudflare Workers and Pages GitHub app (repo access granted 17 Dec 2026).
