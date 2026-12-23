"""Find the longest uninterrupted block at each appointment-change budget."""

import argparse
import itertools
import json
import math
from pathlib import Path

LIMIT = 100_000


def minute(value):
    if not isinstance(value, str) or len(value) != 5 or value[2] != ":":
        raise ValueError("Use 24-hour HH:MM times")
    digits = value[:2] + value[3:]
    if not digits.isascii() or not digits.isdigit():
        raise ValueError("Invalid time " + value)
    h, m = int(value[:2]), int(value[3:])
    if (h > 23 or m > 59) and value != "24:00":
        raise ValueError("Invalid time " + value)
    return 60 * h + m


def clock(t):
    return f"{t // 60:02d}:{t % 60:02d}"


def solve(data):
    start, end = map(minute, data["day"])
    if end <= start:
        raise ValueError("Day must end after it starts")
    events = data["events"]
    if not isinstance(events, list):
        raise ValueError("Events must be a list")
    choices = []
    names = set()
    for item in events:
        name, length = item["name"], item["minutes"]
        if not isinstance(name, str) or not name.strip() or name in names:
            raise ValueError("Use unique, nonempty event names")
        names.add(name)
        if type(length) is not int or length <= 0:
            raise ValueError("Duration must be a positive integer")
        starts = item["starts"]
        if not isinstance(starts, list) or not starts:
            raise ValueError("Each event needs a list of possible starts")
        times = tuple(dict.fromkeys(map(minute, starts)))
        if min(times) < start or max(times) + length > end:
            raise ValueError(f"{name} falls outside the day")
        choices.append(times)
    if math.prod(map(len, choices)) > LIMIT:
        raise ValueError("Over 100,000 combinations. Remove some alternatives.")

    best = {}
    for times in itertools.product(*choices):
        spans = sorted((t, t + e["minutes"]) for t, e in zip(times, events))
        gaps = list(zip([start] + [b for _, b in spans], [a for a, _ in spans] + [end]))
        if any(a > b for a, b in gaps):
            if not best:
                raise ValueError("The original appointments overlap")
            continue
        a, b = max(gaps, key=lambda pair: pair[1] - pair[0])
        moves = tuple(
            (e["name"], opts[0], t)
            for e, opts, t in zip(events, choices, times)
            if t != opts[0]
        )
        # Prefer more free time, then less displacement, then earlier starts.
        score = (a - b, sum(abs(new - old) for _, old, new in moves), a, times)
        count = len(moves)
        if count not in best or score < best[count][0]:
            best[count] = (score, a, b, moves)

    frontier = []
    for count in sorted(best):
        _, a, b, moves = best[count]
        if not frontier or b - a > frontier[-1][0]:
            frontier.append((b - a, a, b, moves))
    return frontier


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "file", nargs="?", type=Path, default=Path(__file__).with_name("demo.json")
    )
    args = parser.parse_args()
    try:
        plans = solve(json.loads(args.file.read_text(encoding="utf-8")))
    except (ValueError, TypeError, KeyError, OSError) as exc:
        parser.error(str(exc))
    for length, a, b, moves in plans:
        label = "move" if len(moves) == 1 else "moves"
        print(
            f"{len(moves)} {label} | {clock(a)}–{clock(b)} | {length} min (+{length - plans[0][0]})"
        )
        for name, old, new in moves:
            print(f"  {name}: {clock(old)} → {clock(new)}")


if __name__ == "__main__":
    main()
