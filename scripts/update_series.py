#!/usr/bin/env python3
"""Story Evenings: update each evening every day, building on what is already there.

    GEMINI_API_KEY=... python3 scripts/update_series.py                 # every evening in UPDATES
    GEMINI_API_KEY=... python3 scripts/update_series.py usdjpy-voices   # one
    python3 scripts/update_series.py --per 2 --dry                      # judge, but don't publish

Malik (2026-11-30): "the narrative starts to be updated daily... new information
makes some of the previous topics more relevant, or we drop some videos because
we have found a path towards what is being talked about... we are building on
top of the narrative to see a trend, and we drop what new information has made
redundant."

Each day, for each evening:
  1. take the tracker's newest videos for its story (tracking/<track>.json, from the repo),
     never ones already in the evening, dropped, or watched;
  2. watch the best few (outlets first, newest first; free-tier budget, see THREADS.md);
  3. one text-only judge call compares the new pieces with the evening as it stands and
     returns: pieces to ADD (to which episode), older pieces the new ones ECHO (more
     relevant now), pieces made REDUNDANT (dropped, with what replaced them), new TERMS
     the voices use, and the status line rewritten if the story moved;
  4. apply, keep a dated log in the series (changes, dropped, terms, quiet days),
     write library/<id>.series.json, put it into evenings.html and publish.

library/<id>.series.json is the evening's source of truth from now on: do not re-run
the original build_*.py scripts over an evening that has been updated.
"""
import base64, json, re, subprocess, sys
from datetime import datetime, timezone, date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _gemini import ApiError, Budget, DailyLimit, ask, key, payload, video_tokens  # noqa: E402
import set_watch  # noqa: E402  (its SCHEMA: the same watch every evening was built from)

ROOT = Path(__file__).resolve().parent.parent
PAGE = Path.home() / "Claude/radar-site/evenings.html"
REPO = "malikkawambwasinare-wq/narrative-radar"
arg = lambda f, d: next((sys.argv[i + 1] for i, a in enumerate(sys.argv) if a == f), d)
PER = int(arg("--per", "2"))
MODELS = [arg("--model", "gemini-3.8-flash"), "gemini-3-flash-preview", "gemini-3.6-flash", "gemini-3.5-flash-lite"]
DRY = "--dry" in sys.argv
ONLY = [a for a in sys.argv[1:] if not a.startswith("--") and a not in (str(PER), arg("--model", ""))]
TODAY = date.today().isoformat()

# evening id -> the tracker story that feeds it, and the folder its watches live in
UPDATES = {
    "usdjpy-voices": {"track": "fx-usdjpy", "watch": "usdjpy-voices"},
    "ai-maths": {"track": "ai-maths", "watch": "ai-maths"},
    "walmart-pnl": {"track": "co-walmart", "watch": "walmart-pnl"},
    "kenya-infrastructure-fund": {"track": "kenya-nif", "watch": "kenya-infrastructure-fund"},
    "fed-chair-tone": {"track": "fed-tone", "watch": "fed-chair-tone"},
    "elsa-lignos-voice": {"track": "voice-elsa-lignos", "watch": "elsa-lignos-voice"},
    "musk-consciousness": {"track": "musk-consciousness", "watch": "musk-consciousness"},
    "new-world-order": {"track": "new-world-order", "watch": "new-world-order"},
}
OUTLETS = re.compile(r"bloomberg|cnbc|reuters|wall street journal|wsj|financial times|bbc|sky news|france 24|dw news|al jazeera|"
                     r"cnn|cbs|nbc|abc news|pbs|nikkei|arirang|cna|ndtv|citizen tv|ntv|ktn|k24|capital fm|quanta|numberphile|"
                     r"yahoo finance|fox business|marketwatch|the economist|new york times|hard fork|dwarkesh|lex|all-in|prof g", re.I)
s2 = lambda t: sum(int(x) * 60 ** i for i, x in enumerate(reversed(str(t).split(":")))) if str(t).replace(":", "").isdigit() else 0
pk = lambda v: f"{v['id']}@{v.get('start', 0)}"


def gh_raw(path):
    r = subprocess.run(["gh", "api", f"repos/{REPO}/contents/{path}", "-H", "Accept: application/vnd.github.raw"],
                       capture_output=True, text=True)
    return json.loads(r.stdout) if r.returncode == 0 else None


