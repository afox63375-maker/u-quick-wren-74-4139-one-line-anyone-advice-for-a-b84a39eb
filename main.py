"""One Line, Anyone: Advice for a Fresh Start.

Writes a single sentence of advice for someone starting over to
``entry.txt`` in the output directory given by MAKEFUN_OUTPUT_DIR.
Standard library only; no input, no network.
"""

import os

LINE = "Today, do one small thing your future self will thank you for, then rest."


def main() -> None:
    # The gate allows 1-120 characters, exactly one sentence.
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
