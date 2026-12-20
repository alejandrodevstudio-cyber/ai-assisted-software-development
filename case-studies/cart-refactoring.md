# Shopping Cart Refactoring

## Problem and requirements

Calculate a shopping cart total with decimal arithmetic and a percentage discount; round once to cents.

## Example prompt (authored template, not an actual session transcript)

Implement cart_total using only the Python standard library. Goal: Calculate a shopping cart total with decimal arithmetic and a percentage discount; round once to cents. Include normal, boundary and invalid-input tests. Explain assumptions and limitations. Do not invent execution results.

## Implementation and decision

See [`cart_total`](../src/case_studies.py). Keep business logic independent of UI and external services so fixtures are reproducible. Inputs are synthetic.

## Reproduce

From the repository root:

```python
from src.case_studies import cart_total
print(cart_total([("19.99", 2)], 10))
```

Run `python -m unittest tests.test_case_studies -v` to validate the cases. Record actual results separately.

## Limitations

Single currency, no tax, shipping, refunds or jurisdiction-specific rounding rules.
