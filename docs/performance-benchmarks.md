# Performance benchmarks

Local Lighthouse 13.9.1 navigation runs, 20 December 2026. Scores are laboratory measurements from a single Windows development environment.

| Category | Mobile before | Mobile after | Desktop before | Desktop after |
|---|---:|---:|---:|---:|
| Performance | 86 | 100 | 100 | 100 |
| Accessibility | 100 | 100 | 100 | 100 |
| Best Practices | 100 | 100 | 100 | 100 |
| SEO | 91 | 100 | 91 | 100 |

| Metric | Mobile before | Mobile after | Desktop after |
|---|---:|---:|---:|
| FCP | 0.8 s | 0.8 s | 0.2 s |
| LCP | 1.7 s | 1.7 s | 0.4 s |
| TBT | 100 ms | 20 ms | 0 ms |
| CLS | 0.254 | 0 | 0 |
| Speed Index | 0.8 s | 1.0 s | 0.2 s |

The mobile Speed Index increased slightly while remaining within the project target. Results vary with hardware, browser, network and hosting. Repeat measurements after deployment. Generate local HTML and JSON reports using `npm run audit:performance`; raw reports are not intended for publication.
