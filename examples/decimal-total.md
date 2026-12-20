# Decimal precision

Category: Debugging

## Before

```python
def total_price(amounts):
    return sum(float(a) for a in amounts)
```

## Review

Binary floating point can introduce rounding artifacts. Use Decimal from text and reject non-finite amounts.

## After

```python
def total_price(amounts):
    """Sum finite decimal amounts supplied as strings or Decimal values."""
    total = Decimal('0')
    for amount in amounts:
        value = Decimal(str(amount))
        if not value.is_finite():
            raise ValueError('Amount must be finite')
        total += value
    return total
```

## Verification

Exact decimal sum for ordinary decimal inputs; reject NaN and infinity.

See `tests/test_quality_lab.py`. These are constructed examples, not transcripts of real agent sessions.
