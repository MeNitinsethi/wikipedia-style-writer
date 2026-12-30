import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from wiki_writer import (  # noqa: E402
    article_stats, build_infobox, generate_article, known_entities,
    neutral_tone_check,
)


class TestWikiWriter(unittest.TestCase):
    def test_known_entities_listed(self):
        self.assertIn("Ada Lovelace", known_entities())

    def test_article_has_infobox_sections_references(self):
        article = generate_article("Ada Lovelace")
        self.assertIn("| **Born** |", article)
        self.assertIn("## Work", article)
        self.assertIn("## References", article)
        self.assertIn("[1]", article)

    def test_lookup_is_case_insensitive(self):
        self.assertIn("# Ada Lovelace", generate_article("ada lovelace"))

    def test_unknown_entity_raises(self):
        with self.assertRaises(KeyError):
            generate_article("Nobody Real")

    def test_infobox_contains_fields(self):
        self.assertIn("Known for", build_infobox("Alan Turing"))

    def test_tone_check_flags_loaded_words(self):
        self.assertEqual(neutral_tone_check("This amazing, perfect tool"),
                         ["amazing", "perfect"])

    def test_generated_article_is_neutral(self):
        for entity in known_entities():
            self.assertEqual(article_stats(entity)["tone_flags"], [])

    def test_stats_shape(self):
        stats = article_stats("Photosynthesis")
        self.assertGreater(stats["words"], 40)
        self.assertGreaterEqual(stats["sections"], 3)


if __name__ == "__main__":
    unittest.main()
