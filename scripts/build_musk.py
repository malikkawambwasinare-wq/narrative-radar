#!/usr/bin/env python3
"""Build "Expanding consciousness" (Musk's frame: intelligence and strength as products) into evenings.html."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PAGE = Path.home() / "Claude/radar-site/evenings.html"
W = {json.loads(f.read_text())["videoId"]: json.loads(f.read_text()) for f in (ROOT / "watch/musk-consciousness").glob("*.json")}
s2 = lambda t: sum(int(x) * 60 ** i for i, x in enumerate(reversed(t.split(":"))))


def S(vid, a, b, name, role, why, pre=1, post=3, camp=None):
    d = W[vid]; L = s2(d["length"])
    v = {"id": vid, "title": d["title"], "channel": d["channel"], "length": d["length"], "published": d["published"][:10],
         "name": name, "role": role, "why": why, "start": max(0, s2(a) - pre), "end": min(L, s2(b) + post), "sells": "", "note": ""}
    if camp: v["camp"] = camp
    return v


MUSK = "Elon Musk · CEO of Tesla and SpaceX, founder of xAI and Neuralink"
ALT = "Sam Altman · CEO, OpenAI"
HUANG = "Jensen Huang · CEO, Nvidia"
ADC = "Brett Adcock · founder and CEO, Figure"
ZUB = "Shoshana Zuboff · Harvard professor emerita, author of The Age of Surveillance Capitalism"
HAR = "Yuval Noah Harari · historian, author of Sapiens"
ACE = "Daron Acemoglu · MIT economist, 2024 Nobel laureate"
eps = [
 {"n": "Episode 1", "title": "Meet the voices",
  "why": "Who is selling the future and who is questioning it. One short line each.",
  "videos": [
   S("MjWlqYOfFpA", "02:00", "02:08", "\"Increase the scope and scale of human consciousness\"", MUSK, "His stated purpose behind SpaceX, xAI, Neuralink and Optimus.", pre=3),
   S("IWqve2SlIeY", "00:03", "00:15", "\"Intelligence as a utility... people buy it from us on a meter\"", ALT, "Intelligence sold like electricity."),
   S("mP-TyDeVoUU", "04:46", "05:15", "\"Not supercomputers, AI factories\"", HUANG, "He sells the machines that make intelligence."),
   S("g1ESjEGG1SM", "29:35", "29:50", "\"Little under half of GDP is human labor\"", ADC, "Why humanoid robots are pitched as the biggest business."),
   S("fwNYjshqZ10", "01:31", "02:08", "\"Private human experience has been claimed for the marketplace\"", ZUB, "The age when people themselves were the product."),
   S("QiT2yK-5-yg", "00:38", "01:17", "\"AI is not just another tool. It is an agent\"", HAR, "Why this time is different."),
   S("UXK-LJ1VoDs", "19:40", "19:50", "\"We don't see much improvement in productivity\"", ACE, "The sceptic with the data.", pre=4),
 ]},
 {"n": "Episode 2", "title": "Origin: what Musk means by consciousness",
  "why": "In his own words: understanding the universe needs more minds, and more places for them to live. Everything else in this evening (AI, robots, brain chips) he frames as serving that.",
  "videos": [
   S("MjWlqYOfFpA", "01:30", "04:42", "The meaning of life, and why we must be multiplanetary", MUSK,
     "\"Life insurance for life collectively.\" At the World Government Summit.", pre=0),
   S("kZAGxQBY8Tw", "00:50", "02:25", "\"The light of consciousness should not be extinguished\"", MUSK,
     "The defensive reason and the inspiring one.", pre=0),
 ]},
 {"n": "Episode 3", "title": "Before: when humans were the product",
  "why": "The previous era of technology sold people: their time, attention and private experience, turned into predictions and sold on. This is the 'commoditising humans' the evening starts from.",
  "videos": [
   S("fwNYjshqZ10", "00:06", "03:10", "Surveillance capitalism: experience turned into prediction products", ZUB, "The definition, from the person who named it.", pre=0),
   S("T_mM2rXPi3w", "01:28", "03:12", "\"Digital technology has been hijacked\"", ZUB, "How the promise of empowerment became extraction.", pre=0),
   S("7FzNUc-ZFv4", "22:28", "23:42", "When algorithms decide and nobody understands them", HAR, "\"In 20 years... exactly zero\" will understand the financial system.", pre=0),
 ]},
 {"n": "Episode 4", "title": "Intelligence as a product",
  "why": "Intelligence moves from something people have to something companies make and sell: by the token, from 'AI factories', even from data centres in space, and one day wired into the brain.",
  "videos": [
   S("IWqve2SlIeY", "00:03", "01:16", "AI as a utility, bought on a meter", ALT, "", pre=0),
   S("IWqve2SlIeY", "05:51", "06:24", "\"Our business is going to look like selling tokens\"", ALT, "What exactly is being sold: units of thinking."),
   S("mP-TyDeVoUU", "04:46", "07:41", "AI factories produce intelligence", HUANG, "The factory metaphor, from the man who builds them.", pre=0),
   S("k3Un1TizSNg", "12:02", "13:40", "A gigawatt of AI compute a year, in space", MUSK, "Intelligence manufactured at industrial scale.", pre=0),
   S("VTNQJ8Z5nic", "00:10", "02:53", "Humans as cyborgs: Neuralink and symbiosis with AI", MUSK,
     "With Joe Rogan: why he wants a high-bandwidth link between brain and AI.", pre=0),
 ]},
 {"n": "Episode 5", "title": "Strength as a product",
  "why": "Physical work becomes a product too: humanoid robots sold or rented to do what human bodies did.",
  "videos": [
   S("rEh06X4YMwk", "00:00", "00:43", "\"Humanoid robots will be the biggest product ever\"", MUSK, "\"The demand will be insatiable.\"", pre=0),
   S("rEh06X4YMwk", "02:45", "03:53", "Robots that teach themselves by self-play", MUSK, "How a robot learns a job without a human teacher.", pre=0),
   S("mP-TyDeVoUU", "01:28", "04:45", "Physical AI and robotics", HUANG, "Nvidia's bet: AI that moves in the real world.", pre=0),
   S("g1ESjEGG1SM", "03:00", "06:31", "Scaling humanoid production", ADC, "From prototypes to factory lines.", pre=0),
   S("Eu5mYMavctM", "00:25", "02:30", "Figure 03: the product, demonstrated", "Figure · company demonstration", "What the product looks like.", pre=0),
 ]},
 {"n": "Episode 6", "title": "What it means for people",
  "why": "Musk's answer is abundance: work becomes optional. The critics ask who controls the machines, and whether the gains are even there yet.",
  "videos": [
   S("qfMNQ7Jtljs", "00:02", "00:23", "\"Working will be optional\" in 10 or 15 years", MUSK, "", pre=0,
     camp={"position": "Abundance", "watch_for": "A date: 10 to 15 years."}),
   S("N2-_KQLB54k", "00:36", "06:00", "The mission: sustainable abundance", MUSK, "Tesla's 2025 shareholder meeting.", pre=0,
     camp={"position": "Abundance", "watch_for": "Robots as the source of plenty."}),
   S("pMjWLDvnApg", "19:07", "20:10", "\"AI is creating jobs\"", HUANG, "The builder's reply to job fears.",
     camp={"position": "Abundance", "watch_for": "Who gets the new jobs."}),
   S("4qGz2uFuRvs", "00:13", "03:20", "\"People are right to be anxious\"", ALT, "Even the seller admits the industry hasn't explained how people stay in control.", pre=0),
   S("MjWlqYOfFpA", "10:13", "13:25", "The danger of AI much smarter than us", MUSK, "Musk's own warning.", pre=0),
   S("UXK-LJ1VoDs", "11:31", "13:50", "\"AI is an information technology, not an automation technology\"", ACE, "Why he doubts the robots-replace-us story.", pre=0,
     camp={"position": "Power and control", "watch_for": "Productivity numbers, not promises."}),
   S("t1gLIc9ebiE", "00:26", "02:20", "The economic storm: AI, ageing, globalisation", ACE, "", pre=0),
   S("7FzNUc-ZFv4", "11:31", "13:00", "Algorithmic totalitarianism", HAR, "The worst case if intelligence is owned by a few.", pre=0,
     camp={"position": "Power and control", "watch_for": "Who owns the data and the machines."}),
   S("UXK-LJ1VoDs", "27:44", "28:02", "\"AI will work alongside humans\"", ACE, "His closing view.", pre=2),
 ]},
]
terms = [
 {"term": "Scope and scale of consciousness", "meaning": "Musk's stated mission: more minds, smarter minds, on more planets, to understand the universe.", "who": "Elon Musk"},
 {"term": "The light of consciousness", "meaning": "Why he wants humans multiplanetary: so life and awareness survive a disaster on Earth.", "who": "Elon Musk"},
 {"term": "Sustainable abundance", "meaning": "Tesla's mission: robots and AI producing so much that scarcity, and the need to work, fade.", "who": "Elon Musk"},
 {"term": "Intelligence as a utility", "meaning": "AI sold like electricity, on a meter, by the token.", "who": "Sam Altman"},
 {"term": "AI factories", "meaning": "Data centres described as factories whose product is intelligence (tokens).", "who": "Jensen Huang"},
 {"term": "Physical AI", "meaning": "AI that acts in the physical world: robots, cars, humanoids.", "who": "Jensen Huang"},
 {"term": "Surveillance capitalism", "meaning": "Turning private human experience into data and selling predictions of what people will do.", "who": "Shoshana Zuboff"},
 {"term": "AI as an agent", "meaning": "AI that decides and changes by itself, not a tool someone uses.", "who": "Yuval Noah Harari"},
]
for t in terms: t["added"] = "2026-12-02"
n = sum(len(e["videos"]) for e in eps)
series = {"id": "musk-consciousness", "cat": "world", "region": "world", "g": "g5", "glow": "rgba(150,110,220,.4)", "shelf": True,
  "name": "Expanding consciousness: when intelligence and strength become products",
  "stance": "Tracked",
  "status": "Musk frames SpaceX, xAI, Neuralink and Optimus as one mission: expand the scope and scale of consciousness. The arc: from technology that sold people (attention, data) to technology that sells intelligence (AI by the token) and strength (humanoid robots). Builders say abundance and optional work within 10-15 years; critics (Acemoglu, Harari, Zuboff) ask who owns it and point out productivity hasn't moved yet. Tracked daily.",
  "claim": "Technology is moving from selling people to manufacturing what people were: their intelligence and their strength.",
  "born": 2019, "watched": len(W), "eps": eps, "terms": terms,
  "deeper": [
   {"id": "pMjWLDvnApg", "start": 793, "end": 1031, "channel": "Special Competitive Studies Project", "label": "Re-industrialising America through AI", "why": "Huang on AI as a new industry"},
   {"id": "QiT2yK-5-yg", "start": 808, "end": 1111, "channel": "Yuval Noah Harari", "label": "Should AI have legal personhood?", "why": "Harari at Davos 2026"},
   {"id": "g1ESjEGG1SM", "start": 1581, "end": 1947, "channel": "Sourcery", "label": "The hardest problems in robotics", "why": "Adcock on what still doesn't work"},
  ],
  "debate": {"statement": "When intelligence and strength are products, do people get abundance, or lose power?", "camps": ["Abundance", "Power and control"]},
  "pieces": n, "updated": "2026-12-02"}
(ROOT / "library/musk-consciousness.series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False))
s = PAGE.read_text()
s = re.sub(r'\n    \{"id": "musk-consciousness".*', "", s)
anchor = "  series: [\n"
assert s.count(anchor) == 1
PAGE.write_text(s.replace(anchor, anchor + "    " + json.dumps(series, ensure_ascii=False) + ",\n"))
print(n, "pieces,", round(sum(v["end"] - v["start"] for e in eps for v in e["videos"]) / 60), "min")
for e in eps: print(" ", e["title"], len(e["videos"]), round(sum(v["end"]-v["start"] for v in e["videos"])/60,1))
