#!/usr/bin/env python3
"""Render Magitech's 16x16 Fire Familiar (Spark) as an 8-row Unicode half-block terminal sprite."""

import argparse
import sys

SPARK_GRID = [
    "................",
    "........O.......",
    "....O..OO.......",
    "......OOOO......",
    "....O.OOOOO.O...",
    "...OOOOCCOOOO...",
    "...OOOCCCCOOO...",
    "..OOOCCCCCCOOO..",
    "..OOOCECCECOOO..",
    "...OOCECCECOO...",
    "...OOCCCCCCOO...",
    "....OOCCCCOO....",
    "....OOOOOOOO....",
    ".....OO..OO.....",
    "................",
    "................",
]

PALETTE_RGB = {
    "O": (232, 93, 53),    # #E85D35 Ember Coral
    "C": (247, 200, 68),   # #F7C844 Solar Core
    "E": (13, 12, 15),     # #0D0C0F Obsidian Eye
    ".": None,
}


def render_ansi(grid=SPARK_GRID):
    lines = []
    for pair in range(len(grid) // 2):
        top_row = grid[pair * 2]
        bot_row = grid[pair * 2 + 1]
        out = []
        for t, b in zip(top_row, bot_row):
            tc = PALETTE_RGB[t]
            bc = PALETTE_RGB[b]
            if tc is None and bc is None:
                out.append(" ")
            elif tc is not None and bc is None:
                out.append(f"\x1b[38;2;{tc[0]};{tc[1]};{tc[2]}m▀\x1b[0m")
            elif tc is None and bc is not None:
                out.append(f"\x1b[38;2;{bc[0]};{bc[1]};{bc[2]}m▄\x1b[0m")
            elif tc == bc:
                out.append(f"\x1b[38;2;{tc[0]};{tc[1]};{tc[2]}m█\x1b[0m")
            else:
                out.append(f"\x1b[38;2;{tc[0]};{tc[1]};{tc[2]};48;2;{bc[0]};{bc[1]};{bc[2]}m▀\x1b[0m")
        lines.append("".join(out))
    return "\n".join(lines)


def render_plain(grid=SPARK_GRID):
    lines = []
    for pair in range(len(grid) // 2):
        top_row = grid[pair * 2]
        bot_row = grid[pair * 2 + 1]
        out = []
        for t, b in zip(top_row, bot_row):
            ton = t in ("O", "E")
            bon = b in ("O", "E")
            out.append("█" if (ton and bon) else ("▀" if ton else ("▄" if bon else " ")))
        lines.append("".join(out).rstrip())
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Print Magitech Spark mascot in terminal.")
    parser.add_argument("--plain", action="store_true", help="1-bit plain Unicode without ANSI colors")
    args = parser.parse_args()
    print(render_plain() if args.plain else render_ansi())
    return 0


if __name__ == "__main__":
    sys.exit(main())
