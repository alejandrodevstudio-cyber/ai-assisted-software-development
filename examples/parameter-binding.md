# Bound SQL parameters

Category: Security

## Before

```python
# Avoid constructing SQL by concatenating user input.
# Use a bound parameter instead.
```

## Review

User-controlled values must remain separate from SQL syntax. Bind the name using a placeholder.

## After

```python
def find_customer(connection, name):
    """Look up a customer using a bound SQL parameter."""
    return connection.execute('SELECT name FROM customers WHERE name = ?', (name,)).fetchall()
```

## Verification

Names containing quotes are handled as literal values.

See `tests/test_quality_lab.py`. These are constructed examples, not transcripts of real agent sessions.
