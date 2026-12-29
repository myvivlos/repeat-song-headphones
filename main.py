"""Write and verify the locked repeat-song entry."""

import hashlib, os, sys
from pathlib import Path

SONG_ENTRY = (
    "Lord Huron's 'The Night We Met', the line 'I had all and then most of you, "
    "some and now none of you', on the 11:40 train home the winter I moved out."
)
BYTES = 149
EXPECTED_SHA = "d7e719c158c71d1724532fd4286a7d613ec3330cf8360f9243e2d1a72758517c"


def output_file() -> Path:
    """Resolve entry.txt path."""
    d = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return (Path(d) if d else Path("/output")) / "entry.txt"


def assert_gate(s: str) -> None:
    if not s or s.strip() != s or "\n" in s or "\r" in s or len(s.splitlines()) != 1 or not (1 <= len(s) <= 200):
        raise ValueError("gate failed")


def assert_digest(b: bytes) -> None:
    if b.endswith((b"\n", b"\r")) or len(b) != BYTES or hashlib.sha256(b).hexdigest() != EXPECTED_SHA:
        raise ValueError("digest failed")


def build_payload(text: str) -> bytes:
    """Validate gate and encode UTF-8."""
    assert_gate(text)
    raw = text.encode("utf-8")
    assert_digest(raw)
    return raw


def verify_disk(dest: Path, expected: bytes) -> None:
    """Re-read dest and verify bytes and gate."""
    got = dest.read_bytes()
    if got != expected:
        raise ValueError("disk mismatch")
    assert_digest(got)
    assert_gate(got.decode("utf-8"))


def main() -> int:
    """Write entry.txt and confirm on stderr."""
    try:
        dest = output_file()
        raw = build_payload(SONG_ENTRY)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)
        verify_disk(dest, raw)
    except (OSError, ValueError, UnicodeError) as err:
        print(f"error: {err}", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(raw)}B, sha256={EXPECTED_SHA})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
