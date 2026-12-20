# Release Readiness Validator

## Problem and requirements

Require explicit passing evidence for tests, review and privacy checks, plus human approval.

## Example prompt (authored template, not an actual session transcript)

Implement release_readiness using only the Python standard library. Goal: Require explicit passing evidence for tests, review and privacy checks, plus human approval. Include normal, boundary and invalid-input tests. Explain assumptions and limitations. Do not invent execution results.

## Implementation and decision

See [`release_readiness`](../src/case_studies.py). Keep business logic independent of UI and external services so fixtures are reproducible. Inputs are synthetic.

## Reproduce

From the repository root:

```python
from src.case_studies import release_readiness
print(release_readiness({"tests": {"passed": True, "evidence": "Local fixture"}}))
```

Run `python -m unittest tests.test_case_studies -v` to validate the cases. Record actual results separately.

## Limitations

Evidence is user-supplied; this function cannot independently verify CI or certify security.
