#!/usr/bin/env python3
"""Build the AI-mathematics evening from watch/ai-maths pieces and insert it into evenings.html.

Malik (2026-11-30): track the advances in mathematics due to AI: the breakthroughs,
who was on each team, how AI-assisted teams compare with teams that don't use AI,
and the real outcomes now and later, across industries.
"""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PAGE = Path.home() / "Claude/radar-site/evenings.html"
W = {}
for f in (ROOT / "watch/ai-maths").glob("*.json"):
    d = json.loads(f.read_text()); W[d["videoId"]] = d
s2 = lambda t: sum(int(x) * 60 ** i for i, x in enumerate(reversed(t.split(":"))))


def P(vid, start, name, role, why, note="", camp=None, pad=3, end=None):
    d = W[vid]
    p = next((p for p in d["watch"]["pieces"] if p["start"] == start), None)
    if p is None:                       # a hand-picked window (e.g. an entry point inside a long piece)
        assert end, (vid, start)
        p = {"start": start, "end": end, "on_subject": "yes"}
    assert p["on_subject"] != "no", (vid, start)
    a, b = s2(p["start"]), s2(end or p["end"]) + pad
    L = s2(d["length"]); b = L if L - b < 6 else min(b, L)
    v = {"id": vid, "title": d["title"], "channel": d["channel"], "length": d["length"], "published": d["published"][:10],
         "name": name, "role": role, "why": why, "start": a, "end": b, "sells": "", "note": note}
    if camp: v["camp"] = camp
    return v


def have(vid): return vid in W


