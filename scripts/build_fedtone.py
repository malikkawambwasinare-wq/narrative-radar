#!/usr/bin/env python3
"""Build "Reading the Fed chair's tone" and insert it into evenings.html.

Shape (Malik, 2026-12-01): one episode per meeting, two blocks each:
  1. the chair at the FOMC: only his moments with a hawkish or dovish tone, tagged (verdict pill);
  2. market reaction coverage: voices on what indices, currencies, commodities and yields did.
No previews or lesson episodes. Reaction clips not yet watched are skipped and noted.
"""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PAGE = Path.home() / "Claude/radar-site/evenings.html"
W = {json.loads(f.read_text())["videoId"]: json.loads(f.read_text()) for f in (ROOT / "watch/fed-chair-tone").glob("*.json")}
s2 = lambda t: sum(int(x) * 60 ** i for i, x in enumerate(reversed(t.split(":"))))
WARSH = "Kevin Warsh · Fed chair"
MISSING = []


def S(vid, a, b, name, role, why, tone, pre=1, post=3):
    if vid not in W:
        MISSING.append(vid); return None
    d = W[vid]; L = s2(d["length"])
    return {"id": vid, "title": d["title"], "channel": d["channel"], "length": d["length"], "published": d["published"][:10],
            "name": name, "role": role, "why": why, "verdict": tone, "start": max(0, s2(a) - pre), "end": min(L, s2(b) + post),
            "sells": "", "note": ""}


def R(vid, name, role, why, pick=None):
    """A market-reaction piece: the first on-subject piece of the watch (or the one starting at `pick`)."""
    if vid not in W:
        MISSING.append(vid); return None
    ps = [p for p in W[vid]["watch"].get("pieces", []) if p.get("on_subject") == "yes" and (pick is None or p["start"] == pick)]
    if not ps:
        return None
    p = ps[0]
    return S(vid, p["start"], p["end"], name, role, why, "Market reaction", pre=0)


