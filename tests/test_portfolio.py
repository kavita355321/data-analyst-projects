"""Tests for the public project catalogue."""

import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.validate_portfolio import load_projects, validate_projects  # noqa: E402


class PortfolioCatalogueTests(unittest.TestCase):
    def setUp(self) -> None:
        self.projects = load_projects()

    def test_live_catalogue_is_valid(self) -> None:
        validate_projects(self.projects)

    def test_catalogue_contains_only_unique_projects(self) -> None:
        slugs = [project["slug"] for project in self.projects]
        urls = [project["repository_url"] for project in self.projects]
        self.assertEqual(len(slugs), len(set(slugs)))
        self.assertEqual(len(urls), len(set(urls)))

    def test_every_project_has_a_question_and_tools(self) -> None:
        for project in self.projects:
            with self.subTest(project=project["slug"]):
                self.assertTrue(project["question"].strip())
                self.assertGreaterEqual(len(project["tools"]), 2)


if __name__ == "__main__":
    unittest.main()
