# MRBS Manual

[Read the manual](https://docs.mrbs.onl/) · [Report a documentation issue](https://github.com/dborgards/mrbs-docs/issues)

This community-maintained manual covers **Meeting Room Booking System
(MRBS) 1.14.2**. It explains how to install MRBS, make bookings, manage
rooms and users, configure authentication, and run and upgrade a site.
The [MRBS project](https://github.com/meeting-room-booking-system/mrbs-code)
maintains the application and its release documentation.

The manual offers 32 languages. English is the reference language and
provides a fallback for untranslated pages, including the architecture chapters.
The homepage uses your browser's language preferences until you choose a
language. The theme can follow the system or stay light or dark.

## Preview and check the manual

Use Python 3.13 to match the GitHub Actions build. The repository records
this version in [.python-version](.python-version). If your Python installation
does not read that file, check that `python3 --version` reports 3.13.x
before creating the virtual environment.

From the repository root, install the build dependencies and start MkDocs.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-docs.txt
mkdocs serve
```

Open [the local preview](http://127.0.0.1:8000/). After stopping the server,
run `mkdocs build --strict` to validate the manual and generate `site/`.
No MRBS application checkout or database is needed.

GitHub Actions runs the strict build for pull requests and pushes to `main`.
Download the `mrbs-manual` artifact to inspect the generated site. Publishing
to [docs.mrbs.onl](https://docs.mrbs.onl/) is a separate manual step.

## Contribute

- Follow the [writing and translation guide](docs/contributing/documentation.md).
- Edit pages in [docs/](docs/). Keep code, configuration names and warnings
  consistent across translations.
- Review the [translation helper instructions](tools/manual-translation/README.md)
  before using the optional tool. It sends English text to a public translation
  service and creates local commits.
- Send changes to `main` in this repository. For software bugs, use the
  [MRBS issue tracker](https://github.com/meeting-room-booking-system/mrbs-code/issues).

## History and license

The first 134 commits preserve the manual's history from
[`dborgards/mrbs-code` on `docs/manual`](https://github.com/dborgards/mrbs-code/tree/e765f892bfa2e42ad0a56ef3f5988b677130751a)
through the merge of [PR #3](https://github.com/dborgards/mrbs-code/pull/3).
Extracting the manual changed the Git commit IDs. The
[commit map](history/commit-map.tsv) pairs each original ID with its
counterpart here.

The manual is distributed under [CC BY-SA 4.0](LICENSE-DOCS.md).
The license file also explains how software excerpts and third-party material
are covered.
