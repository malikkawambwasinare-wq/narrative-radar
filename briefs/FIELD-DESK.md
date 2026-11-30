# Your field's desk: the curator of your day

Status: direction from Malik, 30 Nov 2026. Not built yet.

## What he asked

> "If I work in health care then I can get a curation of the industry's news...
> say a minister speaks about health care workers... I should get an update
> with a brief of what that is, instead of spending so much time to watch a
> whole interview or a video later. It is just more efficient."

## What it is

You say what you do (health care worker in Kenya; SACCO manager in Tanzania;
FX trader). The desk tracks the people and bodies that decide things in that
field and gives you, each morning:

1. **The brief first, in text.** "Health CS Duale said nurses on contract will
   be absorbed from July; no figure for arrears." Two lines: who, what changed,
   what it means for you. Reading it should be enough.
2. **The proof, timed.** The 20-90 seconds where they say it, one tap away,
   not the 50-minute interview.
3. **Why it reached you.** "Because you said: nurse, Kenya, public sector."

## How it maps onto what exists

| Need | Already built | Missing |
|---|---|---|
| Find the videos | tracking/narratives.json (queries + match), daily tracker | A track generated from a profession, not typed by hand |
| Watch once, cut the moment | scripts/moments.py (speaker, credential, line, gist, horizon, timed) | Officials and unions as first-class speakers; local-language outlets |
| Show it | "Your desk" in evenings.html (tracks, moments, play your update) | Text-first brief card; "what it means for you" line |

## The field's cast (the "Meet the voices" rule, applied to a profession)

For each field, list the rows before searching, as THREADS.md says for
stories:
- the officials who decide (minister, permanent secretary, regulator, county);
- the bodies that pay or license (insurer, council, board, central bank);
- the workers' side (unions, associations);
- the independent experts and the press that cover the beat;
- the companies most affected.

Health care, Kenya, first cut: Ministry of Health (CS, PS), SHA (Social
Health Authority), KMPDC, Nursing Council, KMPDU and KNUN (unions), the
Council of Governors health committee, and the outlets that film them
(Citizen TV, NTV, KTN, K24, Capital FM).

## Cost (free tier)

One profession = one track = up to 5 watches a day (THREADS.md budget). The
moments are tagged against every track, so a minister's statement watched for
health care also feeds a "public sector pay" or "Kenya budget" desk. Text
briefs cost nothing extra: the gist comes from the same watch.

## First slice

1. A "What do you do?" chooser on the desk (field + country), saved on the
   device.
2. One hand-built field track (Kenya health care) with its cast queries.
3. Moments shown as brief cards: the text first, the clip on tap.
4. Judge it on one week of real mornings before adding fields.

## Platform risk (Malik, 30 Nov 2026: "YouTube would never want to do that... they would want to buy us")

- A text brief that replaces watching cuts against YouTube's model (watch time,
  ads). Expect them to copy it (their own AI summaries / "Ask") or restrict
  API use before they buy anything. Check the YouTube API Services terms on
  summaries before shipping text-first briefs.
- Stay on their side of the line: every brief carries the timed clip, played in
  their embedded player with their ads. We send attention to the exact moment;
  we never host, download or strip ads.
- What a platform can't copy quickly, and what a buyer would pay for: the cast
  per field, the shared library of cut moments, track records of who said
  what. Summaries alone are a feature, not a company.
