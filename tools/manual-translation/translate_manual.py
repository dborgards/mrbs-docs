#!/usr/bin/env python3
from __future__ import annotations

import argparse
import collections
import concurrent.futures
import hashlib
import json
from pathlib import Path
import re
import subprocess
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request


def find_repo_root() -> Path:
    script_dir = Path(__file__).resolve().parent
    for candidate in (script_dir, *script_dir.parents):
        if (candidate / "mkdocs.yml").is_file() and (candidate / "docs").is_dir():
            return candidate
    raise RuntimeError(
        "Could not locate the repository root containing mkdocs.yml and docs/"
    )


REPO = find_repo_root()
DOCS = REPO / "docs"
MKDOCS = REPO / "mkdocs.yml"
ENDPOINT = "https://translate.googleapis.com/translate_a/single"

LANGUAGES = collections.OrderedDict([
    ("ca", {"name": "Català", "target": "ca", "english": "Catalan"}),
    ("cs", {"name": "Čeština", "target": "cs", "english": "Czech"}),
    ("da", {"name": "Dansk", "target": "da", "english": "Danish"}),
    ("el", {"name": "Ελληνικά", "target": "el", "english": "Greek"}),
    ("eu", {"name": "Euskara", "target": "eu", "english": "Basque"}),
    ("fi", {"name": "Suomi", "target": "fi", "english": "Finnish"}),
    ("he", {"name": "עברית", "target": "he", "english": "Hebrew"}),
    ("hu", {"name": "Magyar", "target": "hu", "english": "Hungarian"}),
    ("id", {"name": "Bahasa Indonesia", "target": "id", "english": "Indonesian"}),
    ("it", {"name": "Italiano", "target": "it", "english": "Italian"}),
    ("ja", {"name": "日本語", "target": "ja", "english": "Japanese"}),
    ("ko", {"name": "한국어", "target": "ko", "english": "Korean"}),
    ("ms", {"name": "Bahasa Melayu", "target": "ms", "english": "Malay"}),
    ("nb", {"name": "Norsk bokmål", "target": "no", "english": "Norwegian Bokmål"}),
    ("nl", {"name": "Nederlands", "target": "nl", "english": "Dutch"}),
    ("pl", {"name": "Polski", "target": "pl", "english": "Polish"}),
    ("pt", {"name": "Português", "target": "pt-PT", "english": "Portuguese"}),
    ("pt-BR", {
        "name": "Português do Brasil",
        "target": "pt-BR",
        "english": "Brazilian Portuguese",
        "theme": "pt-BR",
    }),
    ("ro", {"name": "Română", "target": "ro", "english": "Romanian"}),
    ("ru", {"name": "Русский", "target": "ru", "english": "Russian"}),
    ("sk", {"name": "Slovenčina", "target": "sk", "english": "Slovak"}),
    ("sl", {"name": "Slovenščina", "target": "sl", "english": "Slovenian"}),
    ("sr-Latn-RS", {
        "name": "Srpski (latinica)",
        "target": "sr",
        "english": "Serbian Latin",
        "theme": "sh",
        "transliterate_serbian": True,
    }),
    ("sv", {"name": "Svenska", "target": "sv", "english": "Swedish"}),
    ("th", {"name": "ไทย", "target": "th", "english": "Thai"}),
    ("tr", {"name": "Türkçe", "target": "tr", "english": "Turkish"}),
    ("zh-Hans", {
        "name": "简体中文",
        "target": "zh-CN",
        "english": "Simplified Chinese",
        "theme": "zh",
    }),
    ("zh-Hant", {
        "name": "繁體中文",
        "target": "zh-TW",
        "english": "Traditional Chinese",
        "theme": "zh-Hant",
    }),
])

NAV_LABELS = [
    "Home",
    "Getting started",
    "Requirements",
    "Installation",
    "First setup",
    "User guide",
    "Calendar and navigation",
    "Create and manage bookings",
    "Recurring bookings",
    "Search and reports",
    "Administrator guide",
    "Areas and rooms",
    "Users and permissions",
    "Configuration",
    "config.inc.php in depth",
    "Custom fields",
    "Text and translations",
    "Booking policies",
    "Email notifications",
    "Authentication",
    "Choose a method",
    "Database authentication",
    "LDAP authentication",
    "External identity providers",
    "Operations",
    "Security",
    "Upgrading",
    "Multisite",
    "Troubleshooting",
    "Reference",
    "Configuration reference",
    "Frequently asked questions",
    "Release notes",
    "Original documentation",
    "Architecture",
    "Overview",
    "Introduction and goals",
    "Architecture constraints",
    "Context and scope",
    "Solution strategy",
    "Building block view",
    "Runtime view",
    "Deployment view",
    "Cross-cutting concepts",
    "Architecture decisions",
    "Quality requirements",
    "Risks and technical debt",
    "Glossary",
    "Contributing",
    "Improve this manual",
]

