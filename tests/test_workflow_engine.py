import json
import unittest
from pathlib import Path
from src.workflow_engine import workflow_progress, search_workflows, render_template

ROOT = Path(__file__).resolve().parents[1]

class TestWorkflowEngine(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workflows = json.loads((ROOT / "workflows/catalog.json").read_text(encoding="utf-8"))
        cls.templates = json.loads((ROOT / "templates/catalog.json").read_text(encoding="utf-8"))
        cls.workflow = cls.workflows[0]

    def test_workflow_count(self):
        self.assertEqual(len(self.workflows), 10)
    def test_template_count(self):
        self.assertEqual(len(self.templates), 15)
    def test_workflow_ids(self):
        self.assertEqual(len({w["id"] for w in self.workflows}), 10)
    def test_template_ids(self):
        self.assertEqual(len({t["id"] for t in self.templates}), 15)
    def test_workflow_files(self):
        for w in self.workflows:
            self.assertTrue((ROOT / "workflows" / (w["id"] + ".md")).is_file())
    def test_template_files(self):
        for t in self.templates:
            self.assertTrue((ROOT / t["path"]).is_file())
    def test_workflow_steps(self):
        for w in self.workflows:
            self.assertEqual(len(w["steps"]), 4)
            self.assertTrue(all(s["instruction"] for s in w["steps"]))
    def test_evidence(self):
        self.assertTrue(all(w["evidence"] for w in self.workflows))
    def test_empty_progress(self):
        self.assertEqual(workflow_progress(self.workflow, []) ["completed"], 0)
    def test_partial_progress(self):
        self.assertEqual(len(workflow_progress(self.workflow, [2])["pending"]), 3)
    def test_pending_order(self):
        self.assertEqual(workflow_progress(self.workflow, [1])["pending"][0], "Define acceptance")
    def test_full_progress(self):
        self.assertTrue(workflow_progress(self.workflow, [1,2,3,4])["ready_for_review"])
    def test_duplicate_progress(self):
        self.assertEqual(workflow_progress(self.workflow, [1,1])["completed"], 1)
    def test_invalid_index(self):
        with self.assertRaises(ValueError):
            workflow_progress(self.workflow, [5])
    def test_invalid_boolean(self):
        with self.assertRaises(ValueError):
            workflow_progress(self.workflow, [True])
    def test_search_all(self):
        self.assertEqual(search_workflows(self.workflows), self.workflows)
    def test_search_case(self):
        self.assertEqual(search_workflows(self.workflows, "  DEBUGGING ")[0]["id"], "debugging")
    def test_search_missing(self):
        self.assertEqual(search_workflows(self.workflows, "zzzz"), [])
    def test_render_value(self):
        self.assertIn("Sample goal", render_template(self.templates[0], {"Goals and non-goals":"Sample goal"}))
    def test_render_missing(self):
        self.assertIn("[Not provided]", render_template(self.templates[0], {}))
    def test_render_order(self):
        result = render_template(self.templates[0], {})
        self.assertLess(result.index("Problem and target users"), result.index("Acceptance criteria"))
    def test_render_blank(self):
        self.assertIn("## Problem and target users\n\n[Not provided]", render_template(self.templates[0], {"Problem and target users":"  "}))
