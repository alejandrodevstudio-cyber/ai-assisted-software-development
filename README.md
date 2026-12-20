<p align="center"><img src="assets/studio-header.svg" alt="AI Engineering Studio — ALEDEV" width="100%"></p>

# AI Engineering Studio

An educational, AI-assisted software engineering portfolio project exploring structured prompts, development workflows, quality assurance and practical engineering decisions.

[![CI](https://github.com/alejandrodevstudio-cyber/ai-assisted-software-development/actions/workflows/ci.yml/badge.svg)](https://github.com/alejandrodevstudio-cyber/ai-assisted-software-development/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12-3776AB)
![JavaScript](https://img.shields.io/badge/JavaScript-ES%20modules-F7DF1E)
![Release](https://img.shields.io/badge/version-1.0.0-8b5cf6)

## Interactive workspace

- 60 engineering prompts across 12 categories, with search, pagination and favorites.
- Prompt builder with synthetic presets, live preview and Markdown export.
- 10 four-step engineering workflows with persistent progress.
- 15 document templates with editable fields and Markdown export.
- Six before/after quality examples and five practical case studies.
- Global resource search, documentation viewer and user guide.

The browser application generates text deterministically. It does not call an AI model, execute generated code or require paid APIs. AI coding assistance was used during development; this project is a learning and demonstration resource, not a claim of independent mastery of every implementation detail.

## Run locally

Requirements: Python 3.11 or 3.12, Node.js 26 (local development version), npm and Chromium for browser tests.

```sh
npm ci
npx playwright install chromium
python -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000/demo/. On Windows, use `py` in place of `python` if necessary, and `npm.cmd` / `npx.cmd` in PowerShell. On Linux, browser test dependencies can be installed with `npx playwright install --with-deps chromium`.

## Quality gates

```sh
python -m unittest discover -s tests -v
npm test
npm run test:e2e
npm run audit:a11y
npm audit
npm run audit:performance
```

Run the browser checks with their own managed server. Lighthouse uses a separate local server and requires an available Chrome-compatible browser.

| Suite | Local result |
|---|---:|
| Python | 90/90 |
| JavaScript | 39/39 |
| Browser functional | 12/12 |
| Automated accessibility | 11/11 |
| Total distinct checks | 152/152 |

Local Lighthouse navigation audit (20 December 2026): 100/100 in Performance, Accessibility, Best Practices and SEO on both mobile and desktop. These are laboratory observations, not production guarantees or accessibility certification.

## Engineering documentation

- [Architecture](docs/architecture.md)
- [AI-assisted workflow](docs/ai-assisted-workflow.md)
- [Quality assurance](docs/quality-assurance.md)
- [Engineering incidents](docs/engineering-incidents.md)
- [Performance benchmarks](docs/performance-benchmarks.md)
- [Security and privacy](docs/security.md)
- [Limitations](docs/limitations.md)
- [Change log](CHANGELOG.md)

## Repository structure

```text
assets/          Visual identity
case-studies/    Synthetic engineering scenarios
demo/            Static browser application
docs/           Technical documentation
examples/        Before/after quality examples
prompts/         Prompt catalogue
scripts/         Audit runner
src/             Python reference implementations
templates/       Engineering document templates
tests/           Unit and browser checks
workflows/       Development workflow catalogue
```

Built as part of the ALEDEV / Developer Studio learning portfolio.