STRUCTURAL_PATTERNS = [
    re.compile(
        r"(?m)^[ \t]*(?:#{1,6}[ \t]+|[-*+][ \t]+|\d+\.[ \t]+|>\s+|"
        r"!!!\s+[A-Za-z0-9_-]+|\?\?\?\s+[A-Za-z0-9_-]+|===\s*|---\s*$)"
    ),
    re.compile(r"(?m)^[ \t]+"),
    re.compile(r"(?m)^\s*(?:!!!|\?\?\?)\s+[A-Za-z0-9_-]+"),
    re.compile(r"(?m)^\s*===\s*"),
    re.compile(r"(?m)^\s*\|(?:\s*:?-+:?\s*\|)+\s*$"),
]

CONTEXTUAL_PATTERNS = [
    re.compile(r"https?://[^\s)>]+"),
    re.compile(r"<[^>\n]+>"),
    re.compile(r"\{[^}\n]+\}"),
    re.compile(r":[a-z0-9_-]+:", re.IGNORECASE),
    re.compile(r"\|"),
    re.compile(r"\*\*"),
    re.compile(
        r"(?<![A-Za-z])(?:MRBS|PHP|LDAP|SAML|MySQL|PostgreSQL|PDO|SMTP|TLS|"
        r"HTTPS|HTTP|SQLSTATE|IANA)(?![A-Za-z])"
    ),
]

FENCE_RE = re.compile(r"(?ms)^[ \t]*```[^\n]*\n.*?^[ \t]*```[ \t]*$")
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
LINK_TARGET_RE = re.compile(r"(?<=\]\()[^)]+(?=\))")
HEADING_RE = re.compile(r"(?m)^(#{1,6})\s+")
TECHNICAL_RE = re.compile(
    r"(?:MRBS|PHP|LDAP|SAML|MySQL|PostgreSQL|PDO|SMTP|TLS|"
    r"HTTPS|HTTP|SQLSTATE|IANA)"
)
ENGLISH_WORD_RE = re.compile(r"[A-Za-z][A-Za-z'-]*")
ENGLISH_STOPWORDS = {
    "a", "about", "after", "all", "also", "an", "and", "any", "are", "as",
    "at", "be", "been", "before", "between", "but", "by", "can", "could",
    "each", "for", "from", "has", "have", "how", "if", "in", "into", "is",
    "it", "its", "may", "must", "not", "of", "on", "only", "or", "other",
    "should", "than", "that", "the", "their", "them", "then", "there",
    "these", "they", "this", "those", "to", "was", "were", "what", "when",
    "where", "which", "while", "who", "will", "with", "without", "would",
    "you", "your",
}
LANGUAGE_FORBIDDEN_PATTERNS = {
    "it": [
        re.compile(r"(?m);\s+[EO]\s*$"),
    ],
    "pl": [
        re.compile(r"(?m);\s+I\s*$"),
    ],
}
PLACEHOLDER_RE = re.compile(r"__ZXQ_[A-Z]{10}__")
LOOSE_PLACEHOLDER_RE = re.compile(r"__ZXQ_[A-Z]{6,16}__")
SEGMENT_RE = re.compile(r"\s*__ZXQSEG_[A-Z]{10}__\s*")
PRIVATE_VALUES: dict[str, str] = {}

SERBIAN = str.maketrans({
    "А": "A", "Б": "B", "В": "V", "Г": "G", "Д": "D", "Ђ": "Đ",
    "Е": "E", "Ж": "Ž", "З": "Z", "И": "I", "Ј": "J", "К": "K",
    "Л": "L", "Љ": "Lj", "М": "M", "Н": "N", "Њ": "Nj", "О": "O",
    "П": "P", "Р": "R", "С": "S", "Т": "T", "Ћ": "Ć", "У": "U",
    "Ф": "F", "Х": "H", "Ц": "C", "Ч": "Č", "Џ": "Dž", "Ш": "Š",
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "ђ": "đ",
    "е": "e", "ж": "ž", "з": "z", "и": "i", "ј": "j", "к": "k",
    "л": "l", "љ": "lj", "м": "m", "н": "n", "њ": "nj", "о": "o",
    "п": "p", "р": "r", "с": "s", "т": "t", "ћ": "ć", "у": "u",
    "ф": "f", "х": "h", "ц": "c", "ч": "č", "џ": "dž", "ш": "š",
})


