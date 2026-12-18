"""One-line confession from a Wi-Fi router.

The line is built in two beats: a nightly, overheating death at the
exact moment the household needs the router most (the finale), caused
by a cat asleep on its vents -- then the turn, where the router admits
it would rather die quietly than wake the one creature who chose it
on purpose, unlike the humans who merely depend on it.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "entry.txt"

LINE = (
    "I die at the finale every night because the cat's asleep on my vents, "
    "and I won't wake the only one who chose me on purpose."
)


def _write_atomically(path: str) -> None:
    """Write LINE to *path* via a temp file in the same directory.

    Writing to a sibling temp file and then os.replace()-ing it over the
    target means a reader (or a crash mid-write) never sees a truncated
    entry; the file either holds the full line or does not exist yet.
    """
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    tmp_path = os.path.join(directory, f".entry.txt.tmp-{os.getpid()}")
    try:
        with open(tmp_path, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    """Write the confession to OUTPUT_PATH (no trailing newline) and print it.

    Falls back to a local entry.txt if /output is unwritable, and always
    prints the line even if both writes fail, so stdout stays a faithful
    copy of the entry.
    """
    try:
        _write_atomically(OUTPUT_PATH)
    except OSError:
        try:
            _write_atomically(FALLBACK_PATH)
        except OSError:
            pass
    print(LINE)


if __name__ == "__main__":
    main()
