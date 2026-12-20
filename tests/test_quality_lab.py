import json
import sqlite3
import unittest
from decimal import Decimal, InvalidOperation
from pathlib import Path
from src.quality_lab import (average, append_item, total_price, active_names,
                             find_customer, redact_assignments)


class TestQualityLab(unittest.TestCase):
    def test_average_normal(self):
        self.assertEqual(average([2, 4]), 3)
    def test_average_empty(self):
        self.assertIsNone(average([]))
    def test_average_zero(self):
        self.assertEqual(average([0]), 0)
    def test_append_independent(self):
        self.assertEqual(append_item('a'), ['a'])
        self.assertEqual(append_item('b'), ['b'])
    def test_append_preserves_input(self):
        original = [1]
        self.assertEqual(append_item(2, original), [1, 2])
        self.assertEqual(original, [1])
    def test_append_empty(self):
        self.assertEqual(append_item(0, []), [0])
    def test_decimal_precision(self):
        self.assertEqual(total_price(['0.1', '0.2']), Decimal('0.3'))
    def test_decimal_empty(self):
        self.assertEqual(total_price([]), Decimal('0'))
    def test_decimal_nonfinite(self):
        for value in ('NaN', 'Infinity', '-Infinity'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                total_price([value])
    def test_decimal_invalid(self):
        with self.assertRaises(InvalidOperation):
            total_price(['not a number'])
    def test_active_names(self):
        self.assertEqual(active_names([{'name':'A','active':True}, {'name':'B','active':False}]), ['A'])
    def test_active_missing(self):
        self.assertEqual(active_names([{'name':'A'}]), [])
    def test_active_explicit(self):
        self.assertEqual(active_names([{'name':'A','active':1}]), [])
    def test_active_input_unchanged(self):
        records = [{'name':'A','active':True}]
        active_names(records)
        self.assertEqual(records, [{'name':'A','active':True}])
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.execute('CREATE TABLE customers (name TEXT)')
        self.db.executemany('INSERT INTO customers VALUES (?)', [('Alice',), ("O'Brien",)])
    def test_sql_match(self):
        self.assertEqual(find_customer(self.db, 'Alice'), [('Alice',)])
    def test_sql_quote(self):
        self.assertEqual(find_customer(self.db, "O'Brien"), [("O'Brien",)])
    def test_sql_missing(self):
        self.assertEqual(find_customer(self.db, 'Unknown'), [])
    def test_redact_simple(self):
        self.assertEqual(redact_assignments('token = EXAMPLE'), 'token = [REDACTED]')
    def test_redact_multiline(self):
        self.assertEqual(redact_assignments('name = demo\nAPI_KEY: EXAMPLE'), 'name = demo\nAPI_KEY: [REDACTED]')
    def test_redact_unrelated(self):
        self.assertEqual(redact_assignments('name = demo'), 'name = demo')
    def test_catalogue(self):
        root = Path(__file__).resolve().parents[1]
        data = json.loads((root/'examples/quality_catalogue.json').read_text(encoding='utf-8'))
        self.assertEqual(len(data), 6)
        self.assertEqual(len({entry['id'] for entry in data}), 6)
        for entry in data:
            self.assertTrue((root/'examples'/f"{entry['id']}.md").is_file())
