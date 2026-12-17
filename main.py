"""One Line: The Funniest Excuse for Being Late to Work.

Writes the single judged line to /output/entry.txt in the grader,
falling back to ./output/entry.txt for a local run.
"""

import os

MAX_CHARS = 140

# Revised: a workplace revolt the manager can picture — and the
# speaker as the only one who showed up to negotiate is the twist.
LINE = (
    "Sorry I'm late — my alarm filed for overtime, my bus unionised, "
    "and I was the only one who showed up to negotiate."
)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    folder = os.path.join(os.getcwd(), "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def check(line):
    """Guard the gate: one clean line, at most 140 characters."""
    if "\n" in line or not line.strip() or line != line.strip():
        raise ValueError("entry must be one clean non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    return line


def main():
    check(LINE)
    path = output_path()
    # Byte-exact UTF-8; only our file is chmodded, never /output.
    payload = (check(LINE) + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    return path


if __name__ == "__main__":
    main()
