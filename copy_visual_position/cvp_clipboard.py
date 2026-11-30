# SPDX-FileCopyrightText: 2024 Xavier Loux
# SPDX-FileCopyrightText: 2013 Blender Foundation
#
# SPDX-License-Identifier: GPL-3.0-or-later

import json
import math


def write(window_manager, kind, positions):
    entries = []
    for position in positions:
        entries.append([position[0], *(list(vector) for vector in position[1:])])
    window_manager.clipboard = json.dumps(
        {"format": "copy_visual_position", "version": 1, "type": kind, "positions": entries},
        allow_nan=False,
    )


def read(window_manager, kind):
    try:
        data = json.loads(window_manager.clipboard)
    except (ValueError, RecursionError) as exc:
        raise ValueError("Clipboard does not contain valid Copy Visual Position data") from exc

    if not isinstance(data, dict) or data.get("format") != "copy_visual_position" or data.get("version") != 1:
        raise ValueError("Clipboard does not contain valid Copy Visual Position data")
    if data.get("type") != kind:
        raise ValueError("Clipboard contains a different type of position")
    positions = data.get("positions")
    if not isinstance(positions, list):
        raise ValueError("Clipboard positions are invalid")

    for position in positions:
        expected_length = 2 if kind == "vertices" else 4
        if not isinstance(position, list) or len(position) != expected_length:
            raise ValueError("Clipboard position is invalid")
        key = position[0]
        if kind == "vertices":
            if type(key) is not int or key < 0:
                raise ValueError("Clipboard vertex index is invalid")
        elif not isinstance(key, str):
            raise ValueError("Clipboard object or bone name is invalid")
        for vector in position[1:]:
            if not isinstance(vector, list) or len(vector) != 3:
                raise ValueError("Clipboard vector is invalid")
            for value in vector:
                if type(value) not in (int, float) or not -3.4e38 <= value <= 3.4e38 or not math.isfinite(value):
                    raise ValueError("Clipboard vector contains an invalid number")
    return positions
