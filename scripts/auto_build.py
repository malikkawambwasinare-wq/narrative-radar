#!/usr/bin/env python3
"""Finish queued narratives unattended (called by daily.sh after the watching).

watch/.auto-build lines: "<set-id> <builder script>". When every video in library/<set-id>.json
has a watch, run the builder, check the page parses, publish the page and the series file, log
it to watch/auto-build.log, and drop the line (and the set from watch/.pending-builds).
"""
import json, re, subprocess, sys
from datetime import datetime
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PAGE = Path.home() / "Claude/radar-site/evenings.html"
sys.argv = ["x"]; sys.path.insert(0, str(ROOT / "scripts"))
import update_series as U  # noqa: E402

q = ROOT / "watch/.auto-build"
lines = [l.split() for l in q.read_text().splitlines() if l.strip()] if q.exists() else []
keep, log = [], ROOT / "watch/auto-build.log"
for sid, builder in lines:
    want = [v["videoId"] for e in json.loads((ROOT / f"library/{sid}.json").read_text())["episodes"] for v in e["videos"]]
    have = [v for v in want if (ROOT / f"watch/{sid}/{v}.json").exists()]
    if len(have) < len(want):
        print(f"{sid}: {len(have)} of {len(want)} watched, waiting"); keep.append(f"{sid} {builder}"); continue
    r = subprocess.run(["python3", builder], cwd=ROOT, capture_output=True, text=True)
    js = max(re.findall(r"<script>(.*?)</script>", PAGE.read_text(), re.S), key=len)
    (ROOT / "watch/.page-check.js").write_text(js)
    if r.returncode or subprocess.run(["node", "--check", str(ROOT / "watch/.page-check.js")], capture_output=True).returncode:
        print(f"{sid}: build failed, kept in queue\n{r.stdout[-400:]}{r.stderr[-400:]}"); keep.append(f"{sid} {builder}"); continue
    U.gh_put(ROOT / f"library/{sid}.series.json", f"library/{sid}.series.json", f"Evening built unattended: {sid}")
    U.gh_put(PAGE, "evenings.html", f"Evening built unattended: {sid}")
    with log.open("a") as f: f.write(f"{datetime.now():%Y-%m-%d %H:%M} built and published {sid}: {r.stdout.splitlines()[0] if r.stdout else ''}\n")
    pb = ROOT / "watch/.pending-builds"
    if pb.exists(): pb.write_text("".join(l + "\n" for l in pb.read_text().split() if l != sid))
    print(f"{sid}: built and published")
q.write_text("".join(l + "\n" for l in keep))
