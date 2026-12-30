"""Wikipedia-Style Writer: entity -> neutral article with infobox + citations.

Original code. Facts come only from the local corpus below; unknown
entities raise instead of being invented. Stdlib only.
"""
from __future__ import annotations

import re

# Each fact is (sentence, source label). Sources are local corpus labels.
FACTS = {
    "Ada Lovelace": {
        "summary": "Ada Lovelace was an English mathematician and writer, "
                   "known for her work on Charles Babbage's Analytical Engine.",
        "infobox": {"Born": "10 December 1815, London", "Died": "27 November 1852",
                    "Occupation": "Mathematician, writer",
                    "Known for": "First published computer algorithm"},
        "sections": {
            "Life": [
                ("She was the daughter of the poet Lord Byron.", "Local corpus: biographies"),
                ("She studied mathematics with Augustus De Morgan.", "Local corpus: biographies"),
            ],
            "Work": [
                ("Her notes on the Analytical Engine include an algorithm for "
                 "computing Bernoulli numbers.", "Local corpus: computing history"),
                ("She described how the engine could manipulate symbols beyond "
                 "pure calculation.", "Local corpus: computing history"),
            ],
            "Legacy": [
                ("The programming language Ada is named after her.", "Local corpus: computing history"),
            ],
        },
    },
    "Alan Turing": {
        "summary": "Alan Turing was an English mathematician and computer "
                   "scientist who formalised computation with the Turing machine.",
        "infobox": {"Born": "23 June 1912, London", "Died": "7 June 1954",
                    "Occupation": "Mathematician, computer scientist",
                    "Known for": "Turing machine, codebreaking"},
        "sections": {
            "Life": [
                ("He studied mathematics at King's College, Cambridge.", "Local corpus: biographies"),
            ],
            "Work": [
                ("His 1936 paper introduced the concept of a universal computing "
                 "machine.", "Local corpus: computing history"),
                ("At Bletchley Park he contributed to breaking Enigma ciphers.",
                 "Local corpus: computing history"),
            ],
            "Legacy": [
                ("The Turing Award, computing's highest honour, bears his name.",
                 "Local corpus: computing history"),
            ],
        },
    },
    "Photosynthesis": {
        "summary": "Photosynthesis is the process by which green plants convert "
                   "light, water and carbon dioxide into oxygen and glucose.",
        "infobox": {"Type": "Biochemical process", "Occurs in": "Chloroplasts",
                    "Inputs": "Light, water, carbon dioxide",
                    "Outputs": "Glucose, oxygen"},
        "sections": {
            "Process": [
                ("Light-dependent reactions split water and release oxygen.",
                 "Local corpus: biology notes"),
                ("The Calvin cycle fixes carbon into sugars.", "Local corpus: biology notes"),
            ],
            "Importance": [
                ("Photosynthesis maintains atmospheric oxygen and underpins most "
                 "food chains.", "Local corpus: biology notes"),
            ],
        },
    },
}

LOADED_WORDS = {
    "amazing", "incredible", "revolutionary", "best", "worst", "greatest",
    "terrible", "fantastic", "stupid", "brilliant", "perfect", "must-buy",
}


def known_entities() -> list[str]:
    return sorted(FACTS)


def _lookup(entity: str) -> dict:
    for name, data in FACTS.items():
        if name.lower() == entity.strip().lower():
            return data
    raise KeyError(f"Unknown entity {entity!r}. Known: {', '.join(known_entities())}")


def build_infobox(entity: str) -> str:
    """Markdown infobox table for the entity."""
    data = _lookup(entity)
    lines = [f"| {entity.strip().title()} | |", "|---|---|"]
    for key, value in data["infobox"].items():
        lines.append(f"| **{key}** | {value} |")
    return "\n".join(lines)


def neutral_tone_check(text: str) -> list[str]:
    """Return loaded/non-neutral words found in the text (sorted, unique)."""
    words = set(re.findall(r"[a-z-]+", text.lower()))
    return sorted(words & LOADED_WORDS)


def generate_article(entity: str) -> str:
    """Assemble the full article: summary, infobox, sections, references."""
    data = _lookup(entity)
    references: list[str] = []

    def cite(source: str) -> str:
        if source not in references:
            references.append(source)
        return f"[{references.index(source) + 1}]"

    parts = [f"# {entity.strip().title()}", "", data["summary"], "",
             build_infobox(entity), ""]
    for section, facts in data["sections"].items():
        parts.append(f"## {section}")
        for sentence, source in facts:
            parts.append(f"{sentence} {cite(source)}")
        parts.append("")
    parts.append("## References")
    for i, source in enumerate(references, start=1):
        parts.append(f"[{i}] {source}")
    article = "\n".join(parts) + "\n"
    flagged = neutral_tone_check(article)
    if flagged:
        article += f"\n<!-- Tone check flagged: {', '.join(flagged)} -->\n"
    return article


def article_stats(entity: str) -> dict:
    article = generate_article(entity)
    return {"words": len(article.split()),
            "sections": article.count("\n## "),
            "tone_flags": neutral_tone_check(article)}
