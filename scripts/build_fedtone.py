#!/usr/bin/env python3
"""Build "Reading the Fed chair's tone" from watch/fed-chair-tone and insert it into evenings.html.

Malik (2026-11-30): learn to read the chair's tone by watching the moments he was firmest,
meeting by meeting, with voices before and after on how prices reacted. Chair moments use the
watch's soundbites (on camera, word for word), padded so no word is cut.
After this first build the evening is kept current by scripts/update_series.py.
"""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PAGE = Path.home() / "Claude/radar-site/evenings.html"
W = {json.loads(f.read_text())["videoId"]: json.loads(f.read_text()) for f in (ROOT / "watch/fed-chair-tone").glob("*.json")}
s2 = lambda t: sum(int(x) * 60 ** i for i, x in enumerate(reversed(t.split(":"))))


def S(vid, a, b, name, role, why, camp=None, pre=1, post=3):
    d = W[vid]
    L = s2(d["length"]); st = max(0, s2(a) - pre); en = min(L, s2(b) + post)
    v = {"id": vid, "title": d["title"], "channel": d["channel"], "length": d["length"], "published": d["published"][:10],
         "name": name, "role": role, "why": why, "start": st, "end": en, "sells": "", "note": ""}
    if camp: v["camp"] = camp
    return v


