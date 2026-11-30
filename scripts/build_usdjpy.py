#!/usr/bin/env python3
"""Build the yen (USD/JPY) evening from watch/usdjpy-voices pieces and insert it into evenings.html."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PAGE = Path.home() / "Claude/radar-site/evenings.html"
W = {}
for f in (ROOT / "watch/usdjpy-voices").glob("*.json"):
    d = json.loads(f.read_text()); W[d["videoId"]] = d
s2 = lambda t: int(t.split(":")[0]) * 60 + int(t.split(":")[1])

def P(vid, start, name, role, why, note="", camp=None, pad=3):
    d = W[vid]
    p = next(p for p in d["watch"]["pieces"] if p["start"] == start)
    assert p["on_subject"] != "no", (vid, start)
    a, b = s2(p["start"]), s2(p["end"]) + pad
    L = s2(d["length"]); b = L if L - b < 6 else b
    v = {"id": vid, "title": d["title"], "channel": d["channel"], "length": d["length"], "published": d["published"][:10],
         "name": name, "role": role, "why": why, "start": a, "end": b, "sells": "", "note": note}
    if camp: v["camp"] = camp
    return v

eps = [
 {"n": "Episode 1", "title": "Meet the voices",
  "why": "Who moves the dollar-yen rate, and who trades it. One short piece each: who they are, why they matter, and what they watch. Follow any of them from here.",
  "videos": [
   P("Baf8yow3hEw", "00:41", "The man who can buy yen with US money", "Scott Bessent · US Treasury Secretary",
     "He backed the first joint US-Japan intervention in 15 years. Watch for: \"a framework\" and \"a more normal equilibrium price\"."),
   P("b2iVKYjZtgE", "00:13", "What moves the yen, from one of the world's biggest bond investors", "Rick Rieder · BlackRock, CIO of Global Fixed Income",
     "He runs trillions in bonds, so he watches what the Bank of Japan does to rates, not what officials say."),
   P("oS7JVF6Vuco", "00:00", "\"The yen is massively undervalued\", and intervention isn't enough", "Gareth Berry · Macquarie, Head of FX and Rates Strategy",
     "A bank strategist who sets clients' views. He watches the line officials defend, 160 to 165."),
   P("u2h3YfnuGws", "04:14", "Where dollar-yen goes from here", "Rob Subbaraman · Nomura, Head of Global Macro Research",
     "Japan's largest bank's macro chief. He watches government bonds (JGBs) and the Bank of Japan's pace."),
   P("BnWCb2t2QPo", "09:04", "\"Japan is trapped by its massive debt\"", "David Woo · former head of global rates and FX research, Bank of America",
     "Now independent. The sharpest bear: every intervention is \"another opportunity to sell\"."),
   P("z6v8dkBW0CE", "02:37", "The talk on the street in Tokyo", "Masahiko Loo · State Street, Tokyo",
     "The person anchors call for what Tokyo's traders are saying the morning after."),
   P("OiAy_aYFUTg", "09:33", "\"He degrades the credibility of America\"", "Rahm Emanuel · former US Ambassador to Japan",
     "A political voice who knows Tokyo: Bessent's words go further than his actions."),
 ]},
 {"n": "Episode 2", "title": "Origin: why the yen moves",
  "why": "Japan kept rates near zero for decades, so the world borrowed yen to buy everything else. That borrowing is the carry trade, and when it unwinds, markets shake.",
  "videos": [
   P("kI4qhULFG2o", "00:00", "August 2024: the biggest one-day crash since 1987", "Ruth Carson · Bloomberg News, senior FX reporter",
     "The day the yen moved the world: \"Do we need to rethink the role of the yen?\""),
   P("udpctPKVPks", "02:04", "Thirty years of Japan paying the world to borrow its money", "Enno Hinz · DW Business",
     "How the carry trade began, in plain terms."),
   P("kI4qhULFG2o", "03:11", "How the carry trade works, and why it unwinds all at once", "Ruth Carson · Bloomberg News",
     "\"It starts to be self-fulfilled, unwinds and unwinds.\""),
   P("kI4qhULFG2o", "04:41", "Japan's army of retail traders", "Shigeru Fujimoto · day trader, Japan",
     "Ordinary Japanese savers betting on the yen, and what the crash did to them."),
   P("kI4qhULFG2o", "06:23", "A weak yen fills the hotels", "Yoshiko Ota · general manager, Towa Ryokan",
     "Tourism is the bright spot of a cheap yen, until it swings back."),
 ]},
 {"n": "Episode 3", "title": "Catch-up: 2026, from 160 to 160",
  "why": "In date order: the yen hits the 160 line, the US and Japan step in together, the Bank of Japan raises rates, and the yen falls anyway.",
  "videos": [
   P("gEgvv93y8wQ", "00:15", "May: Bessent calls FX volatility \"undesirable\" in Tokyo", "Ken Weinstein · Hudson Institute, Japan Chair",
     "The US Treasury Secretary stops in Japan on his way to China. What his words told the market."),
   P("_d4GUYFY1bQ", "00:00", "May: 160, the line neither Washington nor Tokyo wants crossed", "Andrew McCagg · Nomura Asset Management",
     "\"Sanae-nomics\" as a copy of Abenomics, and why 160 is a psychological line for Japanese shoppers."),
   P("z6v8dkBW0CE", "00:00", "August 3: the first joint US-Japan intervention in 15 years", "Bloomberg TV · Haslinda Amin and Andre de Silva",
     "Japan and the US buy yen together and warn they may do it again."),
   P("oQE3Pb2pFgs", "00:08", "Why this is not just Japan's problem any more", "Wan Ha · Bloomberg Big Take Asia",
     "\"A historic, high-stakes\" week, and what America has at stake."),
   P("Baf8yow3hEw", "05:31", "Bessent: policy matters more than intervention", "Scott Bessent · US Treasury Secretary",
     "\"At the end of the day you can give market signals.\" He points at the Bank of Japan."),
   P("mUV8r40Vnnw", "04:42", "September: what to watch at the Bank of Japan", "Mark Cranfield · Bloomberg Markets Live strategist",
     "Two things: how the board votes on the hike, and what Governor Ueda says."),
   P("j-xqmuQvLQ8", "00:27", "September 18: a record rate hike, and the yen falls", "Elena Casas and Peter Devlin · Reuters",
     "The hike was expected and not hawkish enough, so the pressure from the US rate gap stayed."),
   P("udpctPKVPks", "05:31", "November: Japan's debt, and the US Treasuries it holds", "Enno Hinz · DW Business",
     "The latest: why Japan defending the yen means selling US bonds, and why Washington cares."),
 ]},
 {"n": "Episode 4", "title": "The camps: can anyone hold the line?",
  "why": "One camp says intervention plus Bank of Japan hikes will turn the yen. The other says the rate gap and Japan's debt decide, and every rally is one to sell.",
  "videos": [
   P("oS7JVF6Vuco", "00:51", "To turn it, Ueda must say more, and money must come home", "Gareth Berry · Macquarie",
     "What a lasting yen recovery needs: a clear hiking path and Japanese investors bringing money back.",
     camp={"position": "It can turn", "watch_for": "Whether Ueda actually signals a faster pace."}),
   P("b2iVKYjZtgE", "01:52", "Markets test interventions, and the US signal mattered", "Rick Rieder · BlackRock",
     "Why US involvement changed the trade for big investors.",
     camp={"position": "It can turn", "watch_for": "He calls it a signal, not a solution."}),
   P("oS7JVF6Vuco", "02:16", "Yen bears will test 165 again", "Gareth Berry · Macquarie",
     "\"165, that seems to be the intervention threshold, doesn't it?\" On the bet that the US has run out of firepower.",
     camp={"position": "Back to 165", "watch_for": "A level, not a date."}),
   P("BnWCb2t2QPo", "00:28", "Why intervention fades: sterilised buying changes nothing", "David Woo · former head of rates and FX research, Bank of America",
     "Buying yen without changing monetary policy only buys time.",
     camp={"position": "Japan is trapped", "watch_for": "He sells research; listen for the argument, not the call."}),
   P("BnWCb2t2QPo", "05:54", "Capital flows, the rate gap, and Takaichi's spending", "David Woo",
     "Why the rate gap and fiscal worries outweigh the trade surplus.",
     camp={"position": "Japan is trapped", "watch_for": "The link from Takaichi's budget to bond yields."}),
   P("u2h3YfnuGws", "02:05", "The government bond market is \"flashing warning signs\"", "Rob Subbaraman · Nomura",
     "Fiscal stimulus against BoJ hikes, and why that pushes against what the US wants.",
     camp={"position": "Japan is trapped", "watch_for": "JGB yields as the gauge to watch."}),
 ]},
 {"n": "Episode 5", "title": "The trader's dashboard: what the voices are watching",
  "why": "Across every piece the same gauges come up: the line officials defend (160, then 165), the US-Japan rate gap, the size of the carry trade, Japan's bond yields, Bank of Japan votes, and who pays for an intervention.",
  "videos": [
   P("oQE3Pb2pFgs", "06:05", "How big the carry trade is", "Ruth Carson · Bloomberg News, Asia FX reporter",
     "The size of the borrowed-yen bets, and the pros and cons of measuring it."),
   P("z6v8dkBW0CE", "01:23", "Faster hikes may help only for a while", "Louise Loo, Bruce Kirk and Julia Wang · Oxford Economics, Goldman Sachs, Nomura",
     "What intervention and rate hikes do to Japan's economy and stocks."),
   P("oS7JVF6Vuco", "03:42", "Why the US sold euros, not dollars, to buy yen", "Gareth Berry · Macquarie",
     "How the US paid for its share without looking like it was weakening the dollar."),
   P("Baf8yow3hEw", "02:17", "Bessent on Japan's debt", "Scott Bessent · US Treasury Secretary",
     "\"There are a lot of ways of accounting it.\" How Washington reads Japan's balance sheet."),
 ]},
]
n = sum(len(e["videos"]) for e in eps)
series = {"id": "usdjpy-voices", "cat": "money", "region": "world", "g": "g4", "glow": "rgba(230,120,80,.4)", "shelf": True,
  "name": "The yen: what the people who move it are saying",
  "stance": "Tracked",
  "status": "Back near 160 per dollar in November 2026 after the first joint US-Japan intervention in 15 years (August) and a record Bank of Japan rate hike (September) after which the yen fell anyway. The voices watch: 160 and 165, the US-Japan rate gap, the carry trade, Japan's bond yields, BoJ votes. Officials' warning ladder to listen for: \"watching closely\" → \"excessive moves\" → \"decisive action\" → \"all options on the table\". Not found on video yet in their own words: BoJ Governor Ueda, Finance Minister Katayama, currency chief Mimura, PM Takaichi. Tracked daily.",
  "claim": "Tokyo and Washington can hold the yen near 160, if the Bank of Japan keeps raising rates.",
  "born": 2022, "watched": 15, "eps": eps,
  "deeper": [
   {"id": "udpctPKVPks", "start": 626, "end": 1080, "channel": "DW News", "label": "The intervention dilemma, and the Fed's FIMA repo", "why": "How Japan raises the dollars it spends, and what that does to US bonds"},
   {"id": "mUV8r40Vnnw", "start": 10, "end": 284, "channel": "Bloomberg Podcasts", "label": "Bessent dares traders to bet against the yen", "why": "Mark Cranfield on the US stance and Japan's Treasury holdings"},
   {"id": "gEgvv93y8wQ", "start": 141, "end": 235, "channel": "Bloomberg Podcasts", "label": "Why Japan matters so much to the US", "why": "Ken Weinstein on the alliance behind the currency"},
   {"id": "kI4qhULFG2o", "start": 461, "end": 619, "channel": "Bloomberg Originals", "label": "Japan's new economic reality", "why": "Why the yen became so hard to read"},
  ],
  "debate": {"statement": "Can Tokyo and Washington hold the yen, or do the rate gap and Japan's debt decide?", "camps": [3, 4]},
  "pieces": n, "updated": "2026-11-29"}
(ROOT / "library/usdjpy-voices.series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False))
s = PAGE.read_text()
s = re.sub(r'\n    \{"id": "usdjpy-voices".*', "", s)
anchor = "  series: [\n"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "    " + json.dumps(series, ensure_ascii=False) + ",\n")
PAGE.write_text(s)
print(n, "pieces,", sum(v["end"] - v["start"] for e in eps for v in e["videos"]) // 60, "min")
for e in eps: print(e["title"], len(e["videos"]), sum(v["end"]-v["start"] for v in e["videos"])//60, "min")
