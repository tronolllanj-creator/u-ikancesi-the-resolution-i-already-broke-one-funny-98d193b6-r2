# Grader entrypoint for writing a funny New Year line

import os

TEXT = "At 12:04 AM on Jan 1, my inbox zero resolution broke when DoorDash emailed a burrito receipt."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    content = ''.join([TEXT, chr(10)])
    
    # Validate content per spec
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("Invalid content length or empty content")

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    # Best-effort mirror write to /output if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(f"{path} ({len(content)} chars)")


if __name__ == "__main__":
    main()
