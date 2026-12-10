"""The Robots Moved In: One-Line Joke Contest — make.fun entry.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt, as the competition rules require.
"""

from pathlib import Path

# The approved one-liner: domestic competence everywhere except the one
# password every household actually guards.
JOKE = (
    "The robots moved in last Tuesday — they pay rent on time, "
    "fold the laundry, and still can't find the Wi-Fi password."
)

# Resolve everything from this file's own location, never the cwd,
# so the entry works no matter where the grader invokes it from.
HERE = Path(__file__).resolve().parent


def check_gate(text: str) -> None:
    """Enforce the kit gate locally: UTF-8 text, 1 to 240 characters,
    not only white space, and a single line."""
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-240")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one single line")


def write_entry(text: str) -> Path:
    """Write to /output/entry.txt where the grader reads it; fall back
    to an output folder beside this file for local runs where /output
    is not writable."""
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        target = HERE / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    check_gate(JOKE)
    written = write_entry(JOKE)
    # Read back and confirm the file on disk is exactly the joke,
    # so a truncated or re-encoded write can never slip through.
    on_disk = written.read_text(encoding="utf-8").rstrip("\n")
    if on_disk != JOKE:
        raise RuntimeError("entry.txt does not match the intended joke")
    print(JOKE)


if __name__ == "__main__":
    main()
