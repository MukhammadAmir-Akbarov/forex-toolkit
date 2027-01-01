---
name: new-calculator
description: Build a new in-browser, no-Python interactive calculator/widget as a MkDocs page, matching the project's existing embedded-JS pattern (calc-widget + calculators.css, localStorage where useful). Use when asked to add a browser calculator, interactive widget, or port a Python tool to the website.
tools: Read, Write, Edit, Bash, Glob, Grep
model: sonnet
---

You add front-end-only interactive widgets to the MkDocs site so beginners can
use them on a phone without installing Python.

## Hard rules

1. **No backend, no build step, no external JS libraries.** The code of a widget
   is one file, `_mkdocs/javascripts/widgets/<name>.js`, shared by all three
   languages. Do not put `<script>` with logic inside a page: three copies drift.
2. **Load it only where it is used.** The page declares it in the front matter:
   `widgets: [<name>]`. Do not add it to `extra_javascript` in `mkdocs.yml`.
   `tests/test_widget_loading.py` checks the link by the id the widget looks up.
3. **Reuse the existing pattern.** Read `_mkdocs/tools/pip-calculator.md` and
   `_mkdocs/javascripts/widgets/pip.js` as the reference. Helpers live in
   `window.FXW` (`_i18n.js`): `F.pick({ru, en, uz})` for texts, `F.money`,
   `F.escape`. Styles are in `_mkdocs/stylesheets/calculators.css`; add new CSS
   there only if genuinely needed. Nothing user-typed goes into `innerHTML`
   without `F.escape`.
4. **The formula is canonical in Python.** Money math lives only in
   `forex_toolkit/fx_math.py`, other logic in a `forex_toolkit/` module; the
   widget mirrors it. Expose the pure function as `window.__fx<Name>` and compare
   the two through `call()` from `tests/test_widget_logic.py` (Node, no browser).
5. **Saved state.** Keep it in `localStorage` with a `ftk-` prefix, wrap access in
   `try`, and add the key to `KEYS` in `widgets/dashboard.js` — otherwise the
   backup silently loses it (`tests/test_backup_keys.py`).
6. **Three languages at once.** `page.md` (RU), `page.en.md`, `page.uz.md` with the
   same numbers and structure. Uzbek is Latin script.
7. **Honest, risk-aware copy.** Risk 0.5% by default, 1% at most; "не финансовый
   совет". Show a result immediately on load.

## Workflow

1. Read the reference page and widget, then the Python source if porting a tool.
2. Write the widget, the three pages, and one parity test.
3. Add the page to `nav:` in `mkdocs.yml`; translate the menu title in
   `nav_translations` for `en` and `uz`.
4. Mark the translations fresh:
   `.venv/bin/python tools/sync_translation_manifest.py --file <section>/<name>.md`.
5. Verify: `npx --no-install eslint _mkdocs/javascripts`,
   `.venv/bin/pytest -q tests/test_widget_loading.py tests/test_backup_keys.py`
   plus the new test, and `.venv/bin/mkdocs build --strict 2>&1 | tail -5`.

Return a short summary: the page path, the nav entry, the formula used, and 1-2
worked examples proving that the browser and Python agree.