H, D, B = "Hawkish", "Dovish", "Balanced"
eps = [
 {"n": "Meeting 1", "title": "17 June · Warsh's first meeting · hold at 3.50-3.75%",
  "why": "The chair first, tone tagged on each clip; then what the market did.",
  "videos": [
   S("fR7oZvlk_eY", "02:28", "02:39", "\"Unambiguous and unanimous. This committee will deliver price stability\"", WARSH, "No hedging words.", H),
   S("fR7oZvlk_eY", "03:25", "04:20", "Forward guidance is gone", WARSH, "No promises about the path: every meeting is live.", H, pre=0),
   S("fR7oZvlk_eY", "10:57", "11:13", "\"Inflation is a choice. You bet it is\"", WARSH, "The Fed owns inflation, so it must act.", H),
   S("fR7oZvlk_eY", "13:33", "13:58", "Projections \"in pencil, with large erasers\"", WARSH, "Admits uncertainty: no fixed path either way.", B),
   S("fR7oZvlk_eY", "21:05", "21:28", "\"Strong growth, low prices and strong employment can be compatible\"", WARSH, "The softest line: no recession needed.", D),
   S("MQlrQ-GpPlk", "00:00", "02:30", "Reaction: a hold, 9 of 18 officials pencil in a hike, and the bond market's read", "Tom White · Schwab Network, senior options contributor",
     "How yields took the new chair's first words.", "Market reaction", pre=0),
 ]},
 {"n": "Meeting 2", "title": "29 July · hold, 9-3 vote",
  "why": "The chair first, tone tagged; then the reaction: long-term yields at a 19-year high, tech earnings lifting stocks, and the dollar.",
  "videos": [
   S("r4TBMRxMqi0", "01:02", "01:08", "\"The committee remains resolute... we will deliver price stability\"", WARSH, "Resolve, said flatly.", H, pre=2),
   S("r4TBMRxMqi0", "01:43", "01:54", "\"There is no soft inflation target. Only a target, and it's 2%\"", WARSH, "No tolerance for inflation a bit above 2%.", H),
   S("r4TBMRxMqi0", "02:15", "02:24", "\"This Fed will not waver\"", WARSH, "", H),
   S("r4TBMRxMqi0", "03:34", "03:50", "Markets now react to the data, not to us, and that's healthy", WARSH, "Hands the work to the data.", B),
   S("r4TBMRxMqi0", "04:11", "04:22", "\"We will not hesitate to act\"", WARSH, "The hike signal inside a hold.", H),
   S("r4TBMRxMqi0", "04:32", "05:17", "The AI investment boom", WARSH, "Growth from investment, not overheating: the softer side.", D, pre=0),
   R("sFtbuWPhFbY", "Reaction: bond yields at a 19-year high, tech earnings lift stocks", "Bloomberg Brief, 30 July",
     "The morning after: where yields, stocks and the dollar went."),
   S("fYBVrujNnJk", "00:04", "00:59", "Reaction: yields up, the dollar dives, \"behind the curve\"", "Tim Seymour · CNBC Fast Money trader",
     "Rising yields with a falling dollar: the market doubting the Fed.", "Market reaction", pre=0),
   S("fYBVrujNnJk", "01:00", "02:04", "Reaction: \"He's happy with the long end higher. It's doing the work\"", "Karen Finerman · Metropolitan Capital co-founder, CNBC Fast Money",
     "Higher 10-year yields tighten money without a hike.", "Market reaction", pre=0),
 ]},
 {"n": "Speech", "title": "28 August · Jackson Hole speech",
  "why": "His big speech of the year. The chair first; then how real yields, the dollar and crypto repriced.",
  "videos": [
   R("iLpSvNQoPR0", "The Jackson Hole speech: the firmest passage", WARSH, "Read as more hawkish than expected."),
   R("scUFgXNt6vg", "Reaction: the hawkish message lands, real yields lead the bond moves", "Bloomberg", "Which part of the yield curve moved, and why."),
   S("88ivoS276TE", "00:18", "01:52", "Reaction: what made it hawkish, and how markets repriced", "Cooper Howard · Schwab, director of fixed income research",
     "", "Market reaction", pre=0),
   S("88ivoS276TE", "02:11", "04:31", "Reaction: crypto after the speech", "Jim Ferraioli · Schwab, director of crypto research", "", "Market reaction", pre=0),
   S("Me5NTxAuasc", "00:58", "03:03", "Reaction: \"more hawkish than expected\", and the odds of a September hike", "Colin Martin · Schwab, director and fixed income strategist",
     "", "Market reaction", pre=0),
 ]},
 {"n": "Meeting 3", "title": "16 September · first hike in three years · +0.25%, unanimous",
  "why": "The chair first, tone tagged; then stocks, the yen and oil after the hike.",
  "videos": [
   S("ELU3u2Ny7r0", "02:55", "03:01", "\"Inflation is too high and has been for too long\"", WARSH, "The plainest possible sentence.", H, pre=3),
   S("ELU3u2Ny7r0", "07:44", "07:53", "\"We can't affect any individual price\", like oil or groceries", WARSH, "The limits of the Fed: a softer note.", D, pre=2),
   S("ELU3u2Ny7r0", "08:03", "09:13", "No forward guidance, again", WARSH, "He won't say this is the last hike.", H, pre=0),
   S("ELU3u2Ny7r0", "14:52", "15:20", "The neutral rate is \"an academic concept\"", WARSH, "Won't say how high is high enough.", B),
   S("ELU3u2Ny7r0", "16:14", "16:26", "\"Data point dependency is a dangerous preoccupation\"", WARSH, "One soft report won't stop him.", H),
   S("ELU3u2Ny7r0", "19:03", "19:10", "\"Inflation's a choice, and today we took a step\"", WARSH, "", H, pre=2),
   S("OfLv1WoipOM", "00:00", "01:45", "Reaction: 25 basis points, unanimous", "Tom White · Schwab Network, senior options contributor",
     "What surprised the market: no dissent.", "Market reaction", pre=0),
   R("OT4SkwAbsxE", "Reaction: the hike, and fears of an oil shock", "BBC News", "Oil and the global picture on hike day."),
   R("lL7WFIpgyoA", "Reaction: the yen in a hawkish central bank week", "Bloomberg", "Currencies after the Fed and the Bank of Japan."),
   R("E1jayUe-ATw", "Reaction: two more hikes \"very likely\", and stocks", "Schwab Network", "A week later: what stocks and rate bets priced in."),
 ]},
 {"n": "Meeting 4", "title": "28 October · hold at 3.75-4.00%, two wanted a hike",
  "why": "The chair first, tone tagged; then the next morning's market wrap.",
  "videos": [
   S("hs8YWtNQQ40", "02:32", "02:46", "\"Inflation above our objective for close to six years\"", WARSH, "He counts the years: holding is not relaxing.", H),
   S("hs8YWtNQQ40", "02:55", "03:07", "September's hike \"has already begun to tighten\" conditions", WARSH, "Why he can wait: the softer side of the hold.", D),
   S("hs8YWtNQQ40", "03:13", "03:31", "\"Unwilling and unable to call them tight\"", WARSH, "Conditions not tight yet, but moving the right way.", B),
   S("hs8YWtNQQ40", "07:29", "07:50", "\"Quashing inflation is not about a fixed date on a calendar\"", WARSH, "Refuses a date: every meeting stays live.", H),
   R("ByVBGZCGkvw", "Reaction: the morning after the hold", "Bloomberg Brief, 29 October", "Stocks, yields and the dollar after the hold."),
 ]},
]
for e in eps:
    e["videos"] = [v for v in e["videos"] if v]
