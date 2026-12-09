"""Four Words, One Room: The Line You Said Out Loud.

Writes one line (at most 140 characters): at most one sentence of
context, then one sentence of direct speech a person said out loud
in a room and immediately regretted.

The line is written verbatim to <output_dir>/entry.txt
(default /output, overridable with the OUTPUT_DIR environment
variable for local testing).
"""

import os

# Character budget for the entry. The brief caps the line at 140
# characters; ENTRY is written at 94 characters, leaving headroom
# for a future rewrite without touching the validation logic below.
# MAX_CHARS is the single source of truth for that budget.
MAX_CHARS = 140

ENTRY = (
    'The interviewer asked why I left my last job. '
    '"My boss found my job search open on my screen."'
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Validation gate: read the file back and refuse to finish
    # silently if the written line is not a usable entry. This
    # exists because the grader scores the written file, not the
    # in-memory constant: a silent write failure or an over-budget
    # edit must fail loudly here instead of shipping a bad entry.
    try:
        with open(path, "rb") as f:
            raw = f.read()
        text = raw.decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise SystemExit(f"entry validation failed: cannot read back {path}: {exc}")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry validation failed: length {len(text)} chars, "
            f"must be between 1 and {MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("entry validation failed: entry is only whitespace")
    print(f"entry OK: {len(text)} chars -> {path}")


if __name__ == "__main__":
    main()