def run(args: list[str], *, capture: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(
        args,
        cwd=REPO,
        check=True,
        text=True,
        capture_output=capture,
    )


def token_code(index: int, value: str) -> str:
    digest = hashlib.sha256(f"{index}\0{value}".encode("utf-8")).digest()
    return "".join(chr(ord("A") + (byte % 26)) for byte in digest[:10])


def base_pages() -> list[Path]:
    pages = []
    for path in sorted(DOCS.rglob("*.md")):
        if "architecture" in path.parts:
            continue
        if "." in path.stem:
            continue
        pages.append(path)
    if len(pages) != 29:
        raise RuntimeError(f"Expected 29 English source pages, found {len(pages)}")
    return pages


def protect(text: str, *, protect_inline: bool = False) -> tuple[str, dict[str, str]]:
    values: dict[str, str] = {}

    def replace_link(match: re.Match[str]) -> str:
        token = f"__ZXQ_{token_code(len(values), match.group(0))}__"
        values[token] = match.group(0)
        return token

    def replace(match: re.Match[str]) -> str:
        token = f"__ZXQ_{token_code(len(values), match.group(0))}__"
        values[token] = match.group(0)
        return token

    for pattern in STRUCTURAL_PATTERNS:
        text = pattern.sub(replace, text)
    return text, values


def reset_private_markers() -> None:
    PRIVATE_VALUES.clear()


def private_marker(value: str) -> str:
    index = len(PRIVATE_VALUES)
    salt = 0
    while True:
        digest = hashlib.sha256(
            f"{index}\0{salt}\0{value}".encode("utf-8")
        ).digest()
        number = int.from_bytes(digest[:4], "big") % 1_000_000
        marker = f"⟦{number:06d}⟧"
        if marker not in PRIVATE_VALUES:
            break
        salt += 1
    PRIVATE_VALUES[marker] = value
    return marker


def mask_contextual(text: str, *, protect_inline: bool = False) -> str:
    def replace(match: re.Match[str]) -> str:
        return private_marker(match.group(0))

    text = re.sub(r"\[([^\]\n]+)\]\(([^)\n]+)\)", replace, text)
    patterns = ([INLINE_CODE_RE] if protect_inline else []) + CONTEXTUAL_PATTERNS
    for pattern in patterns:
        text = pattern.sub(replace, text)
    return text


def restore_private_markers(text: str) -> str:
    expected = {marker[1:-1]: value for marker, value in PRIVATE_VALUES.items()}
    for match in list(re.finditer(r"⟦\s*(\d{5,9})\s*⟧?", text)):
        actual = match.group(1)
        distances = sorted(
            (edit_distance(actual, number), number)
            for number in expected
        )
        if not distances or distances[0][0] > 2:
            continue
        if len(distances) > 1 and distances[0][0] == distances[1][0]:
            continue
        text = text.replace(match.group(0), expected[distances[0][1]], 1)
    for marker, value in PRIVATE_VALUES.items():
        number = marker[1:-1]
        text = re.sub(rf"⟦\s*{number}\s*⟧", lambda _: value, text)
    return text


def edit_distance(left: str, right: str) -> int:
    previous = list(range(len(right) + 1))
    for left_index, left_char in enumerate(left, 1):
        current = [left_index]
        for right_index, right_char in enumerate(right, 1):
            current.append(min(
                current[-1] + 1,
                previous[right_index] + 1,
                previous[right_index - 1] + (left_char != right_char),
            ))
        previous = current
    return previous[-1]


def repair_tokens(text: str, expected: list[str]) -> str:
    for actual in set(LOOSE_PLACEHOLDER_RE.findall(text)):
        if actual in expected:
            continue
        distances = sorted(
            (edit_distance(actual, candidate), candidate)
            for candidate in expected
        )
        if not distances or distances[0][0] > 2:
            continue
        if len(distances) > 1 and distances[0][0] == distances[1][0]:
            raise RuntimeError(f"Ambiguous damaged token {actual}")
        text = text.replace(actual, distances[0][1])
    return text


def restore(text: str, values: dict[str, str]) -> str:
    text = repair_tokens(text, list(values))
    remaining = dict(values)
    by_value: dict[str, list[str]] = collections.defaultdict(list)
    for token, value in values.items():
        if not PLACEHOLDER_RE.search(value):
            by_value[value].append(token)
    for value, tokens in by_value.items():
        if len(tokens) < 2:
            continue
        token_pattern = re.compile("|".join(re.escape(token) for token in tokens))
        matches = list(token_pattern.finditer(text))
        expected = len(tokens)
        if len(matches) < expected:
            raise RuntimeError(
                f"Translation dropped protected value {value!r}: "
                f"expected {expected}, found {len(matches)}"
            )
        seen = 0
        def replace_equivalent(match: re.Match[str]) -> str:
            nonlocal seen
            seen += 1
            return value if seen <= expected else ""
        text = token_pattern.sub(replace_equivalent, text)
        for token in tokens:
            remaining.pop(token, None)

    for token, value in reversed(remaining.items()):
        count = text.count(token)
        if count == 0:
            raise RuntimeError(f"Translation dropped protected token {token}")
        if count > 1:
            first, remainder = text.split(token, 1)
            text = first + token + remainder.replace(token, "")
        text = text.replace(token, value)
    leftovers = PLACEHOLDER_RE.findall(text)
    if leftovers:
        raise RuntimeError(f"Unrestored placeholders: {leftovers[:5]}")
    return text


def normalize_markdown(text: str) -> str:
    # Translation engines occasionally insert a space between a Markdown link
    # label and its target. Removing only that space restores the link without
    # changing translated prose.
    return re.sub(r"\]\s+\(", "](", text)


def restore_inline_code(source: str, translated: str) -> str:
    expected = collections.Counter(INLINE_CODE_RE.findall(source))
    parts = []
    cursor = 0
    for target_match in INLINE_CODE_RE.finditer(translated):
        parts.append(translated[cursor:target_match.start()])
        value = target_match.group(0)
        if expected[value]:
            parts.append(value)
            expected[value] -= 1
        else:
            parts.append(value[1:-1])
        cursor = target_match.end()
    parts.append(translated[cursor:])
    missing = +expected
    if missing:
        raise RuntimeError(f"Inline code values missing: {dict(missing)}")
    return "".join(parts)


def protected_pieces(
    text: str,
    *,
    protect_inline: bool = False,
) -> list[tuple[bool, str]]:
    protected, values = protect(
        mask_contextual(text, protect_inline=protect_inline),
        protect_inline=False,
    )
    resolved = dict(values)
    for token, value in reversed(values.items()):
        for nested_token, nested_value in values.items():
            value = value.replace(nested_token, nested_value)
        resolved[token] = value

    pieces: list[tuple[bool, str]] = []
    pattern = re.compile(f"({PLACEHOLDER_RE.pattern})")
    for part in pattern.split(protected):
        if not part:
            continue
        if PLACEHOLDER_RE.fullmatch(part):
            pieces.append((False, resolved[part]))
        else:
            match = re.fullmatch(r"(\s*)(.*?)(\s*)", part, re.DOTALL)
            if not match:
                pieces.append((False, part))
                continue
            leading, core, trailing = match.groups()
            if leading:
                pieces.append((False, leading))
            if core:
                fragments = (
                    re.split(r"(,\s*)", core)
                    if core.count("⟦") > 6
                    else [core]
                )
                for fragment in fragments:
                    if not fragment:
                        continue
                    if re.fullmatch(r",\s*", fragment):
                        pieces.append((False, fragment))
                        continue
                    has_words = bool(re.search(r"[A-Za-z]", fragment))
                    has_private = any(
                        marker in fragment for marker in PRIVATE_VALUES
                    )
                    if has_private and not has_words:
                        pieces.append(
                            (False, restore_private_markers(fragment))
                        )
                    else:
                        pieces.append((has_words, fragment))
            if trailing:
                pieces.append((False, trailing))
    return pieces


def split_document(
    text: str,
    *,
    protect_inline: bool = False,
) -> tuple[list[tuple[bool, str]], list[str]]:
    pieces: list[tuple[bool, str]] = []
    translations: list[str] = []
    cursor = 0
    if text.startswith("---\n"):
        frontmatter_end = text.find("\n---\n", 4)
        if frontmatter_end >= 0:
            frontmatter_end += len("\n---\n")
            pieces.append((False, text[:frontmatter_end]))
            cursor = frontmatter_end
    for match in FENCE_RE.finditer(text, cursor):
        if match.start() > cursor:
            pieces.extend(split_text(
                text[cursor:match.start()],
                translations,
                protect_inline=protect_inline,
            ))
        pieces.append((False, match.group(0)))
        cursor = match.end()
    if cursor < len(text):
        pieces.extend(split_text(
            text[cursor:],
            translations,
            protect_inline=protect_inline,
        ))
    return pieces, translations


def split_text(
    text: str,
    translations: list[str],
    *,
    protect_inline: bool = False,
) -> list[tuple[bool, str]]:
    result: list[tuple[bool, str]] = []
    for part in re.split(r"(\n[ \t]*\n(?:[ \t]*\n)*)", text):
        if not part:
            continue
        if not part.strip() or re.fullmatch(r"\s*</?div[^>]*>\s*", part):
            result.append((False, part))
            continue
        is_table = all(
            not line.strip() or line.lstrip().startswith("|")
            for line in part.splitlines()
        )
        chunks = re.split(r"(\n)", part) if is_table else [coalesce_markdown_block(part)]
        for chunk in chunks:
            if chunk == "\n":
                result.append((False, chunk))
                continue
            cells = re.split(r"(\|)", chunk) if is_table else [chunk]
            for cell in cells:
                if cell == "|":
                    result.append((False, cell))
                    continue
                for translatable, value in protected_pieces(
                    cell,
                    protect_inline=protect_inline,
                ):
                    if translatable:
                        index = len(translations)
                        translations.append(value)
                        result.append((True, str(index)))
                    else:
                        result.append((False, value))
    return result


def coalesce_markdown_block(text: str) -> str:
    lines = text.splitlines()
    if len(lines) < 2:
        return text
    stripped = [line.lstrip() for line in lines]
    if all(line.startswith("|") for line in stripped):
        return text

    structural = re.compile(
        r"^(?:#{1,6}\s+|[-*+]\s+|\d+\.\s+|!!!\s+|\?\?\?\s+|===\s+|"
        r"</?[A-Za-z]|---\s*$)"
    )
    groups: list[list[str]] = []
    current: list[str] = []
    for line, content in zip(lines, stripped):
        if structural.match(content):
            if current:
                groups.append(current)
            current = [line]
        else:
            if not current:
                current = [line]
            else:
                current.append(line)
    if current:
        groups.append(current)

    output = []
    for group in groups:
        first = group[0]
        indent = first[:len(first) - len(first.lstrip())]
        joined = first.strip()
        if len(group) > 1:
            joined += " " + " ".join(line.strip() for line in group[1:])
        output.append(indent + joined)
    return "\n".join(output)


def google_request(text: str, target: str) -> str:
    query = urllib.parse.urlencode({
        "client": "gtx",
        "sl": "en",
        "tl": target,
        "dt": "t",
        "q": text,
    })
    request = urllib.request.Request(
        f"{ENDPOINT}?{query}",
        headers={"User-Agent": "Mozilla/5.0 MRBS documentation build"},
    )
    last_error: Exception | None = None
    for attempt in range(7):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                data = json.load(response)
            return "".join(item[0] for item in data[0] if item and item[0])
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as exc:
            last_error = exc
            time.sleep(min(30, 2 ** attempt))
    raise RuntimeError(f"Translation request failed: {last_error}")


def make_batches(items: list[str], limit: int = 3400) -> list[tuple[list[int], str]]:
    batches: list[tuple[list[int], str]] = []
    indexes: list[int] = []
    texts: list[str] = []
    size = 0
    for index, text in enumerate(items):
        if len(text) > limit:
            raise RuntimeError(f"Translation unit {index} is too large ({len(text)} characters)")
        extra = len(text) + 24
        if texts and size + extra > limit:
            batches.append((indexes, join_batch(texts)))
            indexes, texts, size = [], [], 0
        indexes.append(index)
        texts.append(text)
        size += extra
    if texts:
        batches.append((indexes, join_batch(texts)))
    return batches


def join_batch(texts: list[str]) -> str:
    parts = []
    for index, text in enumerate(texts):
        if index:
            parts.append(f"\n__ZXQSEG_{token_code(index, texts[index - 1])}__\n")
        parts.append(text)
    return "".join(parts)


def translate_many(items: list[str], target: str) -> list[str]:
    batches = make_batches(items)
    output: list[str | None] = [None] * len(items)

    def translate_batch(batch: tuple[list[int], str]) -> tuple[list[int], list[str]]:
        indexes, text = batch
        translated = google_request(text, target)
        parts = SEGMENT_RE.split(translated)
        if len(parts) != len(indexes):
            parts = [google_request(items[index], target) for index in indexes]
        checked = []
        for index, part in zip(indexes, parts):
            expected_markers = collections.Counter(
                re.findall(r"⟦\s*(\d{6})\s*⟧", items[index])
            )
            for _ in range(5):
                actual_markers = collections.Counter(
                    re.findall(r"⟦\s*(\d{6})\s*⟧", part)
                )
                if actual_markers == expected_markers:
                    break
                part = google_request(items[index], target)
            actual_markers = collections.Counter(
                re.findall(r"⟦\s*(\d{6})\s*⟧", part)
            )
            if actual_markers != expected_markers:
                raise RuntimeError(
                    f"Translation dropped protected markers in unit {index}: "
                    f"expected {expected_markers}, found {actual_markers}"
                )
            checked.append(part)
        return indexes, checked

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
        futures = [executor.submit(translate_batch, batch) for batch in batches]
        for future in concurrent.futures.as_completed(futures):
            indexes, parts = future.result()
            for index, translated in zip(indexes, parts):
                output[index] = restore_private_markers(translated)

    if any(item is None for item in output):
        raise RuntimeError("Translation result is incomplete")
    return [item for item in output if item is not None]


def translate_documents(code: str, config: dict[str, object]) -> list[Path]:
    sources = base_pages()
    document_data = []
    all_units: list[str] = []
    for source in sources:
        pieces, units = split_document(
            source.read_text(encoding="utf-8"),
            protect_inline=True,
        )
        offset = len(all_units)
        all_units.extend(units)
        document_data.append((source, pieces, offset, len(units)))

    print(f"[{code}] translating {len(all_units)} document blocks", flush=True)
    translated = translate_many(all_units, str(config["target"]))
    rendered: list[tuple[Path, str]] = []
    for source, pieces, offset, count in document_data:
        local = translated[offset:offset + count]
        output_parts = []
        for translatable, value in pieces:
            output_parts.append(local[int(value)] if translatable else value)
        original = source.read_text(encoding="utf-8")
        try:
            result = restore_inline_code(
                original,
                normalize_markdown("".join(output_parts)),
            )
        except RuntimeError as exc:
            raise RuntimeError(f"{source.relative_to(REPO)}: {exc}") from exc
        if config.get("transliterate_serbian"):
            result = result.translate(SERBIAN)
        target_path = source.with_name(f"{source.stem}.{code}.md")
        rendered.append((target_path, result))
    rendered = translate_link_labels(rendered, config)
    written = []
    for target_path, result in rendered:
        target_path.write_text(result, encoding="utf-8")
        written.append(target_path)
    return written


def translate_link_labels(
    documents: list[tuple[Path, str]],
    config: dict[str, object],
) -> list[tuple[Path, str]]:
    link_re = re.compile(r"(?<!!)\[([^\]\n]+)\]\(([^)\n]+)\)")
    labels: list[str] = []
    for _, text in documents:
        labels.extend(match.group(1) for match in link_re.finditer(text))
    unique_labels = list(dict.fromkeys(labels))
    translated = translate_preserving_strings(
        unique_labels,
        str(config["target"]),
        protect_inline=True,
    )
    replacements = {}
    for source, target in zip(unique_labels, translated):
        target = target.strip()
        if config.get("transliterate_serbian"):
            target = target.translate(SERBIAN)
        replacements[source] = target

    result = []
    for path, text in documents:
        def replace(match: re.Match[str]) -> str:
            return f"[{replacements[match.group(1)]}]({match.group(2)})"
        result.append((path, link_re.sub(replace, text)))
    return result


def translate_preserving_strings(
    items: list[str],
    target: str,
    *,
    protect_inline: bool = False,
) -> list[str]:
    structures: list[list[tuple[bool, str]]] = []
    units: list[str] = []
    for item in items:
        structure: list[tuple[bool, str]] = []
        for translatable, value in protected_pieces(
            item,
            protect_inline=protect_inline,
        ):
            if translatable:
                index = len(units)
                units.append(value)
                structure.append((True, str(index)))
            else:
                structure.append((False, value))
        structures.append(structure)
    translated = translate_many(units, target)
    output = []
    for structure in structures:
        output.append("".join(
            translated[int(value)] if translatable else value
            for translatable, value in structure
        ))
    return output


def translate_navigation(config: dict[str, object]) -> dict[str, str]:
    translated = translate_preserving_strings(NAV_LABELS, str(config["target"]))
    result = {}
    for source, target in zip(NAV_LABELS, translated):
        target = target.strip()
        if config.get("transliterate_serbian"):
            target = target.translate(SERBIAN)
        result[source] = target
    return result


def add_language_config(
    code: str,
    config: dict[str, object],
    nav: dict[str, str],
) -> None:
    text = MKDOCS.read_text(encoding="utf-8")
    if re.search(rf"^\s+- locale: {re.escape(code)}\s*$", text, re.MULTILINE):
        raise RuntimeError(f"Locale {code} is already configured")
    lines = [
        f"        - locale: {code}",
        f"          name: {config['name']}",
        "          build: true",
    ]
    if config.get("theme"):
        lines.extend([
            "          theme:",
            f"            language: {config['theme']}",
        ])
    lines.append("          nav_translations:")
    for source in NAV_LABELS:
        key = json.dumps(source, ensure_ascii=False)
        value = json.dumps(nav[source], ensure_ascii=False)
        lines.append(f"            {key}: {value}")
    block = "\n".join(lines) + "\n"
    marker = "\nmarkdown_extensions:\n"
    if marker not in text:
        raise RuntimeError("Could not locate markdown_extensions in mkdocs.yml")
    MKDOCS.write_text(text.replace(marker, "\n" + block + marker, 1), encoding="utf-8")
    sort_language_config()


def language_sort_key(block: str) -> tuple[int, str]:
    locale_match = re.search(r"(?m)^        - locale: (.+)$", block)
    name_match = re.search(r"(?m)^          name: (.+)$", block)
    if not locale_match or not name_match:
        raise RuntimeError("Could not read locale metadata from mkdocs.yml")
    locale = locale_match.group(1).strip()
    name = name_match.group(1).strip()
    normalized = unicodedata.normalize("NFKD", name)
    comparable = "".join(
        char for char in normalized if not unicodedata.combining(char)
    ).casefold()
    return (0 if locale == "en" else 1, comparable)


def sort_language_config() -> None:
    text = MKDOCS.read_text(encoding="utf-8")
    marker = "      languages:\n"
    start = text.find(marker)
    if start < 0:
        raise RuntimeError("Could not locate i18n languages in mkdocs.yml")
    start += len(marker)
    end = text.find("\nmarkdown_extensions:\n", start)
    if end < 0:
        raise RuntimeError("Could not locate the end of i18n languages")
    section = text[start:end]
    starts = list(re.finditer(r"(?m)^        - locale: ", section))
    if not starts:
        raise RuntimeError("No i18n locale blocks found in mkdocs.yml")
    prefix = section[:starts[0].start()]
    blocks = [
        section[match.start():(
            starts[index + 1].start()
            if index + 1 < len(starts)
            else len(section)
        )]
        for index, match in enumerate(starts)
    ]
    ordered = "".join(sorted(blocks, key=language_sort_key))
    MKDOCS.write_text(
        text[:start] + prefix + ordered + text[end:],
        encoding="utf-8",
    )


def remove_language_config(code: str) -> None:
    text = MKDOCS.read_text(encoding="utf-8")
    start_match = re.search(
        rf"(?m)^        - locale: {re.escape(code)}\n",
        text,
    )
    if not start_match:
        return
    next_locale = re.search(r"(?m)^        - locale: ", text[start_match.end():])
    markdown = text.find("\nmarkdown_extensions:\n", start_match.end())
    if next_locale:
        end = start_match.end() + next_locale.start()
    elif markdown >= 0:
        end = markdown + 1
    else:
        raise RuntimeError(f"Could not find end of locale block for {code}")
    MKDOCS.write_text(text[:start_match.start()] + text[end:], encoding="utf-8")


def exact_items(pattern: re.Pattern[str], text: str) -> collections.Counter[str]:
    return collections.Counter(pattern.findall(text))


def prose_for_language_check(text: str) -> str:
    text = FENCE_RE.sub(" ", text)
    text = INLINE_CODE_RE.sub(" ", text)
    text = re.sub(r"!\[[^\]\n]*\]\([^)\n]+\)", " ", text)
    text = re.sub(r"\[([^\]\n]+)\]\([^)\n]+\)", r" \1 ", text)
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"<[^>\n]+>", " ", text)
    text = re.sub(r":[a-z0-9_-]+:", " ", text, flags=re.IGNORECASE)
    return re.sub(r"\s+", " ", text)


