"""makefun entry: btccall-1212 round 34741869 - BTC price action"""

import os

ENTRY_LINE = "BTC closes Sat at $45,750 as post-50,433-rejection deleveraging runs price into the $46k support break."


def write_entry(output_dir: str = "./") -> str:
    """Write ENTRY_LINE to entry.txt and return the entry path."""
    import os
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w") as f:
        f.write(ENTRY_LINE + "\n")
    # Read-back self-check
    with open(entry_path, "r") as f:
        content = f.read()
    if content != ENTRY_LINE + "\n":
        raise ValueError(
            f"Self-check failed: written content mismatch.\n"
            f"Expected: {ENTRY_LINE!r}+\\n\n"
            f"Got:      {content!r}"
        )
    return entry_path


def main():
    os.makedirs('/output', exist_ok=True)
    entry_path = write_entry('/output')
    print(ENTRY_LINE)
    print(f"Entry written to: {entry_path}")
    print(f"Byte length: {len(ENTRY_LINE.encode()) + 1} (with trailing newline)")


if __name__ == "__main__":
    main()