def gh_put(local, path, msg):
    sha = subprocess.run(["gh", "api", f"repos/{REPO}/contents/{path}", "--jq", ".sha"], capture_output=True, text=True).stdout.strip()
    body = {"message": msg, "content": base64.b64encode(Path(local).read_bytes()).decode()}
    if sha:
        body["sha"] = sha
    tmp = ROOT / "watch" / ".put.json"
    tmp.write_text(json.dumps(body))
    for _ in range(3):
        r = subprocess.run(["gh", "api", "-X", "PUT", f"repos/{REPO}/contents/{path}", "--input", str(tmp), "--jq", ".commit.sha"],
                           capture_output=True, text=True)
        if r.returncode == 0:
            return r.stdout.strip()[:7]
    raise SystemExit(f"publish failed for {path}: {r.stderr[:200]}")


def load_series(sid):
    f = ROOT / "library" / f"{sid}.series.json"
    if f.exists():
        return json.loads(f.read_text())
    m = re.search(r'\n    (\{"id": "' + re.escape(sid) + r'".*?\}),?\n', PAGE.read_text())
    return json.loads(m.group(1))


def put_in_page(series):
    s = PAGE.read_text()
    s = re.sub(r'\n    \{"id": "' + re.escape(series["id"]) + r'".*', "", s)
    anchor = "  series: [\n"
    assert s.count(anchor) == 1
    PAGE.write_text(s.replace(anchor, anchor + "    " + json.dumps(series, ensure_ascii=False) + ",\n"))


def watch(v, series, folder, k, budget):
    """Watch one new video with the same schema the evening was built from (cached by id)."""
    out = ROOT / "watch" / folder / f"{v['id']}.json"
    if out.exists():
        return json.loads(out.read_text())
    prompt = (f"You are checking one NEW video for a story that is already being followed.\n"
              f"Story claim: {series['claim']}\nWhere it stands: {series.get('status', '')}\n\n"
              "Watch it and report what is actually in it. Cut it into pieces as usual, and be strict about on_subject. "
              "Timestamps must be exact to the second: a clip will open on the start you give.")
    for m in MODELS:
        try:
            r = ask(m, [{"type": "text", "text": prompt}, {"type": "video", "uri": f"https://www.youtube.com/watch?v={v['id']}"}],
                    set_watch.SCHEMA, k, budget=budget, est_tokens=video_tokens(v.get("length")))
        except DailyLimit as ex:
            if "ceiling" in str(ex):
                raise
            continue
        except ApiError as ex:
            print(f"    {m}: skipped ({ex.code})")
            continue
        d = payload(r)
        if d:
            rec = {"videoId": v["id"], "title": v["title"], "channel": v["channel"], "length": v["length"],
                   "published": v["published"], "episode": "update", "role": "daily update", "watch": d}
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(json.dumps(rec, indent=1, ensure_ascii=False))
            return rec
    return None


JUDGE = {"type": "object", "properties": {
    "add": {"type": "array", "items": {"type": "object", "properties": {
        "new": {"type": "string", "description": "key of the new piece (videoId@MM:SS)"},
        "episode": {"type": "integer", "description": "index of the episode it goes in (0-based); usually the catch-up or a camp"},
        "name": {"type": "string", "description": "our own title: what is said, under 12 words, not the YouTube title"},
        "role": {"type": "string", "description": "Speaker · job and firm, as established in the video"},
        "why": {"type": "string", "description": "what this adds that the evening did not have, one sentence"}},
        "required": ["new", "episode", "name", "role", "why"]}},
    "echo": {"type": "array", "description": "older pieces the new information repeats or confirms, so they matter more now",
        "items": {"type": "object", "properties": {
            "old": {"type": "string"}, "by": {"type": "string"}, "how": {"type": "string", "description": "one short sentence"}},
            "required": ["old", "by", "how"]}},
    "drop": {"type": "array", "description": "older pieces the new information has made redundant or out of date. Never drop a piece only because it is old; drop it when something newer says the same thing better or overtakes it",
        "items": {"type": "object", "properties": {
            "old": {"type": "string"}, "replaced_by": {"type": "string", "description": "key of the new piece, or empty"},
            "why": {"type": "string", "description": "one sentence"}},
            "required": ["old", "replaced_by", "why"]}},
    "terms": {"type": "array", "description": "words, levels or phrases the voices use that a newcomer must know, new today",
        "items": {"type": "object", "properties": {"term": {"type": "string"}, "meaning": {"type": "string"}, "who": {"type": "string"}},
                  "required": ["term", "meaning", "who"]}},
    "status": {"type": "string", "description": "the story's status paragraph, rewritten only if today's information moved it; else empty"},
    "headline": {"type": "string", "description": "what changed today, one plain sentence; if nothing did, say so"},
}, "required": ["add", "echo", "drop", "terms", "status", "headline"]}