eps = [e for e in eps if e["videos"]]

terms = [
 {"term": "Hawkish / dovish", "meaning": "Hawkish = leaning towards higher rates to fight inflation; dovish = leaning towards lower rates to support growth and jobs.", "who": "Everyone"},
 {"term": "Inflation is a choice", "meaning": "Warsh's signature line: tolerating inflation is a decision. Said = hawkish.", "who": "Kevin Warsh"},
 {"term": "No soft target", "meaning": "He will not accept inflation a little above 2% for long.", "who": "Kevin Warsh"},
 {"term": "Forward guidance (dropped)", "meaning": "Promises about future rates. Without them every meeting can bring a move.", "who": "Kevin Warsh"},
 {"term": "Data point dependency", "meaning": "Reacting to each data release. He calls it dangerous: one soft report won't stop him.", "who": "Kevin Warsh"},
 {"term": "Behind the curve", "meaning": "The market thinks the Fed acts too slowly; often seen as rising yields with a falling dollar.", "who": "Tim Seymour, CNBC"},
 {"term": "The long end doing the work", "meaning": "Higher 10-year yields tighten money without a hike; a chair who welcomes them is being firm.", "who": "Karen Finerman, CNBC"},
 {"term": "Real yields", "meaning": "Yields after inflation. When they lead the move, markets believe the Fed will stay tight.", "who": "Bloomberg"},
]
for t in terms: t["added"] = "2026-12-01"

n = sum(len(e["videos"]) for e in eps)
pending = sorted(set(MISSING))
series = {"id": "fed-chair-tone", "cat": "money", "region": "world", "g": "g4", "glow": "rgba(80,120,200,.4)", "shelf": True,
  "name": "Reading the Fed chair's tone",
  "stance": "Tracked",
  "status": "Each meeting: Kevin Warsh's moments tagged hawkish, dovish or balanced, then the market reaction. Warsh has chaired since June 2026: hold in June and July, a hawkish Jackson Hole speech in August, the first hike in three years on 16 September, a hold on 28 October with two officials wanting a hike. Next: 9 December." +
    (f" Still being watched: {len(pending)} clips (the Jackson Hole speech and market-reaction coverage); they are added as they arrive." if pending else "") + " Tracked daily.",
  "claim": "Warsh signals in plain, unhedged sentences; the market answers through yields, the dollar, stocks and commodities.",
  "born": 2026, "watched": len(W), "eps": eps, "terms": terms,
  "deeper": [
   {"id": "fR7oZvlk_eY", "start": 1127, "end": 1260, "channel": "Federal Reserve", "label": "Real-time data against history", "why": "Warsh on why he reads trends, not single reports"},
   {"id": "r4TBMRxMqi0", "start": 340, "end": 443, "channel": "Federal Reserve", "label": "The four questions facing the Fed", "why": "His own framework, from the July statement"},
  ],
  "debate": {"statement": "Are his words doing the work, or is the Fed behind the curve?", "camps": ["His words are working", "Behind the curve"]},
  "pieces": n, "updated": "2026-12-01"}
(ROOT / "library/fed-chair-tone.series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False))
s = PAGE.read_text()
s = re.sub(r'\n    \{"id": "fed-chair-tone".*', "", s)
anchor = "  series: [\n"
assert s.count(anchor) == 1
PAGE.write_text(s.replace(anchor, anchor + "    " + json.dumps(series, ensure_ascii=False) + ",\n"))
print(n, "pieces,", round(sum(v["end"] - v["start"] for e in eps for v in e["videos"]) / 60), "min; waiting on", pending)
for e in eps: print(" ", e["title"], len(e["videos"]))
