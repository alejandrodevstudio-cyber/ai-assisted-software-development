import json
import unittest
from decimal import Decimal
from pathlib import Path
from src.case_studies import validate_requirements, process_response, triage, cart_total, release_readiness


class TestCaseStudies(unittest.TestCase):
    def test_requirements_valid(self):
        self.assertEqual(validate_requirements([dict(id="R1",description="Export",criteria=["Header present"])]), [])
    def test_requirements_empty(self):
        self.assertTrue(validate_requirements([]))
    def test_requirements_duplicate(self):
        r=dict(id="R1",description="Export",criteria=["Header present"])
        self.assertIn("Row 2: duplicate ID",validate_requirements([r,r]))
    def test_requirements_missing_fields(self):
        self.assertEqual(len(validate_requirements([{}])),3)
    def test_requirements_blank_criteria(self):
        self.assertTrue(validate_requirements([dict(id="R1",description="Export",criteria=[" "])]))
    def test_response_normalized(self):
        self.assertEqual(process_response(200,{"items":[{"id":1,"name":" A "}]}),[{"id":1,"name":"A"}])
    def test_response_empty(self):
        self.assertEqual(process_response(200,{"items":[]}),[])
    def test_response_status(self):
        with self.assertRaises(ValueError): process_response(503,{"items":[]})
    def test_response_schema(self):
        with self.assertRaises(ValueError): process_response(200,{})
    def test_response_duplicate(self):
        with self.assertRaises(ValueError): process_response(200,{"items":[{"id":1,"name":"A"}]*2})
    def test_response_boolean_id(self):
        with self.assertRaises(ValueError): process_response(200,{"items":[{"id":True,"name":"A"}]})
    def test_triage_priority(self):
        self.assertEqual(triage([dict(severity="low",reproducible=True),dict(severity="high",reproducible=False)])[0]["severity"],"high")
    def test_triage_stable(self):
        rows=[dict(id=i,severity="low",reproducible=True) for i in (2,1)]
        self.assertEqual([r["id"] for r in triage(rows)],[2,1])
    def test_triage_no_mutation(self):
        rows=[dict(severity="low",reproducible=True)]
        triage(rows)
        self.assertNotIn("priority",rows[0])
    def test_triage_invalid(self):
        with self.assertRaises(ValueError): triage([dict(severity="unknown",reproducible=True)])
    def test_triage_empty(self):
        self.assertEqual(triage([]),[])
    def test_cart_decimal(self):
        self.assertEqual(cart_total([("0.10",3)]),Decimal("0.30"))
    def test_cart_discount(self):
        self.assertEqual(cart_total([("19.99",2)],10),Decimal("35.98"))
    def test_cart_empty(self):
        self.assertEqual(cart_total([]),Decimal("0.00"))
    def test_cart_full_discount(self):
        self.assertEqual(cart_total([("10",1)],100),Decimal("0.00"))
    def test_cart_invalid_discount(self):
        with self.assertRaises(ValueError): cart_total([],101)
    def test_cart_invalid_quantity(self):
        with self.assertRaises(ValueError): cart_total([("10",-1)])
    def test_cart_nonfinite(self):
        with self.assertRaises(ValueError): cart_total([("NaN",1)])
    def test_release_ready(self):
        checks={k:dict(passed=True,evidence="fixture") for k in ("tests","review","privacy")}
        self.assertTrue(release_readiness(checks,True)["ready"])
    def test_release_missing(self):
        self.assertEqual(release_readiness({})["pending"],["tests","review","privacy","human approval"])
    def test_release_blank_evidence(self):
        self.assertIn("tests",release_readiness({"tests":dict(passed=True,evidence=" ")},True)["pending"])
    def test_release_truthy_not_boolean(self):
        self.assertIn("tests",release_readiness({"tests":dict(passed=1,evidence="fixture")},True)["pending"])
    def test_release_approval(self):
        checks={k:dict(passed=True,evidence="fixture") for k in ("tests","review","privacy")}
        self.assertEqual(release_readiness(checks)["pending"],["human approval"])
    def test_catalogue(self):
        root=Path(__file__).resolve().parents[1]
        entries=json.loads((root/'case-studies/catalogue.json').read_text(encoding='utf-8'))
        self.assertEqual(len({entry['id'] for entry in entries}),5)
        for entry in entries:
            self.assertTrue((root/entry['document']).is_file())
