# Quality assurance lab

The six constructed examples illustrate a review finding, a corrected implementation and regression criteria. Run `python -m unittest discover -s tests -v` from the repository root.

The examples cover normal inputs, empty inputs, caller-state preservation, decimal arithmetic and SQLite parameter binding. The redaction example only recognises simple single-line assignments; it cannot detect every secret format or prove that text is safe to share. Do not enter real credentials. SQL parameter binding protects values in this specific query, not arbitrary SQL or database permissions.

For agent-assisted changes, establish expected behavior first, inspect the diff, run independent tests and record observed outcomes. These examples are educational and do not constitute a security audit.

<!-- release-qa-2026-12-20 -->
## Release validation

152 distinct automated checks passed locally: 90 Python, 39 JavaScript, 12 functional browser and 11 axe-core checks. CI runs Python on two versions and the browser suites in Chromium. See [engineering incidents](engineering-incidents.md) and [performance benchmarks](performance-benchmarks.md). Automated accessibility checks do not establish full WCAG conformance.
