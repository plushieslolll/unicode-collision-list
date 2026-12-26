"""Group distinct names that collide after NFC normalization and Unicode case folding. Supply one name per line."""
import argparse
import json
import sys


def transform(text):
    import unicodedata
    groups = {}
    for name in dict.fromkeys(text.splitlines()):
        key = unicodedata.normalize("NFC", name.casefold())
        groups.setdefault(key, []).append(name)
    return [group for group in groups.values() if len(group)>1]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=argparse.FileType("r", encoding="utf-8"),
                        default=sys.stdin, help="UTF-8 file (default: stdin)")
    args = parser.parse_args()
    try:
        result = transform(args.file.read())
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, TypeError, KeyError, OSError, OverflowError) as exc:
        parser.error(str(exc))
