# Product Requirements Validator

## Problem and requirements

Check that every requirement has a unique ID, a description and at least one measurable acceptance criterion.

## Example prompt (authored template, not an actual session transcript)

Implement validate_requirements using only the Python standard library. Goal: Check that every requirement has a unique ID, a description and at least one measurable acceptance criterion. Include normal, boundary and invalid-input tests. Explain assumptions and limitations. Do not invent execution results.

## Implementation and decision

See [`validate_requirements`](../src/case_studies.py). Keep business logic independent of UI and external services so fixtures are reproducible. Inputs are synthetic.

## Reproduce

From the repository root:

```python
from src.case_studies import validate_requirements
print(validate_requirements([{"id": "R1", "description": "Export a report", "criteria": ["CSV contains a header"]}]))
```

Run `python -m unittest tests.test_case_studies -v` to validate the cases. Record actual results separately.

## Limitations

Structural validation cannot establish whether a criterion is actually measurable or useful.
