# Explicit filtering without mutation

Category: Refactoring

## Before

```python
def active_names(records):
    names = []
    for record in records:
        if record.get("active") is True:
            names.append(record["name"])
    return names
```

## Review

The loop is correct but can be expressed more directly. Preserve the explicit Boolean contract.

## After

```python
def active_names(records):
    """Return names of explicitly active records without modifying input."""
    return [record['name'] for record in records if record.get('active') is True]
```

## Verification

Equivalent output, original collection unchanged.

See `tests/test_quality_lab.py`. These are constructed examples, not transcripts of real agent sessions.
