#!/bin/bash
# One-time maintenance (2026-12-14, before the freeze tag; run once on 2026-12-14 18:49 ET, finished by hand after the map-file bug noted below was fixed): remove the two tool-attribution trailer lines from every commit message, remap the
# three commit hashes cited in evidence files, and force-push once. Author decision: the repo carries only the author's name.
set -euo pipefail; cd "$(dirname "$0")/.."
TAG="prefreeze-baseline-2026-12-06"   # the only tag allowed to exist: a pre-freeze organisational marker, carried across (logged)
[ "$(git tag)" = "$TAG" ] || { echo "unexpected tags: $(git tag | tr '\n' ' '); refusing"; exit 2; }
TAG_OLD=$(git rev-parse --short "$TAG^{commit}"); TAG_MSG=$(git tag -n1 "$TAG" | sed "s/^$TAG *//"); git tag -d "$TAG" > /dev/null
# trailer keys removed: the co-author trailer and the tool session trailer (named generically here so the tree stays free of tool names)
KEYS='^Co-Authored-By:|^[A-Za-z]+-Session:'
git filter-branch -f --msg-filter "grep -v -E '$KEYS' || true" -- --all > /dev/null
git log --format=%h refs/original/refs/heads/main > /tmp/old_hashes.txt; git log --format=%h main > /tmp/new_hashes.txt
[ "$(wc -l < /tmp/old_hashes.txt)" = "$(wc -l < /tmp/new_hashes.txt)" ] || { echo "hash lists differ in length"; exit 3; }
paste -d' ' /tmp/old_hashes.txt /tmp/new_hashes.txt > /tmp/hash_map.txt   # kept outside evidence/ until the remap loop is done (it would rewrite the map itself)
for pair in $(paste -d: /tmp/old_hashes.txt /tmp/new_hashes.txt); do o=${pair%%:*}; n=${pair##*:}
  grep -rl "$o" evidence protocol README.md results/*.md 2>/dev/null | while read -r f; do sed -i '' "s/$o/$n/g" "$f"; done; done
cp /tmp/hash_map.txt evidence/hash_map_2026-12-14.txt; TAG_NEW=$(grep "^$TAG_OLD " evidence/hash_map_2026-12-14.txt | cut -d" " -f2); git tag -a "$TAG" "$TAG_NEW" -m "$TAG_MSG"; echo "tag $TAG: $TAG_OLD -> $TAG_NEW"
echo "trailers left in history: $(git log --format=%B | grep -c "Co-Authored-By" || true)"
git add -A evidence protocol README.md results/*.md 2>/dev/null || true
git commit -q -m "History rewritten: tool-attribution trailers removed from all commit messages; cited commit hashes remapped (map in evidence/hash_map_2026-12-14.txt)"
git push -q --force origin main; git push -q --force origin "refs/tags/$TAG"; git update-ref -d refs/original/refs/heads/main; git log --oneline | head -3
