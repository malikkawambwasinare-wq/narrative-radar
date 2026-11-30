#!/usr/bin/env python3
"""Build the Walmart P&L evening from watch/walmart-pnl pieces and insert it into evenings.html."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PAGE = Path.home() / "Claude/radar-site/evenings.html"
W = {}
for f in (ROOT / "watch/walmart-pnl").glob("*.json"):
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
 {"n": "Episode 1", "title": "Origin: how Walmart makes its money",
  "why": "Before the numbers: the machine behind them. Groceries bring people in every week; what they buy on the way out is where the profit is.",
  "videos": [
   P("mEgZajtRJmI", "02:44", "From the first supermarket to Walmart's entry into groceries", "CNBC · Stacy Mitchell, Institute for Local Self-Reliance",
     "October 2023: how American grocery consolidated, and how Walmart walked in."),
   P("mEgZajtRJmI", "05:19", "Scale and frequency: how groceries make the profit possible", "CNBC · Melissa Repko, retail reporter, with analysts",
     "Over $300 billion of groceries a year with Sam's Club; people buy food every week, so they keep coming back."),
   P("mEgZajtRJmI", "11:22", "\"That's really where it makes its money\"", "Melissa Repko · CNBC retail reporter",
     "The cross-aisle: you come for milk and leave with a lamp. The line to keep in mind all evening."),
   P("b3mS_CSdtnc", "01:04", "Twelve years ago everyone said Walmart was toast", "Doug McMillon · Walmart CEO 2014–2026",
     "The man who ran it for twelve years: why the stores came first, e-commerce second."),
   P("b3mS_CSdtnc", "03:52", "Paying workers more before Wall Street wanted it", "Doug McMillon · Walmart CEO 2014–2026",
     "Two expensive, controversial decisions: wages and prices. Why he says the stores would not have recovered without them."),
   P("b3mS_CSdtnc", "06:41", "Buying Jet.com, and the losses that built the online business", "Doug McMillon · Walmart CEO 2014–2026",
     "\"We had to go through pain including a bunch of losses to get there.\" Where today's e-commerce profit came from."),
 ]},
 {"n": "Episode 2", "title": "Catch-up: 2026, quarter by quarter",
  "why": "In date order, from the May results to the holiday push this week: what the company said, and what the market heard.",
  "videos": [
   P("CbTgjdYKIpQ", "00:00", "May: sales beat, but fuel eats into profit", "John David Rainey · Walmart CFO",
     "First-quarter results: revenue good, operating income hit by higher fuel costs."),
   P("CbTgjdYKIpQ", "00:55", "May: the gap between richer and poorer shoppers widens", "John David Rainey · Walmart CFO",
     "\"Does the consumer have the ability to navigate the higher fuel prices?\" His answer: a little pressure, mostly lower down."),
   P("CbTgjdYKIpQ", "02:10", "May: SNAP cuts and late tax refunds hit the start of the quarter", "John David Rainey · Walmart CFO",
     "Government benefits are part of Walmart's sales. When they move, the quarter moves."),
   P("70Zno2UjI2U", "00:00", "August: Walmart falls 7% on the day", "Alix Steel · Bloomberg Radio",
     "Second-quarter results disappoint; the market reaction in real time, and the higher-income shopper behind the growth."),
   P("G2atrFSX5D4", "00:27", "August: low prices, and still a slump", "Kelly O'Grady · CBS MoneyWatch",
     "Gas prices squeezing what shoppers spend in store. \"To see this from Walmart was pretty crazy.\""),
   P("PQORnk7zuLc", "00:00", "October: one membership for Walmart+ and Sam's Club", "John Furner · Walmart CEO",
     "Announced on Good Morning America: a bundle priced under Amazon Prime's $139."),
   P("yeUTov6Mfa0", "01:21", "November 19: the third-quarter numbers", "Marley Kayden · Schwab Network",
     "Revenue, earnings per share and the e-commerce breakdown, read straight from the release."),
   P("yeUTov6Mfa0", "03:14", "Outlook raised for the third time this year", "Marley Kayden · Schwab Network",
     "And the capital spending behind it: more than 80% of US online orders are filled from stores."),
   P("WkMM5Aftyik", "00:41", "The CEO on the quarter: \"customers continue to look for value\"", "John Furner · Walmart CEO",
     "Furner's first year in the job, in his words on CNBC."),
   P("WkMM5Aftyik", "04:16", "Who is shopping now: the higher-income customer", "John Furner · Walmart CEO",
     "\"Let's go to what you are seeing with the consumer right now.\" Why richer households matter to the margin."),
   P("1HxXzGKxS0I", "00:22", "November 28: \"the consumer's pretty resilient\"", "Julie Barber · Walmart Chief Merchant",
     "The latest, going into the holidays: careful, but still spending."),
   P("1HxXzGKxS0I", "01:15", "Where Walmart is winning share: style and food", "Julie Barber · Walmart Chief Merchant",
     "After raising the full-year forecast: the categories taking share from rivals."),
 ]},
 {"n": "Episode 3", "title": "The other camp: a great company at too high a price?",
  "why": "Nobody here says Walmart is a bad business. The argument is about the price of its shares, its margins, and the shopper at the bottom.",
  "videos": [
   P("EvX2VmQA9Kc", "00:00", "The case for: high-margin services pay for low prices", "Sarah Henry · Logan Capital Management, portfolio manager",
     "The flywheel: advertising and membership let Walmart price at rock bottom and still hold its margin.",
     camp={"position": "The flywheel works", "watch_for": "Which services she names, and how big they are next to groceries."}),
   P("HXfcLGOhGoo", "03:10", "Advertising: the stat that changes the comparison with Amazon", "Steve Grasso · CNBC Fast Money trader",
     "Ad revenue out of the release, and why he would buy the dip.",
     camp={"position": "The flywheel works", "watch_for": "Advertising is a small share of sales; listen for its share of profit."}),
   P("HXfcLGOhGoo", "00:47", "A price war with Kroger, paid for in margin", "Dan Nathan · Risk Reversal Advisors",
     "When rivals cut prices, Walmart has to follow, \"to a consumer that's strapped right now.\"",
     camp={"position": "Margins under pressure", "watch_for": "Whether the price war shows up in Walmart's own numbers."}),
   P("HXfcLGOhGoo", "01:49", "Card data: low-income shoppers run out before payday", "Julie Biel · CNBC Fast Money",
     "The end-of-month pullback in credit card data, and why the valuation leaves no room for it.",
     camp={"position": "Margins under pressure", "watch_for": "Data from cards, not from Walmart."}),
   P("y7FnwMKsDEc", "00:00", "\"Valuation matters, even for great companies\"", "J. Washington · independent investment commentator",
     "After the 9% August drop: you can lose money on a great company if you pay too much.",
     camp={"position": "Priced for perfection", "watch_for": "He judges the share price, not the business."}),
   P("y7FnwMKsDEc", "04:18", "Why \"buy the dip\" can be dangerous here", "J. Washington · independent investment commentator",
     "Where the price sat after the fall, against what the earnings support.",
     camp={"position": "Priced for perfection", "watch_for": "The earnings growth he assumes."}),
   P("yeUTov6Mfa0", "06:08", "A fund manager's caution: \"I don't expect a lot of upside here\"", "Joe Tigay · Rational Equity Armor Fund, portfolio manager",
     "After the November beat, as the market faded: why he is protecting his position rather than adding.",
     camp={"position": "Priced for perfection", "watch_for": "He still owns it."}),
 ]},
 {"n": "Episode 4", "title": "Spin-off: what moves the profit and loss next",
  "why": "The lines to watch on the next release: tariffs and prices, membership, the shift to a tech company, and AI shopping.",
  "videos": [
   P("G2atrFSX5D4", "01:46", "Tariff refunds: billions back, passed on as lower prices", "Kelly O'Grady · CBS MoneyWatch",
     "Walmart and Target say refunds of tariffs will go into price cuts. Who keeps the difference?"),
   P("PQORnk7zuLc", "00:31", "\"$1,300 more a month on the same goods\": rollbacks at scale", "John Furner · Walmart CEO",
     "Cutting prices as a strategy, and what it costs the margin."),
   P("WkMM5Aftyik", "01:57", "Membership and delivery speed: the recurring income", "John Furner · Walmart CEO",
     "Fees that arrive every year, whatever shoppers buy."),
   P("EvX2VmQA9Kc", "01:09", "From retailer to tech stock: the Nasdaq move", "Sarah Henry · Logan Capital Management",
     "Why Walmart moved its listing, and why investors now value it like a tech company. \"We're in early days.\""),
   P("CbTgjdYKIpQ", "02:50", "Fashion and home: the higher-margin goods gaining share", "John David Rainey · Walmart CFO",
     "General merchandise earns more per dollar than groceries; the mix is a lever on profit."),
   P("WkMM5Aftyik", "05:46", "Sparky: AI agents doing the shopping", "John Furner · Walmart CEO",
     "Early adoption of Walmart's shopping assistant."),
   P("EvX2VmQA9Kc", "02:16", "Agentic shopping makes baskets bigger", "Sarah Henry · Logan Capital Management",
     "Why an investor thinks AI agents raise how much each customer buys."),
   P("b3mS_CSdtnc", "27:14", "McMillon on the next decade: why AI needed a new CEO", "Doug McMillon · Walmart CEO 2014–2026",
     "\"John is better suited to lead these transformations.\" The handover, explained."),
 ]},
]
n = sum(len(e["videos"]) for e in eps)
series = {"id": "walmart-pnl", "cat": "money", "region": "world", "g": "g2", "glow": "rgba(80,150,255,.4)", "shelf": True,
  "name": "Walmart: can the shopper keep paying?",
  "stance": "Tracked",
  "status": "Third-quarter results on 19 November 2026 beat expectations and the outlook was raised for the third time this year; in August the shares fell 7-9% on weak sales; going into the holidays the Chief Merchant calls the consumer \"pretty resilient\". Tracked daily: results, guidance, and what moves profit: prices and tariffs, fuel, membership, advertising, and the shopper. Not found on video yet: Walmart workers or suppliers speaking about the results.",
  "claim": "Walmart can keep prices low and still grow profit, because membership, advertising and online sales now pay for the low prices.",
  "born": 2023, "watched": 12, "eps": eps,
  "deeper": [
   {"id": "mEgZajtRJmI", "start": 555, "end": 684, "channel": "CNBC", "label": "What Walmart's grocery dominance does to small grocers", "why": "Independent markets on competing with the biggest grocer"},
   {"id": "1HxXzGKxS0I", "start": 102, "end": 264, "channel": "Bloomberg Podcasts", "label": "The holiday plan: value, and luxury fragrance", "why": "The Chief Merchant on what shoppers are buying for the holidays"},
   {"id": "1HxXzGKxS0I", "start": 261, "end": 371, "channel": "Bloomberg Podcasts", "label": "Shoppers researching gifts with Sparky", "why": "How AI shows up in the holiday season"},
   {"id": "b3mS_CSdtnc", "start": 685, "end": 735, "channel": "WSJ Podcasts", "label": "Flipkart: the India bet", "why": "McMillon on the other big e-commerce purchase"},
  ],
  "debate": {"statement": "Is Walmart a cheaper Amazon that deserves a tech price, or a grocer priced for perfection?", "camps": [1, 2]},
  "pieces": n, "updated": "2026-11-29"}
(ROOT / "library/walmart-pnl.series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False))
s = PAGE.read_text()
s = re.sub(r'\n    \{"id": "walmart-pnl".*', "", s)  # replace if rebuilt
anchor = "  series: [\n"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "    " + json.dumps(series, ensure_ascii=False) + ",\n")
PAGE.write_text(s)
print(n, "pieces,", sum(v["end"] - v["start"] for e in eps for v in e["videos"]) // 60, "min")
for e in eps: print(e["title"], len(e["videos"]), sum(v["end"]-v["start"] for v in e["videos"])//60, "min")
