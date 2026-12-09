#!/usr/bin/env bash
# Checks a PR's title and body, shows what the diff touches and the comments it adds, then opens the PR ready for review.
# Usage: open-pr.sh --title "<type(scope): subject>" --body-file <file> [--base <branch>] [--check]
#   --check  run the checks and print the diff summary, but do not open the PR
# Title: `type(scope): subject`, the scope optional.
# Body: at most 40 lines. Its `##` headings come from this list, in this order, and none is empty:
#   Why, What changed, Scope, Tradeoffs, Blast Radius, Verification
set -euo pipefail

title="" body="" base="" check=""
while (($#)); do
  case "$1" in
    --title) title="$2"; shift 2 ;;
    --body-file) body="$2"; shift 2 ;;
    --base) base="$2"; shift 2 ;;
    --check) check=1; shift ;;
    *) echo "open-pr.sh: unknown argument $1" >&2; exit 2 ;;
  esac
done
[[ -n "$title" && -f "$body" ]] || { sed -n 2,8p "$0" >&2; exit 2; }

fail=0
problem() { echo "problem: $*" >&2; fail=1; }

[[ "$title" =~ ^[a-z]+(\([a-z0-9._/-]+\))?!?:\ [^\ ] ]] || problem "title must look like 'type(scope): subject', got: $title"

lines=$(wc -l < "$body")
((lines <= 40)) || problem "body has $lines lines; keep it to 40 and put logs or long tables in a file or a PR comment"

order=("Why" "What changed" "Scope" "Tradeoffs" "Blast Radius" "Verification")
last=-1 heading="" filled=1
while IFS= read -r line; do
  if [[ "$line" == "## "* ]]; then
    ((filled)) || problem "## $heading is empty; drop it"
    heading="${line#\#\# }" filled=0 found=-1
    for i in "${!order[@]}"; do [[ "${order[$i]}" == "$heading" ]] && found=$i; done
    if ((found < 0)); then problem "## $heading is not one of: ${order[*]}"
    elif ((found <= last)); then problem "## $heading is out of order; use: ${order[*]}"
    else last=$found; fi
  elif [[ -n "${line// }" ]]; then filled=1; fi
done < "$body"
((filled)) || problem "## $heading is empty; drop it"
((last >= 0)) || problem "body has none of the headings: ${order[*]}"

if [[ -z "$base" ]]; then
  base=$(git symbolic-ref --quiet --short refs/remotes/origin/HEAD 2>/dev/null || true)
  base=${base#origin/}
  [[ -n "$base" ]] || base=main
fi
range="$base...HEAD"
git rev-parse --verify --quiet "$base" >/dev/null || range="origin/$base...HEAD"

echo "Files changed against $base, by top-level folder (one topic per PR):"
git diff --name-only "$range" | awk -F/ '{print (NF > 1 ? $1 "/" : $0)}' | sort | uniq -c
added=$(git diff -U0 "$range" -- . ':(exclude)*.md' \
  | grep -E '^\+[[:space:]]*(#[^!]|//|/\*|\*[[:space:]]|<!--|--[[:space:]])' | grep -v '^+++' || true)
if [[ -n "$added" ]]; then
  echo "Comments this diff adds. Keep only those that state a constraint the code cannot show:"
  echo "$added"
fi

((fail == 0)) || exit 1
[[ -z "$check" ]] || { echo "checks passed"; exit 0; }
gh pr create --title "$title" --body-file "$body" --base "$base"
