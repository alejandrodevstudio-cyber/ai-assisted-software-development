# Bug Triage Engine

## Problem and requirements

Classify reported bugs using severity and reproducibility, then sort by priority while preserving input order for ties.

## Example prompt (authored template, not an actual session transcript)

Implement triage using only the Python standard library. Goal: Classify reported bugs using severity and reproducibility, then sort by priority while preserving input order for ties. Include normal, boundary and invalid-input tests. Explain assumptions and limitations. Do not invent execution results.

## Implementation and decision

See [`triage`](../src/case_studies.py). Keep business logic independent of UI and external services so fixtures are reproducible. Inputs are synthetic.

## Reproduce

From the repository root:

```python
from src.case_studies import triage
print(triage([{"id": "B1", "severity": "low", "reproducible": True}, {"id": "B2", "severity": "high", "reproducible": False}]))
```

Run `python -m unittest tests.test_case_studies -v` to validate the cases. Record actual results separately.

## Limitations

Rules are illustrative; real incident priority requires human judgment.
