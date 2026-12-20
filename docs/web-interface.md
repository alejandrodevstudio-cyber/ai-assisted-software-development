# Web interface

Run `python -m http.server 8000 --bind 127.0.0.1` from the repository root and visit `http://127.0.0.1:8000/demo/`. The interface fetches the checked-in JSON catalogues, uses deterministic JavaScript composition, and keeps workflow state in memory until reload. No model calls or arbitrary code execution. Use only synthetic context. Run `node --test tests/test_web_engine.mjs` for JavaScript unit tests. Python examples are separate from the browser.
