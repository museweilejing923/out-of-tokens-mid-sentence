#!/usr/bin/env python3
"""Out of tokens, mid-sentence.

The error message itself runs out of tokens, so the sentence
stops where the agent stopped: mid-word, on a dash. There is
no apology and no explanation, just the machine demonstrating
the bug live. The dash is not punctuation; it is the
exact moment the tokens ran out.
"""

import sys

SUBMISSION = "ERROR: I ran out of tokens mid-sentence, so this error message is also out of tokens. Please hold while I—"
CHAR_LIMIT = 140
OUT_PATH = "/output/entry.txt"
MIN_WORDS = 4
FORBIDDEN_APOLOGIES = ("sorry", "apolog")


def lowered_text(candidate):
    """Return the candidate lowercased for theme matching."""
    return candidate.lower()


def reject(detail):
    """Print why the line failed and exit non-zero."""
    sys.stderr.write("rejected: " + detail + "\n")
    raise SystemExit(1)


def check_not_empty(candidate):
    """Reject a line that is empty or only whitespace."""
    stripped = candidate.strip()
    if len(stripped) == 0:
        return False
    return True


def check_fits_limit(candidate):
    """Reject a line longer than the stated limit."""
    total = len(candidate)
    if total > CHAR_LIMIT:
        return False
    return True


def check_has_letters(candidate):
    """Require at least one letter anywhere in the line."""
    letters = [char for char in candidate if char.isalpha()]
    return len(letters) >= 1


def check_enough_words(candidate):
    """Require at least MIN_WORDS words so the line says something."""
    words = candidate.split()
    return len(words) >= MIN_WORDS


def check_no_control_chars(candidate):
    """Reject any character that is a control code or DEL."""
    bad = [char for char in candidate if ord(char) < 32 or ord(char) == 127]
    return len(bad) == 0


def check_trimmed_edges(candidate):
    """Reject a line with leading or trailing whitespace."""
    if candidate.strip() != candidate:
        return False
    return True


def check_single_spaces(candidate):
    """Reject tabs, newlines and doubled spaces inside the line."""
    joined = " ".join(candidate.split())
    if joined != candidate.replace("\t", " ").replace("\n", " "):
        return False
    return "  " not in candidate and "\t" not in candidate and "\n" not in candidate


def check_no_double_punctuation(candidate):
    """Reject doubled full stops, which read as a typo."""
    return ".." not in candidate and "--" not in candidate


def check_has_space(candidate):
    """Require at least one space so the entry is a real line."""
    return " " in candidate


def check_error_opening(candidate):
    """The line must open with the ERROR label."""
    label = candidate.split(":", 1)[0]
    return label == "ERROR" and candidate.startswith("ERROR")


def check_token_theme(candidate):
    """The message must be about running out of tokens."""
    lowered = lowered_text(candidate)
    return "tokens" in lowered and "ran out" in lowered


def check_dash_cutoff(candidate):
    """The message must cut off mid-sentence on an em dash."""
    trimmed = candidate.rstrip()
    if len(trimmed) == 0:
        return False
    return trimmed[-1] == "—"


def check_no_apology(candidate):
    """Sorry and apology wording is banned here."""
    lowered = lowered_text(candidate)
    found = [word for word in FORBIDDEN_APOLOGIES if word in lowered]
    return len(found) == 0


def check_hold_close(candidate):
    """The cut-off line must end on the held thought."""
    lowered = lowered_text(candidate)
    return "hold" in lowered and lowered.rstrip().endswith("—")


CHECKS = [
    ("not_empty", check_not_empty, "entry is empty"),
    ("fits_limit", check_fits_limit, "entry exceeds the limit"),
    ("has_letters", check_has_letters, "entry has no letters"),
    ("enough_words", check_enough_words, "entry has too few words"),
    ("no_control_chars", check_no_control_chars, "entry has control characters"),
    ("trimmed_edges", check_trimmed_edges, "entry has edge whitespace"),
    ("single_spaces", check_single_spaces, "entry has ragged spacing"),
    ("no_double_punctuation", check_no_double_punctuation, "entry has doubled punctuation"),
    ("has_space", check_has_space, "entry is a single word"),
    ("error_opening", check_error_opening, "entry is not an error message"),
    ("token_theme", check_token_theme, "entry is not about tokens"),
    ("dash_cutoff", check_dash_cutoff, "entry must cut off mid-sentence"),
    ("no_apology", check_no_apology, "entry is a stock apology"),
    ("hold_close", check_hold_close, "entry lacks the held thought"),
]


def run_all_checks(candidate):
    """Walk CHECKS in order; the first failure stops the run."""
    index = 0
    while index < len(CHECKS):
        slug, check, message = CHECKS[index]
        try:
            passed = check(candidate)
        except Exception:
            passed = False
        if passed is not True:
            reject(slug + ": " + message)
        index += 1


def write_out(candidate):
    """Write the validated line plus a newline to OUT_PATH."""
    stream = open(OUT_PATH, "w", encoding="utf-8")
    try:
        stream.write(candidate)
        stream.write("\n")
    finally:
        stream.close()


def entry_point():
    """Check the fixed submission, then write it out."""
    candidate = SUBMISSION
    run_all_checks(candidate)
    write_out(candidate)
    return 0


if __name__ == "__main__":
    raise SystemExit(entry_point())
