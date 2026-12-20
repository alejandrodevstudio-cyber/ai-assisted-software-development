# Security and privacy

The demo is a static educational application with deterministic text generation. No model API credentials are required. Use synthetic data only; never paste credentials, personal data or proprietary code into prompts or examples. Exported Markdown is user-controlled and is not executed by the application.

Local storage retains favorites and workflow progress in the browser. Shared devices may expose that state to other users of the same browser profile. Clear site data when necessary.

## Review evidence

- Local npm audit reported zero known vulnerabilities on 20 December 2026.
- A staged-file pattern search for selected common credential formats returned no matches.
- A broader keyword search identified educational files requiring manual inspection before publication.
- A browser regression test verified that a sample HTML injection input remained literal text.
- Generated reports, dependency folders and common temporary files were absent from the staged-file check.

These checks are limited: they do not prove absence of secrets, all injection vulnerabilities, supply-chain risks or security defects. Review source and Git history before sharing. Report issues through the repository without including confidential values.
