#!/usr/bin/env bash
# Review the current branch with Codex, spending more reasoning only on bigger diffs.
# Usage: ./ai-review.sh [BASE_BRANCH]     (default: main)
set -euo pipefail

BASE="${1:-main}"
CODEX="npx --no-install codex"

# Count changed files between the base branch and HEAD.
changed=$(git diff --name-only "$BASE"...HEAD | wc -l | tr -d ' ')
if [ "$changed" -eq 0 ]; then
  echo "No changes against $BASE." && exit 0
elif [ "$changed" -le 5 ]; then
  effort=low
elif [ "$changed" -le 30 ]; then
  effort=medium
else
  effort=high
fi

echo "Reviewing $changed changed file(s) against $BASE with effort=$effort" >&2
$CODEX review --base "$BASE" --effort "$effort" \
  "Focus on bugs, security problems and missing tests. Skip style nits."
