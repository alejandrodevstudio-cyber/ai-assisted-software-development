# REST API Response Processor

## Problem and requirements

Normalize successful JSON responses containing a list of records with integer IDs and nonblank names; reject invalid responses.

## Example prompt (authored template, not an actual session transcript)

Implement process_response using only the Python standard library. Goal: Normalize successful JSON responses containing a list of records with integer IDs and nonblank names; reject invalid responses. Include normal, boundary and invalid-input tests. Explain assumptions and limitations. Do not invent execution results.

## Implementation and decision

See [`process_response`](../src/case_studies.py). Keep business logic independent of UI and external services so fixtures are reproducible. Inputs are synthetic.

## Reproduce

From the repository root:

```python
from src.case_studies import process_response
print(process_response(200, {"items": [{"id": 1, "name": " Demo "}]}))
```

Run `python -m unittest tests.test_case_studies -v` to validate the cases. Record actual results separately.

## Limitations

Uses local fixtures only; no HTTP calls, retries or authentication.
