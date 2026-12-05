"""Entrypoint for the grader. Writes a specific line to entry.txt in the output directory."""
# Entry validated: output is 1-140 chars, one line, deterministic.

import os
import sys

LINE = "Autocomplete finished my terminal command by deleting production and then politely offered me a LinkedIn endorsement."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = LINE + "\n"

    # Validate content
    if not (1 <= len(content) <= 140 and content.strip()):
        raise ValueError("Content validation failed")

    # Ensure main output directory exists and write
    os.makedirs(output_dir, exist_ok=True)
    main_path = os.path.join(output_dir, "entry.txt")

    with open(main_path, "w", encoding="utf-8") as f:
        f.write(content)

    # Best-effort mirror write to /output if output_dir is different
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(main_path)
    print(len(content))


if __name__ == "__main__":
    main()
