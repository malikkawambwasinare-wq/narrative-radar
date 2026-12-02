#!/bin/bash
# Story Evenings, every morning (LaunchAgent com.malik.storyevenings.daily, 08:30).
# The tracker runs first in GitHub Actions (07:15 New York). This then:
#   1. pulls the tracker's files, 2. cuts desk moments (companies + focus tracks),
#   3. updates every evening (add / echo / drop / terms), and publishes.
# Free tier: about 15 + 8 watches, under our ceiling of 30 (THREADS.md).
set -u
cd /Users/malikkawambwa/Claude/narrative-work || exit 1
export PATH=/usr/local/bin:/opt/homebrew/bin:/usr/bin:/bin
export GEMINI_API_KEY="$(tr -d '\n' < .secrets/gemini-api-key)"
R=malikkawambwasinare-wq/narrative-radar
# Fires at several times (the Mac may be asleep at 08:30); runs once a day.
[ -f "watch/.daily-done-$(date +%F)" ] && exit 0
echo "== $(date)"
for f in $(gh api repos/$R/contents/tracking --jq '.[] | select(.name | endswith(".json")) | .name'); do
  gh api "repos/$R/contents/tracking/$f" -H "Accept: application/vnd.github.raw" > "tracking/.$f.tmp" && mv "tracking/.$f.tmp" "tracking/$f"
done
echo "-- desk moments"
# A one-day hold (watch/.hold-moments-YYYY-MM-DD) frees the budget for a new evening.
if [ -f "watch/.hold-moments-$(date +%F)" ]; then echo "held today"; else
python3 scripts/moments.py --per 3
fi
python3 -c "import sys; sys.argv=['x']; sys.path.insert(0,'scripts'); import update_series as U; print('moments.json', U.gh_put('tracking/moments.json','tracking/moments.json','Desk moments (daily)'))"
echo "-- pending builds (watched before the evenings, so a new narrative finishes first)"
for set in $(cat watch/.pending-builds 2>/dev/null); do
  for m in gemini-3.8-flash gemini-3-flash-preview gemini-3.6-flash gemini-3.5-flash-lite; do python3 scripts/set_watch.py "$set" --model $m | tail -3; done
done
echo "-- finish fully watched narratives"
python3 scripts/auto_build.py
echo "-- evenings"
python3 scripts/update_series.py --per 2
touch "watch/.daily-done-$(date +%F)"
echo "== done $(date)"
