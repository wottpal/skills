#!/usr/bin/env python3
"""List hard facts that differ between an original text and its edit.

Usage: python3 compare_facts.py ORIGINAL EDITED

Compares numbers (with %, ‰, °, and currency signs), links, quotations, and
code. Exit codes: 0 = no difference found, 1 = differences to explain or undo,
2 = usage or read error.

Not covered, check by hand: names, spelled-out numbers, unit words, qualifiers
such as "about", indented code blocks, quotations that span paragraphs, and
quotations in single marks over 500 characters.
Numbers of list items count as numbers, because "12." can also start a date.
"""

import re
import sys
from collections import Counter

FENCE = re.compile(r"^[ \t]*(`{3,}|~{3,})([^\n]*)\n(.*?)^[ \t]*\1[`~]*[ \t]*$", re.M | re.S)
INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`)((?:(?!\n[ \t]*\n).)+?)(?<!`)\1(?!`)", re.S)
LINK = re.compile(
    r"(?:https?://|mailto:|www\.)[^\s<>\"“”„«»]+"
    r"|(?<=\]\()<[^>\n]+>|(?<=\]\()(?:[^()\s]|\([^()\s]*\))+"
    r"|(?m:(?<=\]:)[ \t]*\S+)"
)
# Digits of any script, with separators inside the number: 3,5  15.000  1’000  12:30
SIGN = "[€$£¥]"
NUMBER = re.compile(
    rf"(?:(?<![\w)\]])[-−+])?(?:{SIGN}[ \u00a0\u202f]?)?"
    r"\d+(?:[.,:/'’\u066b\u066c\u00a0\u202f]\d+)*"
    rf"(?:[ \u00a0\u202f]?(?:[%‰°٪]|{SIGN}(?![ \u00a0\u202f]?\d)))?"
)
# Single marks double as apostrophes, so their quotations have a length limit.
QUOTE = re.compile(
    r"„([^“”\"\n]+)[“”\"]|“([^”\n]+)”|”([^”\n]+)”|\"([^\"\n]+)\""
    r"|»([^«»\n]+)[«»]|«([^«»\n]+)»|「([^」\n]+)」|『([^』\n]+)』"
    r"|‚([^‚‘’\n]+)[‘’]|›([^‹›\n]+)[‹›]|‹([^‹›\n]+)›"
    r"|(?<!\w)‘((?:[^‘’\n]|’(?=\w)){1,500})’(?!\w)"
    r"|(?<!\w)'((?:[^'\n]|'(?=\w)){1,500})'(?!\w)"
)


def squash(text):
    return re.sub(r"\s+", " ", text).strip()


def clean_link(link):
    link = link.strip().rstrip(".,;:!?'’*_")
    while link.endswith(")") and link.count(")") > link.count("("):
        link = link[:-1].rstrip(".,;:!?")
    return link.strip("<>")


def clean_number(number):
    return re.sub(r"[ \u00a0\u202f](?=\D|$)|(?<=\D)[ \u00a0\u202f]", "", number.replace("−", "-"))


def extract(text):
    facts = {}

    def take(name, pattern, convert, text):
        facts[name] = found = []

        def collect(match):
            found.append(convert(match))
            return " "

        return pattern.sub(collect, text)

    text = text.replace("\r\n", "\n")
    text = take("code blocks", FENCE, lambda m: f"{m[2].strip()}\n{m[3].rstrip()}", text)
    text = take("inline code", INLINE_CODE, lambda m: squash(m[2]), text)
    text = take("links", LINK, lambda m: clean_link(m[0]), text)
    # Join wrapped lines so that a quotation can span them, but not paragraphs.
    text = "\n".join(squash_lines(part) for part in re.split(r"\n[ \t]*\n", text))
    facts["numbers"] = [clean_number(m[0]) for m in NUMBER.finditer(text)]
    facts["quotations"] = [
        squash(next(group for group in m.groups() if group)) for m in QUOTE.finditer(text)
    ]
    return facts


def squash_lines(text):
    # Keep fixed spaces, which can group digits.
    return re.sub(r"[ \t\n]+", " ", text).strip()


def shorten(value, limit=160):
    value = squash(value)
    return value if len(value) <= limit else value[: limit - 1] + "…"


def main(argv):
    if len(argv) != 3 or argv[1] in ("-h", "--help"):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        texts = [open(path, encoding="utf-8-sig").read() for path in argv[1:]]
    except (OSError, UnicodeDecodeError) as error:
        print(f"Cannot read input: {error}", file=sys.stderr)
        return 2

    before, after = (extract(text) for text in texts)
    different = False
    for name in before:
        old_count, new_count = Counter(before[name]), Counter(after[name])
        if old_count == new_count:
            if before[name] != after[name]:
                different = True
                print(f"ORDER       {name}: check that each one still belongs to its claim")
            continue
        different = True
        for value in sorted(old_count.keys() | new_count.keys()):
            old, new = old_count[value], new_count[value]
            if old != new:
                label = "MISSING" if not new else "ADDED" if not old else f"COUNT {old}->{new}"
                print(f"{label:<11} {name}: {shorten(value)}")
    if not different:
        print("No differences found among the extracted values.")
    return int(different)


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(errors="backslashreplace")
    sys.exit(main(sys.argv))