TAO = "Terence Tao · UCLA, Fields Medal 2006"
eps = [
 {"n": "Episode 1", "title": "Meet the voices",
  "why": "The mathematicians whose word decides what counts, and the builders of the tools. One short piece each: who they are, why they matter, what they are watching.",
  "videos": [
   P("5f9IgCnsYHE", "00:00", "\"About 50 solved with AI, about 600 to go\"", TAO,
     "The mathematician everyone asks. He keeps the count on the Erdős problems, the clearest scoreboard there is."),
   P("EsR15-VXQIo", "03:29", "From olympiad silver to gold in a year", "Sir Timothy Gowers · Collège de France and Cambridge, Fields Medal 1998",
     "He endorsed OpenAI's Erdős result, and he is building tools so AI proofs can be read, not just trusted."),
   P("SvO2PYUhGmA", "11:50", "Humans and AI in the maths of the future", "Kevin Buzzard · Imperial College London",
     "He leads the project putting Fermat's Last Theorem into Lean, the proof checker every AI claim now leans on."),
   P("zqzk43bSdDI", "02:21", "What a proof checker actually checks", "Leo de Moura · creator of Lean",
     "The person behind the software that says \"verified\". When a claim says Lean-checked, this is what it means."),
   P("Ya23XsjcjFc", "00:04", "How a working mathematician uses AI every day", "Daniel Litt · University of Toronto",
     "The careful middle: uses the tools daily, and calls out claims that don't hold."),
   P("G8HMa_tgM34", "13:31", "What AI is genuinely good at: the counter-example", "Martin Hairer · EPFL and Imperial, Fields Medal 2014",
     "An expert on the equations behind fluids and noise, the field of the Navier-Stokes claim."),
   P("kMB8WeXrkQM", "05:53", "How fast it sped up", "James Maynard · Oxford, Fields Medal 2022",
     "He called the progress \"absolutely frightening\" and wants politicians involved."),
   P("NYM8TGA59gc", "10:07", "A maths AI company's scorecard", "Tudor Achim · CEO, Harmonic (Aristotle)",
     "A builder: his company sells a theorem prover whose every answer is checked in Lean."),
   P("mTPyjR3qmTA", "03:25", "The needle problem she solved without AI", "Hong Wang · NYU and IHES, Fields Medal 2026",
     "With Joshua Zahl she proved the Kakeya conjecture in three dimensions, the year's biggest human-only result.", end="04:46"),
 ]},
 {"n": "Episode 2", "title": "Origin: from olympiad to research",
  "why": "2024: AI reaches silver at the International Mathematical Olympiad. 2025: gold, from both OpenAI and Google DeepMind. Then the first claims on real research problems, and the first embarrassment.",
  "videos": [
   P("Bk1_7z20vnA", "00:00", "The timeline, in under three minutes", "Rowland Manthorpe · Sky News, science and technology correspondent",
     "Silver in 2024, gold in 2025, and the research claims that followed."),
   P("xlXIi6GZNGY", "01:20", "July 2025: two labs claim olympiad gold", "Jasper Zhang · IMO gold medallist",
     "Someone who won gold himself, on what the AI golds did and did not show."),
   P("LJjfHX-kEOE", "03:04", "The first embarrassment, then a real result", "Firstpost · Vantage newsroom",
     "OpenAI said GPT-5 solved 10 Erdős problems; the answers were already published. Seven months later, Gowers and Noga Alon endorsed a new one."),
 ]},
 {"n": "Episode 3", "title": "Catch-up: 2026, claim by claim",
  "why": "In date order. Each claim with the team behind it: which lab, which people, and whether a proof checker signed it off.",
  "videos": [
   P("LJjfHX-kEOE", "01:40", "May: an 80-year-old Erdős conjecture falls", "Firstpost · Vantage newsroom",
     "Team: OpenAI's internal reasoning model. It borrowed ideas from number theory instead of searching by brute force."),
   P("PsWR1rQEWYo", "11:28", "September: humans with AI, then OpenAI alone, on Navier-Stokes", "Quanta Magazine",
     "Team one: mathematicians Tristan Buckmaster and Levent Alpoge working with AI models. Team two: OpenAI, which then claimed the same result. Checked in Lean.",
     end="12:47"),
   P("G8HMa_tgM34", "01:14", "\"Corporate brute-forcing\" of a million-dollar problem", "Martin Hairer · Fields Medal 2014",
     "A Fields medallist in that exact field on how the Navier-Stokes result was reached."),
   P("GweKOBSJvEY", "00:00", "October: OpenAI releases hundreds of findings at once", "Becky Quick · CNBC Squawk Box",
     "The business press meets the maths story: hundreds of results across algebra, number theory and logic."),
   P("bAnwMdfcMVw", "05:58", "\"The biggest advance on Riemann in 50 years\"", TAO,
     "Tao on OpenAI's quasi-Riemann result: big, and still short of the real thing."),
   P("fvN_vCRuBec", "00:15", "November: a mathematician and Claude claim the Riemann Hypothesis", "Peter O'Brien · FRANCE 24",
     "Team: Levent Alpoge working with Anthropic's Claude. The proof is 17 million lines of Lean code."),
   P("PjGlt3y-Nco", "00:51", "Two proofs on the same day: one with AI, one without", "Jon Keating · Oxford, number theorist",
     "Claude's Lean-checked proof, and Alessandro Masullo's 940-page human manuscript."),
   P("Bk1_7z20vnA", "03:43", "Why it is speeding up", "Rowland Manthorpe · Sky News",
     "Maths suits AI: hard to solve, easy to mark. And labs now use AI to build the next AI."),
 ]},
 {"n": "Episode 4", "title": "Who did it: AI teams and human-only teams",
  "why": "No one publishes a clean breakthrough rate for teams with AI against teams without, so this compares like with like: the same problem done both ways, the team structures, and the scoreboard Tao keeps (about 50 Erdős problems solved with AI help, about 600 open, pure one-shot AI solutions now rare).",
  "videos": [
   P("mTPyjR3qmTA", "02:19", "Human-only: two mathematicians, years of work, sticky Kakeya sets", "Hong Wang · Fields Medal 2026",
     "The baseline. Wang and Zahl, no AI, the idea that cracked the 3D case."),
   P("PjGlt3y-Nco", "18:50", "The same problem both ways: Masullo's proof against Claude's", "Jon Keating · Oxford",
     "The cleanest comparison of the year: a human strategy and an AI strategy for the Riemann Hypothesis, side by side."),
   P("PjGlt3y-Nco", "02:46", "\"Maths is becoming a team sport\"", "Jon Keating · Oxford",
     "Who gets the credit when the team is a mathematician and a model."),
   P("bAnwMdfcMVw", "01:15", "The end of the lone hero", TAO,
     "Why the industrial era favours large teams with machines over individual geniuses."),
   P("5f9IgCnsYHE", "01:11", "Jumping machines: higher than us, often the wrong way", TAO,
     "Where AI teams beat human teams, and where they still lose: partial progress."),
   P("Ya23XsjcjFc", "05:02", "Bridging fields no single human knows", "Daniel Litt · University of Toronto",
     "The real edge of AI-assisted teams: reading across every specialty at once."),
 ]},
 {"n": "Episode 5", "title": "Real, or hype? The camps",
  "why": "Everyone agrees something big happened. They disagree on what it is worth when no human can read the proof.",
  "videos": [
   P("SvO2PYUhGmA", "00:41", "Finish the game: let the machines complete maths", "Kevin Buzzard · Imperial College London",
     "The optimist with the checker in hand.",
     camp={"position": "It's real, and it changes the job", "watch_for": "Everything rests on Lean being right."}),
   P("EsR15-VXQIo", "10:35", "The black box, and why struggle matters", "Sir Timothy Gowers",
     "He accepts the results and worries about what is lost.",
     camp={"position": "Results without understanding", "watch_for": "He is building a fix, not just complaining."}),
   P("G8HMa_tgM34", "09:36", "Why AI proofs make trust harder", "Martin Hairer · Fields Medal 2014",
     "When a proof is too long to read, who vouches for it?",
     camp={"position": "Results without understanding", "watch_for": "Trust, not correctness."}),
   P("bAnwMdfcMVw", "07:40", "\"Strip-mining\" mathematics", TAO,
     "AI uses up the problems young mathematicians used to train on.",
     camp={"position": "Results without understanding", "watch_for": "A cost that shows up in ten years, not now."}),
   P("fvN_vCRuBec", "01:26", "The anti-climax", "Tony Padilla · physicist, University of Nottingham",
     "A physicist on what it feels like when the answer arrives with no story.",
     camp={"position": "Results without understanding", "watch_for": "Joy, not truth."}),
   P("GweKOBSJvEY", "08:07", "\"The one-shot maths solver is a myth\"", "Tristan Buckmaster · NYU",
     "He worked on Navier-Stokes himself. His account: OpenAI used 10,000 agents and millions in compute, racing Anthropic. OpenAI's side is not in this clip.",
     camp={"position": "Check the claims", "watch_for": "Compute and credit, not whether the maths is right."}),
   P("zqzk43bSdDI", "08:29", "What a proof is, when no one reads it", "Alex Kontorovich · Rutgers",
     "The question underneath all the others.",
     camp={"position": "Check the claims", "watch_for": "Verification is not understanding."}),
 ]},
 {"n": "Episode 6", "title": "What it changes, now and later",
  "why": "Out of the seminar room: encryption and your bank, safe software, physics and engineering, research itself, and the people who do maths for a living.",
  "videos": [
   P("elXsQ9xP6g4", "01:34", "The Bank of England raises encryption", "Richard Quest · CNN",
     "Now: a central bank warns that AI maths could reach the codes banks rely on."),
   P("elXsQ9xP6g4", "03:35", "The RSA rumour, and what is actually known", "Kevin Curran · Ulster University, cybersecurity",
     "Now: no confirmed break. Later: AI against AI, and post-quantum codes."),
   P("nOrep8CAynk", "04:47", "Scott Aaronson's clarification", "Ryan McBeth · security analyst",
     "Now: what the leading complexity theorist actually wrote, against what social media said."),
   P("bgONnPA8QU8", "08:01", "AI code-breaking and the need to swap codes fast", "Daniel Shiu · Professor of Cryptography",
     "Later: banks need to change their encryption quickly when a crack appears."),
   P("NYM8TGA59gc", "07:33", "Software that cannot fail", "Tudor Achim · CEO, Harmonic",
     "Now and later: aircraft, chips and medical devices, checked by the same proof tools."),
   P("wCRzZ0ccP_0", "03:08", "Physics next: an AI-assisted cosmic-strings result", "Matt O'Dowd · PBS Space Time, astrophysicist",
     "Later: the same methods move from pure maths into physics."),
   P("1KitV-zjy18", "02:41", "The career crisis for young mathematicians", "Sky News",
     "Now: PhD students asking whether the job still exists."),
   P("Ya23XsjcjFc", "06:20", "What maths looks like in 2030", "Daniel Litt · University of Toronto",
     "Later: a careful forecaster on autonomous research."),
 ]},
]