WARSH = "Kevin Warsh · Fed chair (from June 2026)"
eps = [
 {"n": "Episode 1", "title": "Before Warsh: who would replace Powell (Dec 2025)",
  "why": "December 2025: the White House wants a chair who will cut. The market is pricing cuts at almost every meeting, and Powell is pushing back. Keep this in mind: everything Warsh says later is heard against it.",
  "videos": [
   S("gTRrz3drbf8", "01:10", "01:38", "\"He wants that person to advocate for cutting rates\"", "Kathy Jones · Schwab, chief fixed income strategist",
     "The fear at the start: a chair chosen to cut, not to fight inflation."),
   S("gTRrz3drbf8", "04:33", "05:07", "Markets priced 90% odds of cuts; Powell shot that down", "Liz Ann Sonders · Schwab, chief investment strategist",
     "What the market expected before the new chair arrived."),
 ]},
 {"n": "Episode 2", "title": "17 June: Warsh's first meeting (hold)",
  "why": "He holds rates, but the words are the news: unanimous, price stability, inflation is a choice, and no more promises about the path (forward guidance).",
  "videos": [
   S("fR7oZvlk_eY", "02:28", "02:39", "\"Unambiguous and unanimous. This committee will deliver price stability\"", WARSH,
     "Firm marker 1: 'unanimous' plus 'will deliver'. No hedging words."),
   S("fR7oZvlk_eY", "10:57", "11:13", "\"Inflation is a choice. You bet it is\"", WARSH,
     "Firm marker 2: he makes inflation the Fed's responsibility, so the Fed must act."),
   S("fR7oZvlk_eY", "03:08", "05:03", "Why he is dropping forward guidance", WARSH,
     "Firm marker 3: no promises about the path means any meeting can bring a hike.", pre=0, post=3),
   S("MQlrQ-GpPlk", "00:00", "01:17", "After: 9 of 18 officials now pencil in a hike", "Tom White · Schwab Network, senior options contributor",
     "How the bond market read it: the 'dots' moved towards a hike.", pre=0),
   S("MQlrQ-GpPlk", "02:31", "02:55", "After: \"The hawk returns\"", "Schwab Network anchor",
     "The question the market asked next: how hawkish will he be?"),
 ]},
 {"n": "Episode 3", "title": "29 July: the second hold, firmer words",
  "why": "Before: strategists expect a hawkish script to build credibility. During: 'no soft target', 'will not waver', 'will not hesitate'. After: yields up, the dollar down, and some say the Fed is behind the curve.",
  "videos": [
   S("rxHNG2JC49U", "00:43", "01:12", "Before: \"Expect another hawkish tone\"", "Chris Turner · ING, head of markets",
     "What the market expected him to say, and why."),
   S("r4TBMRxMqi0", "01:43", "01:54", "\"There is no soft inflation target. Only a target, and it's 2%\"", WARSH,
     "Firm marker: he shuts the door on tolerating inflation a bit above 2%."),
   S("r4TBMRxMqi0", "02:15", "02:24", "\"This Fed will not waver\"", WARSH, "Firm marker: resolve, said flatly."),
   S("r4TBMRxMqi0", "04:11", "04:22", "\"We will not hesitate to act\"", WARSH,
     "The hike signal hidden in a hold: 'where necessary and appropriate'."),
   S("fYBVrujNnJk", "00:04", "00:59", "After: yields up, the dollar dives, \"behind the curve\"", "Tim Seymour · CNBC Fast Money trader",
     "How prices reacted: the market doubted the words would be enough.", pre=0,
     camp={"position": "Behind the curve", "watch_for": "Yields rising while the dollar falls."}),
 ]},
 {"n": "Episode 4", "title": "28 August: Jackson Hole, the hawkish turn",
  "why": "His big speech of the year. Investors heard it as more hawkish than expected, and the odds of a September hike jumped.",
  "videos": [
   S("88ivoS276TE", "00:18", "01:52", "What made the speech hawkish", "Cooper Howard · Schwab, director of fixed income research",
     "The lines strategists picked out, and how markets repriced.", pre=0),
   S("Me5NTxAuasc", "00:58", "03:03", "\"More hawkish than expected\": the market moves", "Colin Martin · Schwab, director and fixed income strategist",
     "Includes his 'I can assure you' line on price stability. The bar for a hike just got lower.", pre=0),
 ]},
 {"n": "Episode 5", "title": "16 September: the first hike in three years",
  "why": "Before: the only question was whether it would be a 'hawkish hike' or a 'dovish hike'. During: a unanimous 25 basis points, and his firmest press conference. After: the surprise was that nobody dissented.",
  "videos": [
   S("SjACpQxy5zM", "00:14", "01:54", "Before: hawkish hike or dovish hike?", "Kevin Green · Schwab Network, senior markets correspondent",
     "What traders listen for once the hike itself is priced: the words around it.", pre=0),
   S("H61H8b_rnTE", "00:20", "01:40", "Before: \"They're going to hike\", priced at over 90%", "Rick Rieder · BlackRock, CIO of global fixed income",
     "The biggest bond investor's read the day before."),
   S("ELU3u2Ny7r0", "02:55", "03:01", "\"Inflation is too high and has been for too long\"", WARSH,
     "Firm marker: the plainest possible sentence. No 'somewhat', no 'elevated'.", pre=3),
   S("ELU3u2Ny7r0", "08:03", "09:13", "No forward guidance, again", WARSH, "He will not promise this is the last hike.", pre=0),
   S("ELU3u2Ny7r0", "16:14", "16:26", "\"Data point dependency is a dangerous preoccupation\"", WARSH,
     "Firm marker: one soft inflation report will not stop him. Trends decide."),
   S("ELU3u2Ny7r0", "19:03", "19:10", "\"Inflation's a choice, and today we took a step\"", WARSH, "The line that ties the words to the action.", pre=2),
   S("OfLv1WoipOM", "00:00", "01:45", "After: 25 basis points, and unanimous", "Tom White · Schwab Network, senior options contributor",
     "What surprised the market: no dissent at all.", pre=0),
 ]},
 {"n": "Episode 6", "title": "28 October and November: the road to 9 December",
  "why": "October: a hold, with two officials wanting a hike, and Warsh refusing to name a date. November: hot inflation data, a governor floating 50 basis points, and banks changing their call to a December hike.",
  "videos": [
   S("hs8YWtNQQ40", "02:32", "02:46", "\"Inflation above our objective for close to six years\"", WARSH,
     "Firm marker: he counts the years. Holding is not relaxing."),
   S("hs8YWtNQQ40", "07:29", "07:50", "\"Quashing inflation is not about a fixed date on a calendar\"", WARSH,
     "Asked when, he refuses a date: every meeting stays live."),
   S("3Jc1CF6ILZ4", "00:00", "02:15", "After the hot CPI: a governor says 50 basis points should be considered", "Steve Liesman · CNBC, senior economics reporter",
     "Christopher Waller and Lorie Logan move the odds of a December hike.", pre=0),
   S("86aaL-N9pUE", "02:57", "03:14", "\"We expect hikes in December and March\"", "Aichi Amamiya · Nomura, senior US economist",
     "A major bank changes its forecast to two hikes."),
   S("86aaL-N9pUE", "04:13", "04:26", "\"Recent Fed speak was uniformly hawkish\"", "Aichi Amamiya · Nomura",
     "Why they changed it: the data, and the tone of every Fed speaker."),
 ]},
 {"n": "Episode 7", "title": "How to hear it",
  "why": "What the people who trade on his words listen for: credibility, the long end of the yield curve, and whether the dollar believes him. The words to listen for are in 'The words they use' below.",
  "videos": [
   S("fYBVrujNnJk", "01:00", "02:04", "\"He's happy with the long end higher. It's doing the work for me\"", "Karen Finerman · Metropolitan Capital co-founder, CNBC Fast Money",
     "Reading tone through prices: when he welcomes higher 10-year yields, that is tightening without a hike.", pre=0,
     camp={"position": "His words are working", "watch_for": "Long-dated yields rising with his approval."}),
   S("H61H8b_rnTE", "02:18", "02:45", "\"The Fed has to go for credibility\"", "Rick Rieder · BlackRock",
     "Why a new chair talks tough: credibility is the asset he is building."),
   S("rxHNG2JC49U", "01:43", "02:08", "\"His first press conference was all about credibility\"", "Chris Turner · ING, head of markets",
     "The same reading from a currency strategist."),
   S("graGcTpbzVc", "00:45", "02:46", "Why commentators call him \"the Sphinx\"", "Robert P. Murphy · chief economist, Infineo",
     "His press-conference style: short, flat answers that give little away, which itself reads as firm.", pre=0),
 ]},
]

