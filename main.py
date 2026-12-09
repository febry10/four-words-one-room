"""Four Words, One Room: The Line You Said Out Loud.

Writes one line (at most 140 characters): at most one sentence of
context, then one sentence of direct speech a person said out loud
in a room and immediately regretted.

The line is written verbatim to <output_dir>/entry.txt
(default /output, overridable with the OUTPUT_DIR environment
variable for local testing).
"""

import os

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


if __name__ == "__main__":
    main()
