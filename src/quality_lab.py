"""Small, deterministic examples of review-driven improvements."""
from decimal import Decimal, InvalidOperation
import re


def average(values):
    """Return None for an empty sequence rather than divide by zero."""
    return sum(values) / len(values) if values else None


def append_item(item, items=None):
    """Return a new list; do not mutate a caller's collection."""
    return [*(items if items is not None else []), item]


def total_price(amounts):
    """Sum finite decimal amounts supplied as strings or Decimal values."""
    total = Decimal('0')
    for amount in amounts:
        value = Decimal(str(amount))
        if not value.is_finite():
            raise ValueError('Amount must be finite')
        total += value
    return total


def active_names(records):
    """Return names of explicitly active records without modifying input."""
    return [record['name'] for record in records if record.get('active') is True]


def find_customer(connection, name):
    """Look up a customer using a bound SQL parameter."""
    return connection.execute('SELECT name FROM customers WHERE name = ?', (name,)).fetchall()


def redact_assignments(text):
    """Mask values on simple credential-like assignment lines only.

    This is not a comprehensive secret scanner.
    """
    pattern = r'(?im)^(\s*(?:api[_-]?key|password|token|secret)\s*[:=]\s*).+$'
    return re.sub(pattern, lambda match: match.group(1) + '[REDACTED]', text)
