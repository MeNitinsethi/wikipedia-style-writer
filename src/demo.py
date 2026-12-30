"""Demo: generate one article and show its stats."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wiki_writer import article_stats, generate_article, known_entities  # noqa: E402

if __name__ == "__main__":
    entity = " ".join(sys.argv[1:]) or "Ada Lovelace"
    print("Known entities:", ", ".join(known_entities()))
    print()
    print(generate_article(entity))
    print("Stats:", article_stats(entity))
