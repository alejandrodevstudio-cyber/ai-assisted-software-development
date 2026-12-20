# Shared mutable defaults

Category: Debugging

## Before

```python
def append_item(item, items=[]):
    items.append(item)
    return items
```

## Review

The default list is shared across calls. Create a fresh list and avoid mutating caller data.

## After

```python
def append_item(item, items=None):
    """Return a new list; do not mutate a caller's collection."""
    return [*(items if items is not None else []), item]
```

## Verification

Independent calls and unchanged caller list.

See `tests/test_quality_lab.py`. These are constructed examples, not transcripts of real agent sessions.
