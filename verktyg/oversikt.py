#!/usr/bin/env python3
"""Genererar OVERSIKT.md. Användning: python3 verktyg/oversikt.py [--rot PATH] [--kontroll]"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from skrot.ladda import Valideringsfel, ladda  # noqa: E402
from skrot.matcha import matcha  # noqa: E402
from skrot.rapport import rendera  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--rot", type=Path, default=Path(__file__).resolve().parent.parent)
    ap.add_argument("--kontroll", action="store_true",
                    help="skriv inget; avsluta med 1 om OVERSIKT.md inte är uppdaterad")
    args = ap.parse_args(argv)

    try:
        data = ladda(args.rot)
    except Valideringsfel as e:
        for f in e.fel:
            print(f"FEL: {f}", file=sys.stderr)
        return 2

    ny = rendera(data, matcha(data))
    fil = args.rot / "OVERSIKT.md"
    gammal = fil.read_text(encoding="utf-8") if fil.exists() else None
    if args.kontroll:
        if gammal != ny:
            print("OVERSIKT.md är inte uppdaterad – kör python3 verktyg/oversikt.py", file=sys.stderr)
            return 1
        return 0
    if gammal != ny:
        fil.write_text(ny, encoding="utf-8")
        print("OVERSIKT.md uppdaterad")
    return 0


if __name__ == "__main__":
    sys.exit(main())
