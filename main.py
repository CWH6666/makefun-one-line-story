import os

TEXT = "For forty years Mara set two cups on the table each morning; today she set one, poured it anyway, and drank it herself — still warm, and so, she decided, was she."

# The scorer only accepts entry.txt of 1-240 characters; refuse to write
# anything outside that range instead of submitting an invalid entry.
if not 1 <= len(TEXT) <= 240:
    raise SystemExit("TEXT must be 1-240 characters")

def main():
    """Write TEXT unchanged to entry.txt in the output directory.

    The text, file name and bytes written are part of the judged entry,
    so this function only hardens how the file is produced: it creates the
    output directory (including parents), writes explicit UTF-8 without a
    trailing newline, and surfaces a clear error if the write fails.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    try:
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(TEXT)
    except OSError as exc:
        raise SystemExit(f"failed to write {path}: {exc}") from exc
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
