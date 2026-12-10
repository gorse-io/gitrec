import os
import unittest
from unittest.mock import Mock, patch

with patch.dict(os.environ, {"OPENAI_API_KEY": "unused"}):
    from utils import get_repo_info


class ItemLabelsTest(unittest.TestCase):
    def test_repository_counts_are_included_alongside_existing_labels(self):
        github = Mock()
        repo = github.get_repo.return_value
        repo.archived = False
        repo.description = "Example repository"
        repo.get_languages.return_value = {}
        repo.get_topics.return_value = ["example"]
        for stars, forks in [(123, 17), (100, 0)]:
            with self.subTest(stars=stars, forks=forks):
                repo.stargazers_count = stars
                repo.forks_count = forks
                with patch("utils.isai", return_value=False), patch("utils.embedding", return_value=[0.5]):
                    item = get_repo_info(github, "example/repo")
                assert item is not None
                labels = item["Labels"]
                self.assertEqual(labels["stars"], stars)
                self.assertEqual(labels["forks"], forks)
                self.assertEqual(labels["topics"], ["example"])
                self.assertEqual(labels["embedding"], [0.5])
