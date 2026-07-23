#!/usr/bin/env python3
"""Regenerate light_entities.yaml from entities.txt for the LVGL lights_page.

entities.txt is overwritten by a Home Assistant automation with the current
list of usable light entities. Run this script whenever it changes, then
recompile with `esphome compile config.yml` to pick up the new list.
"""
from pathlib import Path

SRC = Path(__file__).parent / "entities.txt"
DST = Path(__file__).parent / "light_entities.yaml"


def cpp_escape(value: str) -> str:
    return value.replace("\\", "\\\\").replace('"', '\\"')


def main() -> None:
    lines = [
        line.strip()
        for line in SRC.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    entries = ", ".join(f'"{cpp_escape(line)}"' for line in lines)
    DST.write_text(
        "id: light_entities\n"
        "type: std::vector<std::string>\n"
        "restore_value: no\n"
        f"initial_value: '{{{entries}}}'\n",
        encoding="utf-8",
    )
    print(f"Wrote {len(lines)} entities to {DST}")


if __name__ == "__main__":
    main()
