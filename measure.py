"""How often do two business areas change in the same commit?

usage: measure.py <name> <bare clone> <commit> [--max-files N] [--first-parent]
One file belongs to at most one area. Promotion wins over warehouse, and both win over order and catalog.
"""
import argparse
import collections
import json
import re
import subprocess

SINCE, UNTIL = "2022-12-28T00:00:00Z", "2026-12-28T00:00:00Z"
AREAS = ["promotion", "order", "catalog", "warehouse"]
# Checked in this order inside one directory name (CatalogInventory is warehouse, CatalogRule is promotion).
WORDS = [
    ("promotion", {"promotion", "discount", "voucher", "coupon", "rule"}),
    ("warehouse", {"inventory", "warehouse", "stock"}),
    ("order", {"order", "cart", "checkout", "quote", "sale"}),
    ("catalog", {"product", "catalog", "variant"}),
]
# "rule" alone is too broad: it counts only next to one of these words (CartRule, SalesRule, CatalogRule).
RULE_NEEDS = {"cart", "sale", "catalog"}
# Tests, database migrations, translations, documents, generated code and front ends are not counted.
SKIP = re.compile(
    r"(^|/)(tests?|__tests__|integration-tests|spec|features|behat|migrations?|locales?|translations?|i18n|lang|docs?|www|"
    r"changelog|dashboard|admin-ui|administration|storefront|ui|benchmarks?|fixtures?|cassettes|resources|view)(/|$)"
    r"|\.(md|po|snap|json|lock|xlf|csv|graphql)$|_test\.|\.test\.|\.spec\.|test\.php$",
    re.I,
)


def tokens(name):
    parts = re.findall(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+|\d+", name)
    return {p.lower().removesuffix("s") for p in parts}


def word_area(name):
    t = tokens(name)
    for key, words in WORDS:
        hit = t & words
        if hit and not (hit == {"rule"} and not (t & RULE_NEEDS)):
            return key
    return None


def area(path):
    if SKIP.search(path):
        return None
    found = [x for x in map(word_area, path.split("/")[:-1]) if x]
    # A cart folder inside promotion stays promotion, so the two areas are never counted together by layout alone.
    for key in ("promotion", "warehouse"):
        if key in found:
            return key
    return found[-1] if found else None


def commits(repo, sha, first_parent):
    cmd = ["git", "-C", repo, "log", sha, f"--since={SINCE}", f"--until={UNTIL}", "--name-only", "--no-renames", "--format=%x00%H%x09%s"]
    cmd += ["--first-parent", "-m"] if first_parent else ["--no-merges"]
    out = subprocess.run(cmd, capture_output=True, text=True, check=True, errors="replace").stdout
    for block in out.split("\0")[1:]:
        head, *files = block.split("\n")
        h, _, subject = head.partition("\t")
        yield h, subject, [f for f in files if f]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("name")
    p.add_argument("repo")
    p.add_argument("sha")
    p.add_argument("--max-files", type=int, default=30)
    p.add_argument("--first-parent", action="store_true")
    p.add_argument("--list", default="")
    a = p.parse_args()
    solo, both, touched, total, large = collections.Counter(), collections.Counter(), collections.Counter(), 0, 0
    listed = []
    for h, subject, files in commits(a.repo, a.sha, a.first_parent):
        found = {x for x in map(area, files) if x}
        if not found:
            continue
        if len(files) > a.max_files:
            large += 1
            continue
        total += 1
        touched[len(found)] += 1
        for x in found:
            solo[x] += 1
            for y in found - {x}:
                both[x, y] += 1
        if a.list and set(a.list.split(",")) <= found:
            listed.append([h, subject])
    print(json.dumps({
        "name": a.name, "sha": a.sha, "since": SINCE, "until": UNTIL, "maxFiles": a.max_files,
        "unit": "first-parent" if a.first_parent else "commit", "commits": total, "skippedLarge": large,
        "areasTouched": {str(k): touched[k] for k in range(1, 5)},
        "touching": {x: solo[x] for x in AREAS},
        "together": {f"{x}>{y}": both[x, y] for x in AREAS for y in AREAS if x != y},
        **({"list": listed} if a.list else {}),
    }))


if __name__ == "__main__":
    main()
