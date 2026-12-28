"""Print the table and apply the rule written in README.md."""
import json
import sys

rows = [json.loads(line) for line in open(sys.argv[1])]


def share(r, x, y):
    n = r["touching"][x]
    return 100 * r["together"][f"{x}>{y}"] / n if n else 0.0


for key in sorted({(r["unit"], r["maxFiles"]) for r in rows}):
    part = [r for r in rows if (r["unit"], r["maxFiles"]) == key]
    print(f"\n### unit={key[0]}, at most {key[1]} files\n")
    print("| repository | commits | promotion → order | catalog → order | warehouse → order | promotion → warehouse | promotion → catalog | rule |")
    print("| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |")
    held = usable = 0
    for r in part:
        t, po, co = r["touching"], share(r, "promotion", "order"), share(r, "catalog", "order")
        ok = t["promotion"] >= 20 and t["catalog"] >= 20
        verdict = "too few" if not ok else ("holds" if po - co >= 10 else "does not hold")
        if ok and r["name"] != "saleor":
            usable += 1
            held += verdict == "holds"
        cells = [f"{share(r, x, y):.0f}% ({r['together'][x + '>' + y]}/{t[x]})" for x, y in
                 [("promotion", "order"), ("catalog", "order"), ("warehouse", "order"), ("promotion", "warehouse"), ("promotion", "catalog")]]
        print(f"| {r['name']} | {r['commits']} | " + " | ".join(cells) + f" | {verdict} |")
    print(f"\nHolds in {held} of {usable} usable repositories (Saleor not counted).")
