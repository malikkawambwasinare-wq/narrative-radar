#!/usr/bin/env python3
"""Build "The new world order: politics and economics" into evenings.html.

Political half curated by hand (watched 2 Dec). The economic and Global South halves are
filled from their watches when they exist (the on-subject pieces, up to 2 per video), so
daily.sh can finish and publish it unattended. Refuses to build until every video is watched.
"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PAGE = Path.home() / "Claude/radar-site/evenings.html"
LIST = json.loads((ROOT / "library/new-world-order.json").read_text())["episodes"][0]["videos"]
W = {json.loads(f.read_text())["videoId"]: json.loads(f.read_text()) for f in (ROOT / "watch/new-world-order").glob("*.json")}
missing = [v["videoId"] for v in LIST if v["videoId"] not in W]
if missing and "--partial" not in sys.argv:
    sys.exit(f"not built: {len(missing)} of {len(LIST)} videos not watched yet")
s2 = lambda t: sum(int(x) * 60 ** i for i, x in enumerate(reversed(t.split(":"))))


def S(vid, a, b, name, role, why, pre=1, post=3, camp=None):
    if vid not in W: return None
    d = W[vid]; L = s2(d["length"])
    v = {"id": vid, "title": d["title"], "channel": d["channel"], "length": d["length"], "published": d["published"][:10],
         "name": name, "role": role, "why": why, "start": max(0, s2(a) - pre), "end": min(L, s2(b) + post), "sells": "", "note": ""}
    if camp: v["camp"] = camp
    return v


def role_of(d, speaker):
    for s in d["watch"].get("speakers", []):
        if s["name"].split()[-1].lower() in speaker.lower() or speaker.lower() in s["name"].lower():
            return f"{s['name']} · {s['credential']}" if s["credential"] else s["name"]
    return speaker


def A(vid, most=2):
    """Pieces from a watch: on-subject, named speaker, 30 s to 4 min, the ones holding a soundbite first."""
    if vid not in W: return []
    d = W[vid]; w = d["watch"]
    sb = [s2(x["start"]) for x in w.get("soundbites", [])]
    ps = [p for p in w.get("pieces", []) if p.get("on_subject") == "yes" and p.get("speaker", "").strip()
          and 30 <= s2(p["end"]) - s2(p["start"]) <= 240 and "narrator" not in p["speaker"].lower()]
    ps.sort(key=lambda p: not any(s2(p["start"]) <= t <= s2(p["end"]) for t in sb))
    out = [S(vid, p["start"], p["end"], p["name"], role_of(d, p["speaker"]), p.get("topic", ""), pre=0) for p in ps[:most]]
    return [o for o in out if o]


def first_line(vid):
    if vid not in W: return None
    d = W[vid]
    for s in d["watch"].get("soundbites", []):
        if s.get("on_camera") and 6 <= s2(s["end"]) - s2(s["start"]) <= 45:
            return S(vid, s["start"], s["end"], f"\"{s['line'][:90].rstrip('.,;')}\"", role_of(d, s["speaker"]), "", pre=2)
    return None


MEAR = "John Mearsheimer · University of Chicago, realist scholar"
BREM = "Ian Bremmer · founder, Eurasia Group and GZERO Media"
eps = [
 {"n": "Episode 1", "title": "Meet the voices",
  "why": "The leaders who claim the new order, the thinkers who explain it, and the economists who follow the money. One line each.",
  "videos": [
   S("2mD1E8OUsWo", "04:55", "05:15", "\"In 2017 the US moved out of the unipolar world\"", MEAR, "The realist: power, not ideas, decides."),
   S("faAC-Kf_iYA", "00:25", "00:44", "\"We are not in the old order we thought we were in\"", BREM, "Named the leaderless 'G-Zero' world in 2012."),
   S("cjiBelnHPbA", "01:21", "01:36", "\"War is not inevitable, but...\"", "Graham Allison · Harvard Kennedy School, author of the Thucydides Trap", "A rising power against a ruling one."),
   S("1D5S-2Q14ck", "01:34", "01:42", "\"An equal and orderly multipolar world\"", "Xi Jinping · President of China", "China's own phrase for what it wants.", pre=3),
   S("3UyQPV5r4sE", "02:30", "02:51", "\"The unipolar system... is becoming a thing of the past\"", "Vladimir Putin · President of Russia", "At the 2026 BRICS summit in New Delhi."),
   S("36wNibURU-w", "05:39", "05:47", "\"An irreversible trend to multipolarity\"", "António Guterres · UN Secretary-General", "The view from the institution that was built for the old order.", pre=3),
   first_line("spvsVYpiKUQ"), first_line("ZfLzk8aqlgQ"),
 ]},
 {"n": "Episode 2", "title": "Origin: the order being replaced",
  "why": "After 1991 one superpower set the rules and tried to fold China in through trade. Mearsheimer dates the end of that to 2017.",
  "videos": [
   S("2mD1E8OUsWo", "01:56", "04:18", "Why engagement with China delayed the pivot", MEAR, "The old bet: make China rich and it becomes like us.", pre=0),
   S("2mD1E8OUsWo", "04:25", "05:51", "The transition to a multipolar world", MEAR, "China and Russia become great powers.", pre=0),
 ]},
 {"n": "Episode 3", "title": "The political lens: 2026, in date order",
  "why": "Europe sidelined, the Thucydides warning between Xi and Trump, BRICS in New Delhi, the UN admitting its institutions are out of date, and the realists' view of what China will do next.",
  "videos": [
   S("ZYIi1HThqKc", "01:11", "04:10", "March: Europe sidelined by Washington", "Saskia Bricmont · Member of the European Parliament", "Traditional diplomacy against unilateralism.", pre=0),
   S("97Ew4_B0z8I", "08:34", "09:30", "April: why China is stronger in the long term", BREM, "", pre=0),
   S("cjiBelnHPbA", "00:23", "01:36", "May: the Thucydides Trap, after Xi warns Trump", "Graham Allison · Harvard Kennedy School", "", pre=0),
   S("faAC-Kf_iYA", "01:21", "02:37", "June: \"the false Thucydides trap?\"", BREM, "China's own use of the idea.", pre=0),
   S("3UyQPV5r4sE", "02:10", "03:47", "September: \"the unipolar order is ending\"", "Vladimir Putin · President of Russia", "BRICS summit, New Delhi.", pre=0,
     camp={"position": "Multipolar is here", "watch_for": "BRICS as the vehicle."}),
   S("Za7whJ1ctcc", "10:09", "11:56", "September: \"a new approach for major countries to get along\"", "Xi Jinping · President of China", "Speaking alongside Trump.", pre=0),
   S("36wNibURU-w", "03:58", "04:57", "September: \"they don't correspond to the realities of today's world\"", "António Guterres · UN Secretary-General", "On the UN's own institutions.", pre=0,
     camp={"position": "Multipolar is here", "watch_for": "Reform of the Security Council."}),
   S("1D5S-2Q14ck", "00:55", "02:08", "October: competing visions for the world order", BREM, "", pre=0),
   S("faAC-Kf_iYA", "02:37", "04:20", "\"The US is not declining\": America's relative strength", BREM, "The strongest case against the decline story.", pre=0,
     camp={"position": "The US is still strongest", "watch_for": "Economy, military, technology measured, not felt."}),
   S("QeXpdeRVt3E", "01:07", "03:24", "November: Xi's Monroe Doctrine", MEAR, "\"If we have a Monroe Doctrine, they should have a Monroe Doctrine.\"", pre=0),
 ]},
 {"n": "Episode 4", "title": "The economic lens: debt, the dollar and BRICS money",
  "why": "Behind the politics: debt cycles, whether the dollar is losing its place, and what BRICS can and cannot do with money.",
  "videos": sum([A(v) for v in ["spvsVYpiKUQ", "SLigyc-6qKY", "0m4GpI2PbBc", "FoIeLnRSANk", "wjRp5pJjjPg", "mOOqmVshh_s", "OqC1iFRo_vI"]], [])},
 {"n": "Episode 5", "title": "The Global South and Africa",
  "why": "What a multipolar world offers, and costs, countries outside the West.",
  "videos": [S("3UyQPV5r4sE", "03:48", "04:48", "A Security Council seat for the Global South", "Vladimir Putin · President of Russia", "The offer BRICS makes.", pre=0)] +
            sum([A(v) for v in ["ZfLzk8aqlgQ", "M42GT-oPXYY", "uTVISV-jaY4"]], [])},
]
for e in eps: e["videos"] = [v for v in e["videos"] if v]
eps = [e for e in eps if e["videos"]]
terms = [
 {"term": "Unipolar / multipolar", "meaning": "One superpower sets the rules (after 1991) against several great powers competing (from about 2017, says Mearsheimer).", "who": "John Mearsheimer"},
 {"term": "G-Zero", "meaning": "A world where no country or group is willing and able to lead.", "who": "Ian Bremmer"},
 {"term": "Thucydides Trap", "meaning": "The danger of war when a rising power threatens to displace a ruling one.", "who": "Graham Allison"},
 {"term": "Containment", "meaning": "Holding a rival back by alliances and military position, as the US did with the Soviet Union.", "who": "John Mearsheimer"},
 {"term": "Monroe Doctrine", "meaning": "A great power's claim that its own region is off-limits to rivals; Mearsheimer says China will want one too.", "who": "John Mearsheimer"},
 {"term": "BRICS", "meaning": "Brazil, Russia, India, China, South Africa and newer members; pitched as the Global South's alternative bloc.", "who": "Vladimir Putin"},
 {"term": "De-dollarisation", "meaning": "Countries reducing their use of the US dollar in trade and reserves.", "who": "Economists"},
]
for t in terms: t["added"] = "2026-12-03"
n = sum(len(e["videos"]) for e in eps)
series = {"id": "new-world-order", "cat": "world", "region": "world", "g": "g3", "glow": "rgba(200,150,80,.4)", "shelf": True,
  "name": "The new world order: politics and economics",
  "stance": "Tracked",
  "status": "Leaders (Xi, Putin) and the UN (Guterres) now say multipolarity is here; realists (Mearsheimer) date it to 2017; Bremmer argues the US is not declining and the world is leaderless (G-Zero). The economic lens follows debt, the dollar and BRICS money; the Global South asks what the new order offers it. Conspiracy-theory uses of the phrase are left out. Tracked daily.",
  "claim": "The US-led order is giving way to a contested, multipolar one; who wins depends on power, money and who the Global South sides with.",
  "born": 2017, "watched": len(W), "eps": eps, "terms": terms,
  "deeper": [
   {"id": "36wNibURU-w", "start": 594, "end": 768, "channel": "GZERO Media", "label": "The limits of superpower and the rise of impunity", "why": "Guterres with Ian Bremmer"},
   {"id": "QeXpdeRVt3E", "start": 307, "end": 435, "channel": "NDTV World", "label": "How fast high-end weapons run out", "why": "Mearsheimer on what a war would actually cost"},
  ],
  "debate": {"statement": "Is the US-led order over, or is the US still the strongest power in a leaderless world?", "camps": ["Multipolar is here", "The US is still strongest"]},
  "pieces": n, "updated": "2026-12-03"}
(ROOT / "library/new-world-order.series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False))
s = PAGE.read_text()
s = re.sub(r'\n    \{"id": "new-world-order".*', "", s)
anchor = "  series: [\n"
assert s.count(anchor) == 1
PAGE.write_text(s.replace(anchor, anchor + "    " + json.dumps(series, ensure_ascii=False) + ",\n"))
print(n, "pieces,", round(sum(v["end"] - v["start"] for e in eps for v in e["videos"]) / 60), "min")
for e in eps: print(" ", e["title"], len(e["videos"]))
