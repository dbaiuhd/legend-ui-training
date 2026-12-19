"""Offline checks for the text filters, not a model or image evaluation."""

import argparse
import json
from pathlib import Path
import re

import yaml


HERE = Path(__file__).resolve().parent


def matches(case, text):
    for group in case["judge"]["success"]:
        for mode, rules in group.items():
            if mode == "output_matches":
                test = lambda pattern: re.search(pattern, text) is not None
            elif mode == "output_contains":
                test = text.__contains__
            else:
                raise ValueError(mode)
            if rules.keys() - {"all", "any", "not"}:
                raise ValueError(rules)
            if not all(map(test, rules.get("all", []))):
                return False
            if "any" in rules and not any(map(test, rules["any"])):
                return False
            if any(map(test, rules.get("not", []))):
                return False
    return True


def samples(row):
    for name in ("good", "alternate"):
        if name in row:
            yield name, row[name], True
    if "legacy" in row:
        yield "legacy", row["legacy"], False
    for old, new in row["mutations"]:
        if row["good"].count(old) != 1 or old == new:
            raise ValueError(f"Bad mutation: {old} -> {new}")
        yield f"{old} -> {new}", row["good"].replace(old, new), False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=HERE.parent,
                        help="Skill root whose YAML filters should be checked")
    args = parser.parse_args()
    fixtures = json.loads((HERE / "rule_samples.json").read_text("utf-8"))
    config = yaml.safe_load((args.root / "evals/eval.yaml").read_text("utf-8"))
    count = {"positive": 0, "legacy": 0, "mutation": 0}
    failures = dict.fromkeys(count, 0)
    for filename in config["cases"]["files"]:
        case = yaml.safe_load((args.root / filename).read_text("utf-8"))
        for name, text, expected in samples(fixtures.pop(case["id"])):
            kind = "positive" if expected else "legacy" if name == "legacy" else "mutation"
            count[kind] += 1
            if matches(case, text) != expected:
                failures[kind] += 1
                print(case["id"], "missed" if expected else "accepted", name)
    if fixtures:
        raise ValueError(f"Unconfigured cases: {list(fixtures)}")
    for kind, total in count.items():
        print(f"{kind}: {total - failures[kind]}/{total} as expected")
    return int(any(failures.values()))


if __name__ == "__main__":
    raise SystemExit(main())