def untranslated_english_sequences(original: str, translated: str) -> list[str]:
    source_words = [
        word.lower()
        for word in ENGLISH_WORD_RE.findall(prose_for_language_check(original))
    ]
    target = f" {prose_for_language_check(translated).lower()} "
    matches = []
    for index in range(len(source_words) - 3):
        words = source_words[index:index + 4]
        if sum(word in ENGLISH_STOPWORDS for word in words) < 2:
            continue
        phrase = " ".join(words)
        if f" {phrase} " in target:
            matches.append(phrase)
    return list(dict.fromkeys(matches))


def validate_distinct_language(code: str, paths: list[Path]) -> None:
    translated = [path.read_text(encoding="utf-8") for path in paths]
    for other_code in LANGUAGES:
        if other_code == code:
            continue
        other_paths = [
            path.with_name(
                path.name.removesuffix(f".{code}.md") + f".{other_code}.md"
            )
            for path in paths
        ]
        if not all(path.is_file() for path in other_paths):
            continue
        other = [path.read_text(encoding="utf-8") for path in other_paths]
        if translated == other:
            raise RuntimeError(
                f"{code}: all translated pages are identical to {other_code}"
            )


def validate_language(code: str, paths: list[Path]) -> None:
    if len(paths) != 29:
        raise RuntimeError(f"{code}: expected 29 translated files, found {len(paths)}")
    for target in paths:
        source_name = target.name.removesuffix(f".{code}.md") + ".md"
        source = target.with_name(source_name)
        original = source.read_text(encoding="utf-8")
        translated = target.read_text(encoding="utf-8")
        checks = [
            ("code fences", exact_items(FENCE_RE, original), exact_items(FENCE_RE, translated)),
            ("inline code", exact_items(INLINE_CODE_RE, original), exact_items(INLINE_CODE_RE, translated)),
            ("link targets", exact_items(LINK_TARGET_RE, original), exact_items(LINK_TARGET_RE, translated)),
            ("heading levels", exact_items(HEADING_RE, original), exact_items(HEADING_RE, translated)),
            ("technical names", exact_items(TECHNICAL_RE, original), exact_items(TECHNICAL_RE, translated)),
        ]
        for label, expected, actual in checks:
            if expected != actual:
                raise RuntimeError(f"{target.relative_to(REPO)}: changed {label}")
        if "__ZXQ" in translated or "⟦" in translated:
            raise RuntimeError(f"{target.relative_to(REPO)}: placeholder remains")
        if original == translated:
            raise RuntimeError(f"{target.relative_to(REPO)}: content was not translated")
        untranslated = untranslated_english_sequences(original, translated)
        if untranslated:
            raise RuntimeError(
                f"{target.relative_to(REPO)}: untranslated English text "
                f"({untranslated[0]!r})"
            )
        for pattern in LANGUAGE_FORBIDDEN_PATTERNS.get(code, []):
            match = pattern.search(translated)
            if match:
                raise RuntimeError(
                    f"{target.relative_to(REPO)}: translation artifact "
                    f"{match.group(0)!r}"
                )
    validate_distinct_language(code, paths)


