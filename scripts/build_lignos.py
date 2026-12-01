#!/usr/bin/env python3
"""Build the Elsa Lignos voice evening (one episode per quarter) from watch/elsa-lignos-voice.

Malik (2026-11-30): track this voice to understand how she sees markets, and which part of the
market she talks about most in a given quarter. Kept current by scripts/update_series.py via the
voice-elsa-lignos track (new appearances land in the latest quarter's episode).
"""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PAGE = Path.home() / "Claude/radar-site/evenings.html"
W = {json.loads(f.read_text())["videoId"]: json.loads(f.read_text()) for f in (ROOT / "watch/elsa-lignos-voice").glob("*.json")}
s2 = lambda t: sum(int(x) * 60 ** i for i, x in enumerate(reversed(t.split(":"))))
EL = "Elsa Lignos · RBC Capital Markets, global head of FX strategy"


def S(vid, a, b, name, why, pre=1, post=3, role=EL):
    d = W[vid]
    L = s2(d["length"])
    return {"id": vid, "title": d["title"], "channel": d["channel"], "length": d["length"], "published": d["published"][:10],
            "name": name, "role": role, "why": why, "start": max(0, s2(a) - pre), "end": min(L, s2(b) + post), "sells": "", "note": ""}


eps = [
 {"n": "Q1 2025", "title": "Jan-Mar 2025: tariffs, and the end of 'US exceptionalism'",
  "why": "What she talked about most: tariffs as Trump's negotiating tool, and the fading belief that the US economy and dollar would keep outperforming. Her call: tariffs are a drag on euro-dollar, not a dollar positive.",
  "videos": [
   S("i5G8M_y7BOI", "01:17", "03:23", "Tariffs as a negotiating tool, and the odds she puts on them",
     "On RBC's own podcast: she prices tariffs as probabilities, not certainties.", pre=0),
   S("DuO5WFD52Rw", "01:27", "01:45", "\"That cyclical optimism is what is fading\"",
     "The turn in sentiment: tariff uncertainty showing up in surveys.", pre=3),
   S("SqzS-hpfCRM", "01:53", "04:08", "Euro-dollar: what pushes each way, and a Fed on hold all year",
     "\"I don't see this as a dollar positive story.\"", pre=0),
 ]},
 {"n": "Q2 2025", "title": "Apr-Jun 2025: not de-dollarisation, a slow re-adjustment",
  "why": "What she talked about most: why the dollar fell when tariffs were expected to lift it, and how global investors are trimming (not dumping) US assets. Her gauge: positioning and asset-allocation flows.",
  "videos": [
   S("g7SywSv191o", "10:15", "12:06", "Calls for parity, then a dollar that fell instead",
     "Why the textbook tariff trade (stronger dollar) failed.", pre=0),
   S("SDz0IclvZEg", "05:25", "06:00", "\"Not de-dollarisation... a slow re-adjustment of exposure to the US\"",
     "Her precise word choice, against the louder 'sell America' story.", pre=6),
   S("Qf_42jduRUw", "01:10", "02:40", "Why US assets drew the world's money, and what is changing",
     "The flows behind the dollar: Europe's investors and the US share of portfolios.", pre=0),
 ]},
 {"n": "Q3 2025", "title": "Jul-Sep 2025: everyone bearish on the dollar, few positioned",
  "why": "What she talked about most: positioning (investors say they are bearish but are not fully short) and central bank independence as the risk under the dollar.",
  "videos": [
   S("hets4Uk0wyE", "01:08", "01:40", "\"Unanimously bearish dollars, but not as heavily positioned\"",
     "Her favourite gauge: what investors hold, not what they say.", pre=2),
   S("BYe72Vx9gzM", "06:19", "06:47", "\"A broader theme of dollar weakness nobody is willing to give up on\"",
     "Why the weak-dollar trade survives bad days.", pre=2),
   S("BYe72Vx9gzM", "09:16", "09:44", "Central bank independence as a core tenet",
     "The political risk she watches under the currency.", pre=2),
 ]},
 {"n": "Q4 2026", "title": "Oct-Nov 2026: France, the euro, and a surprisingly strong dollar",
  "why": "What she talked about most: France's budget fight and what it does to the euro, then why the dollar is stronger than clients expect. Her gauge: bond spreads; markets have to push before politicians move.",
  "videos": [
   S("f1yBaqCmmZw", "06:02", "07:40", "\"One of the largest moves at the Asia open in a very long time\"",
     "The euro hits a 17-month low on French politics.", pre=12),
   S("p2B3IMWzRKk", "00:33", "02:04", "\"A politically very difficult pill to swallow in France\"",
     "Why France's deficit is hard to fix.", pre=0),
   S("p2B3IMWzRKk", "05:12", "05:48", "\"Unless you see spread widening... it can be very hard to get these choices through\"",
     "Her rule: markets must apply pressure before politics changes."),
   S("mMvcaTtO_Jo", "24:39", "25:27", "Is the dollar too strong?", "30 November: the question her clients keep asking.", pre=0),
 ]},
]
terms = [
 {"term": "US exceptionalism", "meaning": "The belief that the US economy, markets and dollar will keep outperforming. Her 2025 theme was it fading.", "who": "Elsa Lignos"},
 {"term": "Positioning", "meaning": "What investors actually hold, measured by surveys and flows. She weighs it above what they say.", "who": "Elsa Lignos"},
 {"term": "Slow re-adjustment (not de-dollarisation)", "meaning": "Investors trimming US exposure over years, not dumping dollar assets.", "who": "Elsa Lignos"},
 {"term": "Spread widening", "meaning": "A country's bond yields rising over Germany's. Her test for when markets will force politicians to act.", "who": "Elsa Lignos"},
 {"term": "Dollar-CAD as a risk gauge", "meaning": "Dollar-Canadian dollar has moved opposite to equity returns, so it shows risk appetite.", "who": "Elsa Lignos"},
]
for t in terms: t["added"] = "2026-12-01"

