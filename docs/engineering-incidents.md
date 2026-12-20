# Engineering incidents

These are observed development incidents, not hypothetical exercises.

| Incident | Diagnosis and correction | Verification |
|---|---|---|
| Workspace failed to initialize with `workflows is not defined` | Restored the missing workflow rendering function after a workspace update. | Browser startup and navigation regression test subsequently passed. |
| 11 of 12 initial browser checks failed | Shared navigation locator could not resolve exact accessible button names; added explicit accessible labels. | 11 of 12 checks passed on the next full run. |
| Favorites check timed out | Show filter lacked the expected accessible name; added explicit label. | Favorites persistence/removal and all 12 browser checks passed. |
| Mobile CLS 0.254 | Initial navigation layout changed during startup; pre-populated navigation to stabilize the layout. | CLS reported as zero in the subsequent local Lighthouse run. |
| SEO 91 | Added description metadata to the page. | Both local SEO scores reached 100. |

The initial unit suites did not catch the startup regression. Browser testing complements rather than replaces unit tests. No test assertions were removed to resolve the navigation failures.
