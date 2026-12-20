# Empty sequence handling

Category: Debugging

## Before

```python
def average(values):
    return sum(values) / len(values)
```

## Review

An empty collection causes division by zero. Return None to represent no observation.

## After

```python
def average(values):
    """Return None for an empty sequence rather than divide by zero."""
    return sum(values) / len(values) if values else None
```

## Verification

None for empty input; arithmetic mean otherwise.

See `tests/test_quality_lab.py`. These are constructed examples, not transcripts of real agent sessions.
