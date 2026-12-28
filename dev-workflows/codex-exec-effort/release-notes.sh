#!/usr/bin/env bash
# Draft release notes from the commits since the last tag. Codex runs read-only,
# with web search off, and writes only its final message to release-notes.md.
# Usage: ./release-notes.sh
set -euo pipefail

LAST_TAG=$(git describe --tags --abbrev=0 2>/dev/null || git rev-list --max-parents=0 HEAD)

npx --no-install codex exec \
  --sandbox read-only \
  --web-search disabled \
  --effort low \
  --output-last-message release-notes.md \
  "Read 'git log $LAST_TAG..HEAD' and write user-facing release notes in Markdown:
   a one-line summary, then sections Added, Changed, Fixed. Leave out internal refactors."

echo "Wrote release-notes.md (commits since $LAST_TAG)" >&2
