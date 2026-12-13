#!/usr/bin/env python3
"""Sets who a character is as a desktop pet (`data.extensions.otakusoul_pet`).

OtakuSoul's desktop pet behaves by it; a card without the entry is read by its words instead.

    { "<card name>": { "nature": { "shy": 70, "curious": 30 }, "favorite": "tea", "disliked": "cake" }, ... }

`nature`: shares in percent of curious, lazy, playful, cuddly and shy, adding up to 100.
`favorite` and `disliked`: two different ones of apple, cake, onigiri and tea.

Every card with that name (`data.name`) is updated: preset JSON, preset PNG and gateway PNG, as in
`set_card_voices.py`. With `--bump` the registry entries of the changed cards get `revision` + 1
and today's `updated`, so installed copies receive the update.

    python3 tools/set_card_pets.py pets.json --check             # only report what would change
    python3 tools/set_card_pets.py pets.json --bump              # write
    python3 tools/set_card_pets.py pets.json --bump --root DIR   # another data repository
"""

from __future__ import annotations

import argparse
import base64
import datetime
import json
import sys
from pathlib import Path

from set_card_voices import CARD_CHUNKS, SCAN_DIRS, SKIP_DIRS, dump_like, png_chunks, text_chunk

PET_KEY = "otakusoul_pet"
NATURES = {"curious", "lazy", "playful", "cuddly", "shy"}
FOODS = {"apple", "cake", "onigiri", "tea"}


def problem(entry: object) -> str | None:
    """What is wrong with an entry; None when it is fine."""
    if not isinstance(entry, dict) or set(entry) - {"nature", "favorite", "disliked"}:
        return "nur nature, favorite und disliked"
    nature = entry.get("nature")
    if nature is not None:
        if not isinstance(nature, dict) or not nature or set(nature) - NATURES:
            return f"nature: nur {sorted(NATURES)}"
        if any(type(n) is not int or n <= 0 for n in nature.values()) or sum(nature.values()) != 100:
            return "nature: ganze Prozente, zusammen 100"
    foods = [entry[key] for key in ("favorite", "disliked") if key in entry]
    if any(food not in FOODS for food in foods) or len(set(foods)) != len(foods):
        return f"favorite/disliked: zwei verschiedene aus {sorted(FOODS)}"
    return None


def with_pet(card: dict, pets: dict[str, dict]) -> bool:
    """Sets the entry on a card; returns whether anything changed."""
    data = card.get("data")
    if not isinstance(data, dict) or data.get("name") not in pets:
        return False
    extensions = data.setdefault("extensions", {})
    wanted = pets[data["name"]]
    if extensions.get(PET_KEY) == wanted:
        return False
    extensions[PET_KEY] = wanted
    return True


def update_json(path: Path, pets: dict[str, dict], write: bool) -> tuple[str | None, bool]:
    original = path.read_bytes().decode("utf-8")
    try:
        card = json.loads(original)
    except json.JSONDecodeError:
        return None, False
    if not isinstance(card, dict) or card.get("spec") != "chara_card_v2":
        return None, False
    changed = with_pet(card, pets)
    if changed and write:
        text = dump_like(original, card)
        if "\r\n" in original:
            text = text.replace("\n", "\r\n")
        path.write_bytes(text.encode("utf-8"))
    return card.get("data", {}).get("name"), changed


def update_png(path: Path, pets: dict[str, dict], write: bool) -> tuple[str | None, bool]:
    raw = path.read_bytes()
    pieces: list[bytes] = []
    last = 0
    name = None
    for start, end, kind, body in png_chunks(raw) or ():
        keyword, _, value = body.partition(b"\x00")
        if kind != b"tEXt" or keyword not in CARD_CHUNKS:
            continue
        payload = base64.b64decode(value).decode("utf-8")
        card = json.loads(payload)
        name = card.get("data", {}).get("name")
        if with_pet(card, pets):
            encoded = base64.b64encode(dump_like(payload, card).encode("utf-8")).decode("ascii")
            pieces += [raw[last:start], text_chunk(keyword, encoded)]
            last = end
    if pieces and write:
        path.write_bytes(b"".join([*pieces, raw[last:]]))
    return name, bool(pieces)


def bump(root: Path, names: set[str]) -> int:
    path = root / "soul_registry.json"
    original = path.read_bytes().decode("utf-8")
    registry = json.loads(original)
    count = 0
    for entry in registry["characters"]:
        if entry["name"] in names:
            entry["revision"] = int(entry.get("revision", 1)) + 1
            entry["updated"] = datetime.date.today().isoformat()
            count += 1
    text = dump_like(original, registry)
    path.write_bytes((text.replace("\n", "\r\n") if "\r\n" in original else text).encode("utf-8"))
    return count


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("pets", type=Path, help="JSON object: card name -> entry")
    parser.add_argument("--check", action="store_true", help="only report, write nothing")
    parser.add_argument("--bump", action="store_true", help="raise the registry revision of changed cards")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args()
    pets = json.loads(args.pets.read_text(encoding="utf-8"))
    wrong = {name: text for name, entry in pets.items() if (text := problem(entry))}
    for name, text in wrong.items():
        print(f"FEHLER {name}: {text}")
    if wrong:
        return 1
    changed: set[str] = set()
    missing: set[str] = set()
    files = 0
    for directory in SCAN_DIRS:
        for path in sorted((args.root / directory).rglob("*")):
            if not path.is_file() or SKIP_DIRS.intersection(path.relative_to(args.root).parts):
                continue
            handler = {".png": update_png, ".json": update_json}.get(path.suffix.lower())
            name, new = handler(path, pets, not args.check) if handler else (None, False)
            if name and name not in pets:
                missing.add(name)
            if new:
                changed.add(name)
                files += 1
    print(f"{len(changed)} Karten in {files} Dateien {'zu ändern' if args.check else 'geändert'}")
    if missing:
        print("Ohne Angaben: " + ", ".join(sorted(missing)))
    if args.bump and not args.check:
        print(f"Registry-Revisionen erhöht: {bump(args.root, changed)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