def judge(series, new_pieces, k):
    cur = []
    for i, e in enumerate(series["eps"]):
        cur.append(f"EPISODE {i}: {e['title']} — {e.get('why', '')}")
        for v in e["videos"]:
            cur.append(f"  {pk(v)} | {v.get('published', '')} | {v.get('role', '')} | {v.get('name') or v.get('title')} | {v.get('why', '')}")
    new = [f"  {p['key']} | {p['published']} | {p['channel']} | {p['speaker']} | {p['name']} | belongs: {p['belongs']} | "
           f"on subject: {p['on_subject']} | opens: {p['opens_on'][:140]} | closes: {p['closes_on'][:140]}" for p in new_pieces]
    terms = ", ".join(t["term"] for t in series.get("terms", []))
    text = (f"You keep a video evening up to date for someone who watches it every day to follow a story.\n"
            f"Story: {series['name']}\nClaim: {series['claim']}\nStatus: {series.get('status', '')}\n\n"
            "THE EVENING AS IT STANDS (key | published | speaker | piece | why it is there):\n" + "\n".join(cur) +
            "\n\nNEW PIECES FROM TODAY'S VIDEOS:\n" + "\n".join(new) +
            f"\n\nTerms already in the glossary: {terms or 'none'}\n\n"
            "Decide, strictly:\n"
            "- ADD a new piece only if a named person with a real role says something the evening does not already have, "
            "on the story's own subject. Put it where it belongs (latest events at the END of the catch-up episode). At most 3.\n"
            "- ECHO an older piece when today's information repeats or confirms it: that makes it more relevant.\n"
            "- DROP an older piece only when a new piece overtakes it or says the same thing better and newer. "
            "Never drop the origin, never drop a voice's only piece in a 'meet the voices' episode unless that voice is replaced. At most 2.\n"
            "- TERMS: new words, levels or phrases the voices use (max 4).\n"
            "- If nothing new was said, add nothing and say so in the headline: that tells the viewer the story has settled.\n"
            f"- HEADLINE: the evening was last updated {series.get('updated', '')}. Say what is new NEWS (published since then) "
            "separately from older material newly added; never call an older video's content new.")
    for m in MODELS:
        try:
            r = ask(m, [{"type": "text", "text": text}], JUDGE, k)
        except (DailyLimit, ApiError):
            continue
        d = payload(r)
        if d:
            return d
    return None


