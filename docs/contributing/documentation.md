# Improve this manual

The manual is maintained as Markdown in the `docs/` directory and built with
MkDocs.

## Local preview

Create a virtual environment and install the documentation dependencies:

```console
python3 -m venv .venv
. .venv/bin/activate
pip install --requirement requirements-docs.txt
mkdocs serve
```

Open the local address printed by MkDocs. The preview rebuilds when a source
file changes.

## Validate the site

Before opening a pull request:

```console
mkdocs build --strict
```

The strict build reports missing navigation entries, invalid links detected by
MkDocs, and configuration warnings.

## Writing principles

- Write for a specific task and audience.
- State the MRBS version when behavior is release-specific.
- Prefer tested examples over exhaustive lists.
- Never include real credentials or private booking data.
- Link related tasks instead of duplicating large sections.
- Update all available translations when practical.

## Translations

English is the reference text. German, French, and Spanish pages use the same
relative path with a locale suffix:

```text
installation.md
installation.de.md
installation.fr.md
installation.es.md
```

When a translation is missing, the site falls back to English. A translation
should preserve code, setting names, warnings, and links while using natural
terminology in the target language.

## Scope

This documentation tree targets MRBS 1.12.2. Changes describing a later release
must update the visible version scope or be developed in the documentation set
for that release.
