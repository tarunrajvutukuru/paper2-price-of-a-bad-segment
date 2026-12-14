#!/bin/bash
# One-time maintenance (2026-12-14, before any tag exists): remove the two tool-attribution trailer lines from every commit message, remap the
# three commit hashes cited in evidence files, and force-push once. Author decision: the repo carries only the author's name.
set -euo pipefail; cd "$(dirname "$0")/.."
[ -z "$(git tag)" ] || { echo "tags exist; refusing"; exit 2; }
git filter-branch -f --msg-filter 'grep -v -e "^Co-Authored-By:" -e "^Claude-Session:" || true' -- --all > /dev/null
git log --format=%h refs/original/refs/heads/main > /tmp/old_hashes.txt; git log --format=%h main > /tmp/new_hashes.txt
[ "$(wc -l < /tmp/old_hashes.txt)" = "$(wc -l < /tmp/new_hashes.txt)" ] || { echo "hash lists differ in length"; exit 3; }
paste -d' ' /tmp/old_hashes.txt /tmp/new_hashes.txt > evidence/hash_map_2026-12-14.txt
for pair in $(paste -d: /tmp/old_hashes.txt /tmp/new_hashes.txt); do o=${pair%%:*}; n=${pair##*:}
  grep -rl "$o" evidence protocol README.md results/*.md 2>/dev/null | while read -r f; do sed -i '' "s/$o/$n/g" "$f"; done; done
echo "trailers left in history: $(git log --format=%B | grep -c "Co-Authored-By" || true)"
git add -A evidence protocol README.md results/*.md 2>/dev/null || true
git commit -q -m "History rewritten: tool-attribution trailers removed from all commit messages; cited commit hashes remapped (map in evidence/hash_map_2026-12-14.txt)"
git push -q --force origin main; git update-ref -d refs/original/refs/heads/main; git log --oneline | head -3