# Industry voices watched last (watched on a later pass); slot them in when present.
extra = []
for vid, start, name, role, why in [
    ("1r7OD-izBS0", "06:24", "Checking what AI agents write", "Byron Cook · AWS, Automated Reasoning", "Now: the proof methods behind maths checking now guard cloud security and AI agents' code."),
    ("K05Dh-QjM8c", "06:15", "The \"designless\" chip era", "Azalia Mirhoseini · co-founder, Ricursive (ex-Google AlphaChip)", "Now and later: chip layout as a maths search problem."),
    ("DWMZYqS79VA", "06:08", "AI as a general problem solver", "Demis Hassabis · CEO, Google DeepMind", "Later: from maths to drug discovery and materials."),
]:
    if have(vid):
        extra.append(P(vid, start, name, role, why))
eps[5]["videos"][5:5] = extra

n = sum(len(e["videos"]) for e in eps)
series = {"id": "ai-maths", "cat": "world", "region": "world", "g": "g3", "glow": "rgba(120,140,230,.4)", "shelf": True,
  "name": "AI is doing new maths: what's real, who did it, what it changes",
  "stance": "Tracked",
  "status": "Two Millennium Prize problems were claimed with AI in 2026: Navier-Stokes (September; Buckmaster and Alpoge with AI, then OpenAI) and the Riemann Hypothesis (November; Levent Alpoge with Claude, 17 million lines checked in Lean; Alessandro Masullo's human-only manuscript the same day). Neither prize can be awarded until two years after publication. Tao's count on the Erdős problems: about 50 solved with AI help, about 600 open. The year's top human-only result: Hong Wang and Joshua Zahl's 3D Kakeya proof (Fields Medal 2026). The RSA-encryption rumour is unconfirmed. No clean breakthrough rate for AI against non-AI teams exists; this evening compares like with like. Tracked daily.",
  "claim": "AI is now producing real mathematics, but who understands it, who gets credit, and what it unlocks are still open.",
  "born": 2024, "watched": len(W), "eps": eps,
  "deeper": [
   {"id": "Bk1_7z20vnA", "start": 335, "end": 537, "channel": "Sky News", "label": "AI doing the research on AI", "why": "Rowland Manthorpe on the loop that speeds everything else up"},
   {"id": "c79PsbkHw4A", "start": 983, "end": 1395, "channel": "Stand-up Maths", "label": "AI against human mathematics", "why": "Matt Parker weighs the Navier-Stokes claim and the drama around it"},
   {"id": "PjGlt3y-Nco", "start": 709, "end": 1013, "channel": "Numberphile", "label": "Claude went back to an idea from 1850", "why": "Jon Keating on how the AI's Riemann proof actually works"},
   {"id": "sVEcpLAVykg", "start": 1424, "end": 1644, "channel": "Hard Fork", "label": "The shift to \"big maths\"", "why": "Tao on what a maths team looks like now"},
   {"id": "PjGlt3y-Nco", "start": 1411, "end": 1575, "channel": "Numberphile", "label": "Next target: Birch and Swinnerton-Dyer", "why": "What falls next, and why it matters to cryptography"},
   {"id": "hRpcWpAeWng", "start": 747, "end": 1179, "channel": "Quanta Magazine", "label": "The proof of the 3D Kakeya conjecture", "why": "Hong Wang, Joshua Zahl and Terence Tao: the human-only breakthrough in full"},
   {"id": "PjGlt3y-Nco", "start": 294, "end": 533, "channel": "Numberphile", "label": "What the Riemann Hypothesis says, via prime counting", "why": "Jon Keating's plain explanation of the problem itself"},
   {"id": "sVEcpLAVykg", "start": 817, "end": 1005, "channel": "Hard Fork", "label": "How AI scoops mathematicians", "why": "Tao on being beaten to your own result"},
   {"id": "xlXIi6GZNGY", "start": 572, "end": 948, "channel": "Latent Space", "label": "Why olympiad maths is not research maths", "why": "Jasper Zhang on what the gold medals did not prove"},
  ],
  "debate": {"statement": "Is it maths if no human understands the proof?", "camps": [4, 5]},
  "pieces": n, "updated": "2026-11-30"}
(ROOT / "library/ai-maths.series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False))
s = PAGE.read_text()
s = re.sub(r'\n    \{"id": "ai-maths".*', "", s)
anchor = "  series: [\n"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + "    " + json.dumps(series, ensure_ascii=False) + ",\n")
PAGE.write_text(s)
print(n, "pieces,", sum(v["end"] - v["start"] for e in eps for v in e["videos"]) // 60, "min")
for e in eps: print(" ", e["title"], len(e["videos"]), sum(v["end"] - v["start"] for v in e["videos"]) // 60, "min")