def commit_language(
    code: str,
    config: dict[str, object],
    paths: list[Path],
    *,
    amend: bool = False,
) -> None:
    run(["git", "add", "mkdocs.yml", *[str(path.relative_to(REPO)) for path in paths]])
    run(["git", "diff", "--cached", "--check"])
    if amend:
        run(["git", "commit", "--amend", "--no-edit"])
    else:
        run(["git", "commit", "-m", f"docs(i18n): add {config['english']} manual"])


def process(code: str, *, amend: bool = False) -> None:
    reset_private_markers()
    config = LANGUAGES[code]
    remove_language_config(code)
    paths = translate_documents(code, config)
    print(f"[{code}] translating navigation", flush=True)
    nav = translate_navigation(config)
    add_language_config(code, config, nav)
    validate_language(code, paths)
    print(f"[{code}] running strict build", flush=True)
    build = run([".venv/bin/mkdocs", "build", "--strict"], capture=True)
    if "WARNING" in build.stdout or "WARNING" in build.stderr:
        # Material's informational MkDocs 2 banner is emitted independently and
        # does not use the normal warning token. Any real warning is a failure.
        raise RuntimeError(f"{code}: build emitted a warning")
    commit_language(code, config, paths, amend=amend)
    print(f"[{code}] committed", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Translate the English MRBS manual, validate it, run a strict "
            "MkDocs build, and create one commit per language."
        ),
        epilog=(
            "Use 'all' instead of language codes to process every configured "
            "target language."
        ),
    )
    parser.add_argument(
        "--resume",
        action="store_true",
        help="validate, build, and commit already generated target files",
    )
    parser.add_argument(
        "--replace",
        action="store_true",
        help="allow a dirty tree and replace generated files for the target language",
    )
    parser.add_argument(
        "--amend",
        action="store_true",
        help="amend HEAD instead of creating a new language commit",
    )
    parser.add_argument(
        "codes",
        nargs="+",
        help="language code(s) from LANGUAGES, or 'all'",
    )
    args = parser.parse_args()
    codes = list(LANGUAGES) if args.codes == ["all"] else args.codes
    unknown = [code for code in codes if code not in LANGUAGES]
    if unknown:
        raise SystemExit(f"Unknown language codes: {', '.join(unknown)}")
    status = run(["git", "status", "--porcelain"], capture=True).stdout.strip()
    if status and not (args.resume or args.replace):
        raise SystemExit("Working tree must be clean before translation")
    for code in codes:
        if args.resume:
            config = LANGUAGES[code]
            paths = [
                source.with_name(f"{source.stem}.{code}.md")
                for source in base_pages()
            ]
            for path in paths:
                path.write_text(
                    normalize_markdown(path.read_text(encoding="utf-8")),
                    encoding="utf-8",
                )
            validate_language(code, paths)
            print(f"[{code}] running strict build", flush=True)
            run([".venv/bin/mkdocs", "build", "--strict"], capture=True)
            commit_language(code, config, paths, amend=args.amend)
            print(f"[{code}] committed", flush=True)
        else:
            process(code, amend=args.amend)


if __name__ == "__main__":
    main()
