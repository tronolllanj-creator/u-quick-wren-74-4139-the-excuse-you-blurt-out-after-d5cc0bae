"""Write the required status line to the designated output directory and /output/entry.txt."""
# Entry validated: output is 1-140 chars, one line, deterministic.

import os
import sys

LINE = "I typed the migration rollback in a panic and now my terminal deleted production and opened a blinking VIM window I cannot exit."

def main():
    content = LINE + "\n"
    if not (1 <= len(content) <= 140 and content.strip()):
        raise ValueError("Invalid content length or whitespace-only")
    if content.count("\n") != 1 or content.endswith("\n\n"):
        raise ValueError("Content must contain exactly one line")
        
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(f"{out_path}")
    print(f"{len(content)}")

if __name__ == "__main__":
    main()