n = sum(len(e["videos"]) for e in eps)
series = {"id": "elsa-lignos-voice", "cat": "money", "region": "world", "g": "g2", "glow": "rgba(200,120,160,.4)", "shelf": True,
  "name": "Elsa Lignos: how she sees markets, quarter by quarter",
  "stance": "Voice",
  "status": "RBC Capital Markets' global head of FX strategy. 47 YouTube appearances name her (2011 to 30 Nov 2026); 11 recent ones watched. How she reads markets: positioning and flows over headlines, central bank independence, and bond spreads as the pressure that moves politics. Gap: nothing on YouTube names her between August 2025 and September 2026. New appearances are added to the latest quarter daily.",
  "claim": "She reads currencies through what investors actually hold and where money flows, and she picks precise words over loud stories.",
  "born": 2025, "watched": len(W), "eps": eps, "terms": terms,
  "deeper": [
   {"id": "SqzS-hpfCRM", "start": 76, "end": 112, "channel": "CNBC International Live", "label": "RBC's FX positioning monitor", "why": "How she measures what investors hold"},
   {"id": "DuO5WFD52Rw", "start": 68, "end": 272, "channel": "Bloomberg Podcasts", "label": "US exceptionalism and Europe's integration", "why": "The longer version of her March 2025 view"},
  ],
  "debate": {"statement": "Is the dollar's weakness a slow re-adjustment, or is the dollar about to surprise on the strong side?", "camps": ["Slow re-adjustment", "Surprisingly strong"]},
  "pieces": n, "updated": "2026-12-01"}
(ROOT / "library/elsa-lignos-voice.series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False))
s = PAGE.read_text()
s = re.sub(r'\n    \{"id": "elsa-lignos-voice".*', "", s)
anchor = "  series: [\n"
assert s.count(anchor) == 1
PAGE.write_text(s.replace(anchor, anchor + "    " + json.dumps(series, ensure_ascii=False) + ",\n"))
print(n, "pieces,", round(sum(v["end"] - v["start"] for e in eps for v in e["videos"]) / 60), "min")
