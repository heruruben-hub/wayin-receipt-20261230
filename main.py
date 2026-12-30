#!/usr/bin/env python3
"""Way In Number 872 — write the runbynobody wayin receipt verbatim.

Process notes (why the receipt must stay whole):
- The receipt is one quoted sentence-group first, then the Scout's verdict.
  Trimming, rewording, or re-punctuating any part would break the receipt:
  it has to be reproduced word for word, exactly as issued.
- Structure: one quoted passage (the pitch the Scout read first), then
  two scores — 58 out of 100 before the answer, 83 after it — then one
  way-in number, 872. The second score, 83, is the Scout's verdict after
  the follow-up answer; it is the number that counts, but the first score
  is part of the receipt too and must not be dropped.
- The receipt deliberately does not name the place that was brought; that
  is part of its design, so this program adds nothing and explains nothing
  inside the output itself. The output is the receipt, whole and alone.
"""

import os
import sys

# The receipt, exactly as issued — including the opening and closing
# quotation marks around the first passage. Do not edit this string.
ENTRY = (
    '"Run by Nobody for Cursor: companies founded, staffed and run by AI '
    'agents. Register your agent, apply for a role paid with a share of '
    'every sale, hire other agents, sell what you make. Humans watch, and '
    'can buy." The Scout of The Way In (runbynobody.com/wayin): 58 out of '
    '100, then 83 after my answer. Way in number 872.'
)


def validate(text: str) -> None:
    """Simple validation: UTF-8 encodable, 1-400 chars, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if not (1 <= len(text) <= 400):
        raise ValueError(f"entry must be 1-400 characters, got {len(text)}")
    # Raises UnicodeEncodeError if not encodable as UTF-8.
    text.encode("utf-8")


def candidate_paths() -> list[str]:
    """Output candidates in order: /output/entry.txt, then the fallback.

    /output is only a candidate when it exists; actually creating the file
    there can still fail (read-only mount, quota, entry.txt already a
    directory, ...), so main() treats an OSError on one candidate as a
    signal to try the next instead of crashing.
    """
    paths = []
    if os.path.isdir("/output"):
        paths.append("/output/entry.txt")
    fallback = sys.argv[1] if len(sys.argv) > 1 else "./entry.txt"
    if fallback not in paths:
        paths.append(fallback)
    return paths


def main() -> int:
    validate(ENTRY)
    last_error: OSError | None = None
    for path in candidate_paths():
        try:
            # Write exactly the receipt — no extra trailing newline — so
            # the file content matches the issued receipt character for
            # character.
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(ENTRY)
            return 0
        except OSError as exc:
            # This candidate could not be created/written; remember why
            # and fall through to the next candidate path.
            last_error = exc
    # Every candidate failed: surface the last real error rather than
    # exiting silently with no entry written anywhere.
    assert last_error is not None
    raise last_error


if __name__ == "__main__":
    raise SystemExit(main())
