# Redact simple assignments before sharing

Category: Security

## Before

```python
# Before: sharing raw configuration text.
# Never paste actual credentials into an AI tool.
```

## Review

Mask simple credential assignments before sharing synthetic context. Review output manually because this pattern is incomplete.

## After

```python
def redact_assignments(text):
    """Mask values on simple credential-like assignment lines only.

    This is not a comprehensive secret scanner.
    """
    pattern = r'(?im)^(\s*(?:api[_-]?key|password|token|secret)\s*[:=]\s*).+$'
    return re.sub(pattern, lambda match: match.group(1) + '[REDACTED]', text)
```

## Verification

Recognised assignment values masked; unrelated lines preserved.

See `tests/test_quality_lab.py`. These are constructed examples, not transcripts of real agent sessions.
