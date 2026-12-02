import json
import os
import pathlib

CEILING = 200


def solid_chars(text):
    kept = 0
    for each in text:
        if not each.isspace():
            kept += 1
    return kept


def hand_off():
    base = pathlib.Path(__file__).resolve().parent
    words = (base / "entry.txt").read_text(encoding="utf-8").strip()
    kept = solid_chars(words)
    green = 1 <= len(words) <= CEILING and kept >= 1
    lane = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    lane.mkdir(parents=True, exist_ok=True)
    (lane / "entry.txt").write_text(words, encoding="utf-8", newline="\n")
    print(json.dumps({
        "light": "green" if green else "red",
        "width": len(words),
        "kept": kept,
        "road": "gps-r60",
        "miles": CEILING,
    }))
    return 0


raise SystemExit(hand_off())
