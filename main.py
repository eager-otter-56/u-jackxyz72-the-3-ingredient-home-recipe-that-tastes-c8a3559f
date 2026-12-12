#!/usr/bin/env python3
"""Entry for make.fun bounty u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.

Writes one line (a 3-ingredient home recipe that tastes expensive) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Gate: UTF-8 text, 1-160 characters, one line.

The line was selected by a 12-candidate single-elimination tournament
(multi-engine generation, pairwise judging under the kit's judge brief);
see the bracket log in the coordinator's api-review archive. The output is
deterministic: every run writes byte-identical content, verified below by
re-reading the file as bytes and comparing against the encoded line.
"""

import os
import stat
from pathlib import Path

LINE = (
    "Bread, egg, butter: press egg onto toasted slice, cover low heat, "
    "cook exactly 4 minutes, then flip and baste with melting butter "
    "for silky soufflé‑crust."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} outside 1-160"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8")
    os.chmod(out_path, 0o644)

    # Byte-level verification: exact UTF-8 bytes, no trailing newline,
    # decodable, within the gate, and readable by everyone (0644).
    raw = out_path.read_bytes()
    assert raw == LINE.encode("utf-8"), "written bytes differ from the line"
    assert not raw.endswith(b"\n"), "entry must not end with a newline"
    written = raw.decode("utf-8")
    assert 1 <= len(written) <= 160 and "\n" not in written
    mode = stat.S_IMODE(out_path.stat().st_mode)
    assert mode == 0o644, f"unexpected file mode {oct(mode)}"
    print(f"wrote {out_path} ({len(written)} chars, {len(raw)} bytes)")


if __name__ == "__main__":
    main()
