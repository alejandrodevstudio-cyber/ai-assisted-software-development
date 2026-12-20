import unittest
from src.prompt_engine import load_catalog, search_prompts, build_prompt


class TestPromptEngine(unittest.TestCase):
    def setUp(self):
        self.catalog = load_catalog()
        self.entry = self.catalog[0]

    def test_count(self):
        self.assertEqual(len(self.catalog), 60)

    def test_unique_ids(self):
        self.assertEqual(len({p['id'] for p in self.catalog}), 60)

    def test_categories(self):
        self.assertEqual(len({p['category'] for p in self.catalog}), 12)

    def test_required_fields(self):
        for p in self.catalog:
            self.assertTrue(all(isinstance(p[k], str) and p[k].strip() for k in ('id','category','title','instruction')))

    def test_all(self):
        self.assertEqual(search_prompts(self.catalog), self.catalog)

    def test_category(self):
        self.assertEqual(len(search_prompts(self.catalog, category='testing')), 5)

    def test_unknown_category(self):
        self.assertEqual(search_prompts(self.catalog, category='unknown'), [])

    def test_case_insensitive(self):
        self.assertEqual(search_prompts(self.catalog, 'DEFINE SCOPE'), [self.entry])

    def test_trimmed_query(self):
        self.assertEqual(search_prompts(self.catalog, '  define scope  '), [self.entry])

    def test_no_match(self):
        self.assertEqual(search_prompts(self.catalog, 'xyzxyz'), [])

    def test_combined_filter(self):
        self.assertEqual(search_prompts(self.catalog, 'define scope', 'testing'), [])

    def test_goal_required(self):
        with self.assertRaises(ValueError):
            build_prompt(self.entry, '  ')

    def test_goal_trimmed(self):
        self.assertIn('GOAL\nBuild a CLI', build_prompt(self.entry, ' Build a CLI '))

    def test_context(self):
        self.assertIn('sample.py', build_prompt(self.entry, 'Fix bug', 'sample.py'))

    def test_constraints(self):
        self.assertIn('No dependencies', build_prompt(self.entry, 'Build', constraints='No dependencies'))

    def test_default_context(self):
        self.assertIn('Not provided', build_prompt(self.entry, 'Build'))

    def test_verification(self):
        self.assertIn('executed tests from proposed tests', build_prompt(self.entry, 'Build'))

    def test_empty_catalog(self):
        self.assertEqual(search_prompts([]), [])
