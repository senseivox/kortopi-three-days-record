"""Entri bounty Three Days, One Record.

Program kecil ini menyalin entry.txt yang berada di sampingnya ke
folder output, sesudah memastikan isinya teks UTF-8 yang sah dan
panjangnya berada dalam batas yang diminta bounty.
"""

import os
import sys
from pathlib import Path


def fail(message):
    print(f"Three Days, One Record: {message}", file=sys.stderr)
    return 1


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    if not source.is_file():
        return fail("entry.txt tidak ditemukan di samping main.py")

    raw = source.read_bytes()
    try:
        text = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        return fail(f"entry.txt bukan UTF-8 yang sah ({exc})")

    if not 1 <= len(text) <= 1000:
        return fail(f"panjang entry {len(text)} karakter, harus 1-1000")
    if not text.strip():
        return fail("entry tidak boleh hanya berisi whitespace")

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Tulis ke berkas sementara dulu, lalu ganti sekaligus supaya
    # output tidak pernah terlihat setengah jadi.
    staging = output_dir / ".entry.txt.tmp"
    staging.write_text(text, encoding="utf-8", newline="")
    os.chmod(staging, 0o644)
    staging.replace(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
