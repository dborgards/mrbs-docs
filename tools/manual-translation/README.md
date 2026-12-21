# MRBS manual translation helper

`translate_manual.py` creates translated variants of the English MRBS manual.
It protects Markdown structure and technical values, updates the language
configuration in `mkdocs.yml`, validates the result, runs a strict MkDocs build,
and creates one Git commit per language.

The architecture documentation is intentionally excluded.

## Important behavior

- The English documentation text is sent to the public Google Translate
  endpoint configured in the script. Do not use the tool for confidential
  content.
- The endpoint is not a stable, supported translation API. Requests can fail or
  its output can change between runs.
- Each successfully processed language is committed automatically with a
  message such as `docs(i18n): add Czech manual`.
- The script never pushes commits.
- Generated website files remain in the ignored `site/` directory.
- Machine translations should be reviewed by native speakers before
  publication.

## Requirements

- Python 3.9 or newer
- Git
- Internet access
- The documentation dependencies installed in `.venv`
- A clean working tree for a normal translation run

From the repository root, prepare the documentation environment with:

```console
python3 -m venv .venv
.venv/bin/pip install -r requirements-docs.txt
```

The script locates the repository root automatically, so it can be invoked from
any working directory inside the checkout.

## Usage

Show the command-line help:

```console
python3 tools/manual-translation/translate_manual.py --help
```

Translate one language:

```console
python3 tools/manual-translation/translate_manual.py cs
```

Translate several languages in sequence:

```console
python3 tools/manual-translation/translate_manual.py da fi he
```

Translate every language configured in the script:

```console
python3 tools/manual-translation/translate_manual.py all
```

For each language, the script:

1. selects the 29 English Markdown pages outside `docs/architecture/`;
2. translates prose and navigation labels;
3. preserves front matter, Markdown structure, links, code fences, inline code,
   URLs, icons, and important technical names;
4. writes files using the `<name>.<locale>.md` convention;
5. updates the locale block in `mkdocs.yml` and keeps English first followed by
   the displayed native language names in alphabetical order;
6. applies the reviewed MRBS interface terminology from `MANUAL_TERMS` and
   targeted language corrections from `LANGUAGE_REFINEMENTS`;
7. compares structural and technical values with the English source, rejects
   longer untranslated English passages and detects duplicate language
   variants;
8. runs `.venv/bin/mkdocs build --strict`;
9. stages only `mkdocs.yml` and the files for that language; and
10. creates one local commit.

If a language fails validation or the build, no commit is created for that
language. Later languages in the same invocation are not processed.

## Recovery options

Replace files after an interrupted or failed attempt:

```console
python3 tools/manual-translation/translate_manual.py --replace cs
```

`--replace` permits a dirty working tree and overwrites the generated files and
locale configuration for the requested language. Unrelated files are not
staged, but local changes to the target language can be overwritten.

Resume only after all translated files and the `mkdocs.yml` locale block have
already been generated:

```console
python3 tools/manual-translation/translate_manual.py --resume cs
```

`--resume` skips network translation. It normalizes Markdown links, validates
the existing files, performs the strict build, and commits them.

Amend the current commit instead of creating a new one:

```console
python3 tools/manual-translation/translate_manual.py --resume --amend cs
```

Use `--amend` only when `HEAD` is the commit that should receive the selected
language changes.

## Supported language codes

```text
ca cs da el eu fi he hu id it ja ko ms nb nl pl pt pt-BR
ro ru sk sl sr-Latn-RS sv th tr zh-Hans zh-Hant
```

English, German, French, and Spanish are maintained separately and are not
translation targets in this helper.

## Maintaining the helper

Language metadata and translation-provider target codes are defined in
`LANGUAGES`. Navigation labels are defined in `NAV_LABELS`. Reviewed MRBS terms
and corrections for recurring machine-translation mistakes are defined in
`MANUAL_TERMS` and `LANGUAGE_REFINEMENTS`; keep them aligned with the
application strings in [the MRBS language files](https://github.com/meeting-room-booking-system/mrbs-code/tree/v1.14.0/web/lang).

European and Brazilian Portuguese deliberately use separate translation target
codes. Do not collapse them to the generic `pt` target: doing so can produce
identical Brazilian text for both variants.

The tool currently expects exactly 29 English non-architecture pages. If the
manual gains or loses an English page, update the expected count in
`base_pages()` after deciding whether that page should be translated.

When adding a language:

1. add its locale metadata to `LANGUAGES`;
2. provide a Material theme language alias when the locale needs one;
3. run the language by itself;
4. inspect the generated Markdown and website;
5. confirm language routing, search behavior, and text direction; and
6. arrange a native-speaker review.
