"""Compare Semantic Versioning 2.0.0 precedence without dependencies."""
import argparse
import re

VERSION = re.compile(
    r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"
    r"(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?"
    r"(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?\Z")


def parse(text):
    if not isinstance(text, str) or len(text) > 1024:
        raise ValueError("version must be a string up to 1024 characters")
    match = VERSION.fullmatch(text)
    if not match:
        raise ValueError("malformed semantic version")
    core = tuple(int(x) for x in match.groups()[:3])
    pre = match.group(4)
    identifiers = []
    if pre:
        for item in pre.split("."):
            if item.isdigit():
                if len(item) > 1 and item[0] == "0":
                    raise ValueError("numeric prerelease identifiers cannot have leading zeros")
                identifiers.append((0, int(item)))
            else:
                identifiers.append((1, item))
    return core, tuple(identifiers)


def compare(left, right):
    """Return -1, 0 or 1; ignore valid build metadata."""
    a, pre_a = parse(left)
    b, pre_b = parse(right)
    if a != b:
        return (a > b) - (a < b)
    if bool(pre_a) != bool(pre_b):
        return -1 if pre_a else 1
    return (pre_a > pre_b) - (pre_a < pre_b)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("left")
    parser.add_argument("right")
    args = parser.parse_args()
    try:
        print(compare(args.left, args.right))
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