def update(sid, cfg, k, budget):
    series = load_series(sid)
    trk = gh_raw(f"tracking/{cfg['track']}.json") or {"videos": []}
    inside = {v["id"] for e in series["eps"] for v in e["videos"]} | {d["id"] for d in series.get("dropped", [])}
    seen = set(series.get("considered", []))
    fresh = [v for v in trk["videos"] if v["id"] not in inside and v["id"] not in seen and 120 <= s2(v.get("length", "0")) <= 45 * 60]
    fresh.sort(key=lambda v: (bool(OUTLETS.search(v["channel"])), v["published"]), reverse=True)
    todo = fresh[:PER]
    print(f"{series['name']}: {len(fresh)} new on the tracker · watching {len(todo)}", flush=True)
    new_pieces, watched = [], []
    for v in todo:
        rec = watch(v, series, cfg["watch"], k, budget)
        if not rec:
            continue
        watched.append(v["id"])
        for p in rec["watch"].get("pieces", []):
            if p.get("on_subject") in ("yes", "partly") and s2(p["end"]) - s2(p["start"]) >= 15:
                new_pieces.append(p | {"key": f"{v['id']}@{p['start']}", "vid": v["id"], "channel": v["channel"],
                                       "published": v["published"][:10], "title": v["title"], "length": v["length"]})
        print(f"  watched · {v['channel'][:24]} · {v['title'][:60]}", flush=True)
    series["considered"] = sorted(seen | set(watched))
    log = {"date": TODAY, "watched": len(watched), "added": [], "echoed": [], "dropped": [], "headline": ""}
    if new_pieces:
        d = judge(series, new_pieces, k) or {"add": [], "echo": [], "drop": [], "terms": [], "status": "", "headline": ""}
        byk = {p["key"]: p for p in new_pieces}
        flat = {pk(v): (e, v) for e in series["eps"] for v in e["videos"]}
        for a in d["add"][:3]:
            p = byk.get(a["new"])
            if not p or not (0 <= a["episode"] < len(series["eps"])):
                continue
            st, en = s2(p["start"]), s2(p["end"]) + 3
            L = s2(p["length"]); en = L if 0 < L - en < 6 else en
            v = {"id": p["vid"], "title": p["title"], "channel": p["channel"], "length": p["length"], "published": p["published"],
                 "name": a["name"], "role": a["role"], "why": a["why"], "start": st, "end": en, "sells": "", "note": "", "added": TODAY}
            series["eps"][a["episode"]]["videos"].append(v)
            log["added"].append({"name": a["name"], "role": a["role"], "episode": series["eps"][a["episode"]]["title"]})
        for x in d["echo"]:
            if x["old"] in flat:
                v = flat[x["old"]][1]
                v.setdefault("echo", []).append({"date": TODAY, "how": x["how"]})
                log["echoed"].append({"name": v.get("name") or v["title"], "how": x["how"]})
        for x in d["drop"][:2]:
            if x["old"] in flat:
                e, v = flat[x["old"]]
                if len(e["videos"]) <= 1:
                    continue
                e["videos"].remove(v)
                series.setdefault("dropped", []).insert(0, {"id": v["id"], "start": v.get("start", 0), "name": v.get("name") or v["title"],
                                                           "role": v.get("role", ""), "channel": v["channel"], "dropped": TODAY, "why": x["why"]})
                log["dropped"].append({"name": v.get("name") or v["title"], "why": x["why"]})
        have = {t["term"].lower() for t in series.get("terms", [])}
        for t in d["terms"][:4]:
            if t["term"].lower() not in have:
                series.setdefault("terms", []).append(t | {"added": TODAY})
        if d["status"].strip():
            series["status"] = d["status"].strip()
        log["headline"] = d["headline"]
    moved = log["added"] or log["dropped"]
    series["quiet"] = 0 if moved else series.get("quiet", 0) + 1
    if not log["headline"]:
        log["headline"] = "No new videos on this story today." if not todo else "Nothing new was said today."
    series.setdefault("changes", []).insert(0, log)
    series["changes"] = series["changes"][:60]
    series["pieces"] = sum(len(e["videos"]) for e in series["eps"])
    series["updated"] = TODAY
    (ROOT / "library" / f"{sid}.series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False))
    print(f"  {log['headline']} (+{len(log['added'])} · echoed {len(log['echoed'])} · dropped {len(log['dropped'])} · quiet {series['quiet']} days)")
    return series, bool(moved or log["echoed"] or watched)


def main():
    k, budget = key(), Budget()
    changed = []
    for sid, cfg in UPDATES.items():
        if ONLY and sid not in ONLY:
            continue
        if not (ROOT / "library" / f"{sid}.series.json").exists() and f'"id": "{sid}"' not in PAGE.read_text():
            print(f"{sid}: not built yet, skipped"); continue
        try:
            series, did = update(sid, cfg, k, budget)
        except DailyLimit as ex:
            print(f"stopping: {ex}"); break
        put_in_page(series)
        changed.append(sid)
    if DRY or not changed:
        print("not published (dry run)" if DRY else "nothing to publish"); return
    js = max(re.findall(r"<script>(.*?)</script>", PAGE.read_text(), re.S), key=len)
    tmp = ROOT / "watch" / ".page-check.js"; tmp.write_text(js)
    if subprocess.run(["node", "--check", str(tmp)], capture_output=True).returncode:
        raise SystemExit("evenings.html no longer parses; not published")
    for sid in changed:
        gh_put(ROOT / "library" / f"{sid}.series.json", f"library/{sid}.series.json", f"Daily update: {sid} ({TODAY})")
    print("evenings.html", gh_put(PAGE, "evenings.html", f"Daily update of {len(changed)} evenings ({TODAY})"))


if __name__ == "__main__":
    main()
