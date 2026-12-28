#!/usr/bin/env bash
set -euo pipefail
work=${WORK:-work}
out=${1:-results/local}
mkdir -p "$work" "$out"
fetch() {
  [ -d "$work/$1.git" ] || git clone --quiet --bare --filter=blob:none --single-branch --branch "$3" "https://github.com/$2.git" "$work/$1.git"
}
while read -r name slug branch _; do fetch "$name" "$slug" "$branch" & done < repos.txt
wait
: > "$out/raw.jsonl"
while read -r name _ _ sha; do
  for n in 10 30 100; do python3 measure.py "$name" "$work/$name.git" "$sha" --max-files "$n" >> "$out/raw.jsonl"; done
  python3 measure.py "$name" "$work/$name.git" "$sha" --first-parent >> "$out/raw.jsonl"
done < repos.txt
python3 summarize.py "$out/raw.jsonl" | tee "$out/summary.md"
