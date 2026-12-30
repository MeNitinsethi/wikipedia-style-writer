# Wikipedia-Style Writer

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MeNitinsethi/wikipedia-style-writer/blob/main/notebook.ipynb)

Entity in, neutral encyclopaedia-style article out — infobox, sections and citations from a local facts corpus.

## The story, in plain words

Wikipedia articles feel effortless to read because they follow a strict recipe: a one-paragraph summary, an infobox of key facts, headed sections, and a citation behind every claim, all in a calm neutral tone. This project rebuilds that recipe as code, generating articles only from a small local facts corpus you control.

## Why this is used

The same recipe powers product pages, internal wikis, glossaries and onboarding docs. Generating the skeleton automatically keeps structure consistent, while the neutral-tone checker stops marketing language sneaking into reference material.

## Where else this pattern is usable

Company knowledge bases, product/entity pages, course glossaries, museum and catalogue entries, and first drafts for any wiki-style documentation.

## How Nitin can explain he worked on it

> "I modelled an article as data: an infobox dictionary, section facts with sources, and a tone linter that flags loaded words. The generator assembles markdown with numbered citations, so structure and neutrality are enforced by code, not by hoping a writer remembers the style guide."

## Architecture

Entity -> look up facts corpus -> build infobox table -> group facts into sections -> attach [n] citations -> neutral-tone check (loaded-word list) -> markdown article. Unknown entities fail loudly instead of inventing facts.

```text
src/wiki_writer.py   core logic (original code, stdlib + numpy only)
src/demo.py            runnable demo, offline, no paid APIs
tests/                 unittest suite (run it below)
notebook.ipynb         guided walkthrough with numbers and charts
```

## Run it

```bash
pip install -r requirements.txt
python src/demo.py
python -m unittest discover -s tests -v
```

Everything runs offline. There are no API keys, no network calls and no
paid services. Open `notebook.ipynb` for the explained walkthrough.

## Inspiration credit

Inspired by the project list in the Instagram series **'30 AI Projects'**
by **@jaggs.hq**, credited here as a reference for the idea only. All code,
text and data in this repository are original and written from scratch;
no third-party code was copied.
