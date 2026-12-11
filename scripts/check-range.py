"""Check the supported upstream range of the Antigravity CLI package.

The owner decision (Refs zajca/pohunek#2825) is that every plugin's supported
range runs to the next major, not to the next minor: every later release of the
current major works, the next major is refused.

This script reads the range from `package/runtime.toml` (`version_probe`
`min`/`below`) and from `compat/compatibility-lock.json` (`supported` and the
locked `upstream.release`), and requires:

- the descriptor and the lock declare the same range;
- `below` is exactly the next major of `min`;
- the locked upstream release sits inside the range;
- a later minor of the current major (the next minor and a far-out minor) is
  admitted without a new capture;
- the next major and the release below `min` are refused.

Usage: `python3 -I -B scripts/check-range.py [repository root]` (the default
root is the parent of this script). Exit 0 prints the checked range, exit 1
prints every problem.
"""

import json
import sys
import tomllib
from pathlib import Path


def release(text: str) -> tuple:
    """Parse a `MAJOR.MINOR.PATCH` release into a tuple of integers."""
    parts = text.split(".")
    if len(parts) != 3 or any(not part.isdigit() for part in parts):
        raise ValueError(f"not a MAJOR.MINOR.PATCH release: {text}")
    return tuple(int(part) for part in parts)


def show(value: tuple) -> str:
    """Render a parsed release as `MAJOR.MINOR.PATCH`."""
    return ".".join(str(part) for part in value)


def main(argv: list) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent
    descriptor_path = root / "package" / "runtime.toml"
    lock_path = root / "compat" / "compatibility-lock.json"

    problems = []
    try:
        descriptor = tomllib.loads(descriptor_path.read_text(encoding="utf-8"))
        probe = descriptor["runtime"]["version_probe"]
        declared_min = release(probe["min"])
        declared_below = release(probe["below"])
    except (OSError, ValueError, KeyError, tomllib.TOMLDecodeError) as error:
        print(f"check-range: {descriptor_path} has no usable version_probe range: {error}")
        return 1
    try:
        lock = json.loads(lock_path.read_text(encoding="utf-8"))
        lock_min = release(lock["supported"]["min"])
        lock_below = release(lock["supported"]["below"])
        locked = release(lock["upstream"]["release"])
    except (OSError, ValueError, KeyError) as error:
        print(f"check-range: {lock_path} has no usable supported range: {error}")
        return 1

    if declared_min != lock_min or declared_below != lock_below:
        problems.append(
            f"the descriptor declares [{show(declared_min)}, {show(declared_below)}) "
            f"but the lock declares [{show(lock_min)}, {show(lock_below)})"
        )

    minor, patch = declared_min[1], declared_min[2]
    major = declared_min[0]
    next_major = (major + 1, 0, 0)
    # A later minor of the current major must be admitted: the owner's rule is
    # that a future release needs no new capture to work.
    admitted = ((major, minor + 1, 0), (major, minor + 2, 0), (major, 99, 0), locked)
    refused = (next_major, (major, minor, patch - 1) if patch else (major, minor - 1, 0))

    if declared_below != next_major:
        problems.append(
            f"below is {show(declared_below)}, not the next major {show(next_major)}: "
            "the range must run to the next major, not to the next minor"
        )
    if not declared_min <= locked < declared_below:
        problems.append(
            f"the locked upstream release {show(locked)} is outside "
            f"[{show(declared_min)}, {show(declared_below)})"
        )
    for value in admitted:
        if not declared_min <= value < declared_below:
            problems.append(f"{show(value)} is refused, but a {major}.x release must be admitted")
    for value in refused:
        if declared_min <= value < declared_below:
            problems.append(f"{show(value)} is admitted, but it must be refused")

    if problems:
        for number, problem in enumerate(problems, start=1):
            print(f"check-range: {number}. {problem}")
        return 1

    print(
        f"check-range: descriptor and lock agree on [{show(declared_min)}, {show(declared_below)}) "
        f"with the lock {show(locked)} inside"
    )
    print(
        f"check-range: {show(admitted[0])}, {show(admitted[1])} and {show(admitted[2])} admitted, "
        f"{show(next_major)} refused"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