terms = [
 {"term": "Inflation is a choice", "meaning": "Warsh's signature line: inflation is the Fed's responsibility, so tolerating it is a decision. Said = hawkish.", "who": "Kevin Warsh"},
 {"term": "No soft target", "meaning": "He will not accept inflation a little above 2% for long. Rules out 'patience'.", "who": "Kevin Warsh"},
 {"term": "Forward guidance (dropped)", "meaning": "Promises about future rates. Without them every meeting is live, so a hike can come any time.", "who": "Kevin Warsh"},
 {"term": "Data point dependency", "meaning": "Reacting to each data release. He calls it dangerous: one soft report won't stop him.", "who": "Kevin Warsh"},
 {"term": "Hawkish hike / dovish hike", "meaning": "Once a hike is priced in, the words decide: more to come (hawkish) or one and done (dovish).", "who": "Kevin Green, Schwab Network"},
 {"term": "Behind the curve", "meaning": "The market thinks the Fed is acting too slowly; often seen as rising yields with a falling dollar.", "who": "Tim Seymour, CNBC"},
 {"term": "The long end doing the work", "meaning": "Higher 10-year yields tighten money without a hike; a chair who welcomes them is being firm.", "who": "Karen Finerman, CNBC"},
 {"term": "The dots", "meaning": "Each official's rate projection. In June, 9 of 18 pencilled in a 2026 hike.", "who": "Tom White, Schwab Network"},
]
for t in terms: t["added"] = "2026-12-01"

n = sum(len(e["videos"]) for e in eps)
series = {"id": "fed-chair-tone", "cat": "money", "region": "world", "g": "g4", "glow": "rgba(80,120,200,.4)", "shelf": True,
  "name": "Reading the Fed chair's tone",
  "stance": "Tracked",
  "status": "Kevin Warsh has chaired the Fed since June 2026 (Powell's last meeting was April). Held in June and July, turned hawkish at Jackson Hole in August, raised rates 25 basis points on 16 September (the first hike in three years, unanimous), held on 28 October with two officials wanting a hike. Next meeting: 9 December, a hike widely expected. Since November's hot inflation report, Governor Waller has floated 50 basis points and Nomura expects hikes in December and March. Tracked daily.",
  "claim": "Warsh signals firmness in plain, unhedged sentences, and the market reads it through the 2-year yield, the long end and the dollar.",
  "born": 2025, "watched": len(W), "eps": eps, "terms": terms,
  "deeper": [
   {"id": "fR7oZvlk_eY", "start": 1127, "end": 1260, "channel": "Federal Reserve", "label": "Real-time data against history", "why": "Warsh on why he reads trends, not single reports"},
   {"id": "r4TBMRxMqi0", "start": 340, "end": 443, "channel": "Federal Reserve", "label": "The four questions facing the Fed", "why": "His own framework, from the July statement"},
   {"id": "H61H8b_rnTE", "start": 194, "end": 408, "channel": "CNBC Television", "label": "The $100 billion cost of rising rates", "why": "Rieder on who pays when the Fed hikes"},
  ],
  "debate": {"statement": "Are his words doing the work, or is the Fed behind the curve?", "camps": ["His words are working", "Behind the curve"]},
  "pieces": n, "updated": "2026-12-01"}
(ROOT / "library/fed-chair-tone.series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False))
s = PAGE.read_text()
s = re.sub(r'\n    \{"id": "fed-chair-tone".*', "", s)
anchor = "  series: [\n"
assert s.count(anchor) == 1
PAGE.write_text(s.replace(anchor, anchor + "    " + json.dumps(series, ensure_ascii=False) + ",\n"))
print(n, "pieces,", round(sum(v["end"] - v["start"] for e in eps for v in e["videos"]) / 60), "min")
for e in eps: print(" ", e["title"], len(e["videos"]), round(sum(v["end"] - v["start"] for v in e["videos"]) / 60, 1), "min")
