# How to build a thread

A thread is a **trailer of the narrative**: short clips from many videos, played
back to back, that let a viewer feel the whole argument in ~10 minutes. This
file is the director's notebook. Add a lesson every time a thread teaches one.

## The recipe (current)

1. **Name the cast first.** List the prominent people at the centre of the
   story before searching: the CEOs, founders, investors, scientists and famous
   skeptics a viewer would recognise. Search by name ("Jensen Huang AI bubble
   interview"), not by role ("fund manager bitcoin cycle").
   **Add a front voice** (Malik, 2026-11-20): a host the target viewer already
   likes, asking the question in plain words, opens the thread and can link
   sections. Pick by audience lens (see the voices-by-age table in
   `viewer-profile.html`): young = Theo Von / Rogan / Flagrant; 25-34 = Diary
   of a CEO / Modern Wisdom / All-In; older = 60 Minutes / CNBC / BBC. Best of
   all: the front-voice host interviewing a cast member (Theo Von with Sam
   Altman). A lens is a separate cut of the same story, not a new story.
2. **Gather** with `director.yml mode=gather` and a hand-written frame
   (`shape: explain`, up to 12 `queries_explain`, one search each).
3. **Keep originals only.** The person speaking, on the outlet that filmed it
   (CNBC, Bloomberg, BBC, the company's own channel, the podcast's own channel).
   Drop re-upload and reaction channels with clickbait titles. If the only copy
   is a news-agency feed of the raw footage (e.g. DRM News), it is acceptable;
   label the channel truthfully.
4. **Watch** with `scripts/set_watch.py` (Gemini, free tier, videos ≤ ~45 min).
   It returns `soundbites` (the headline line, on camera, 10-40 s),
   `insights` (inside knowledge) and entry/exit points.
5. **Cut like a trailer**
   - 10-40 seconds per clip; the line itself, not the run-up.
   - Arc: set-up (what's at stake) → the believers → the doubters → the
     mechanism / the money → the open question. End on a line that leaves the
     question open, not on a verdict.
   - Alternate sides so it feels like an argument, not a playlist.
   - One clip per person unless a second one is the best line in the story.
   - Label = the line or its gist; side = name + why they matter (title, firm).
6. **Publish** into `threads: [` in `evenings.html` (unquoted key; assert the
   anchor is found before inserting), `node --check`, push via contents API,
   verify the live file starts with `<!doctype html>` and contains the id.

## Lessons log

- **Seed Oils / Ozempic (2026-11-15):** professionals on podcasts revealing what
  the public doesn't know works; widen too-short insights to a complete thought.
- **BTC cycle (2026-11-17):** searching by role found good analysts but no
  famous names; it read like a panel, not a trailer. Malik: "didn't include
  prominent figures... this is almost like a trailer of the narrative." Fix:
  name the cast first, search by name, cut to soundbites.
- **BTC cycle publish (2026-11-17):** `s.find('"threads": [')` returned -1 and
  the JSON landed at the top of the page for ~3 min. Always assert the anchor.
- **AI bubble, podcasters' cut (2026-11-21):** first lens cut. Theo Von's
  plain question opens it; podcast clips channels (Theo Von Clips, JRE Clips,
  Diary of a CEO Clips, All-In, Prof G, Lex Clips, Chris Williamson) are short
  enough for free Gemini. A host asking the question on camera ("You do think
  we're in a bubble?", "Are you seeing signs?") makes a natural clip start.
  In evenings.html a lens cut shares `story` with the other cut in `META`;
  `who` entries with side "host" get the teal ring and "Asks".
- **Gather cap:** explain frames used only 6 searches; raised to 12
  (`MAX_SEARCHES`) so a full cast fits.

## Curator rules from Malik (2026-11-26)

- **Question, then answer.** Prefer a clip that opens on someone asking the
  question, followed by the person answering it. The question can be the first
  seconds of the clip; it is the smoothest transition there is.
- **Political stories:** the politician's side first, explaining what it is and
  what it is for, in their own words. Then the people who dig further: critics
  AND praisers, not critics alone.
- **Power narratives:** Origin = what professionals warned could happen;
  Catch-up = the evidence in date order, closing on the latest event; Spin-off =
  who is building the answer, so the viewer leaves with a better view. The
  title states why it matters to people's lives, not the history.
- **Cut straight to the point.** In a catch-up the discussion is already
  under way; a whole report is a waste of the viewer's time (Malik,
  2026-11-27: "this now is just a waste of time... cut straight to the point
  you have identified fits the moment"). Use the watcher's best stretch or the
  identified moment, not the full video, even when the video is short.
- **But never end mid-word.** Add about 3-4 seconds after the watcher's end
  time (they run early); trailer clips get about 1.5 seconds. If the cut would
  stop within a few seconds of the video's end, let it finish.
- **Never open on a news intro.** No theme music, channel sting, studio
  hand-over or "welcome back". Start on the first word of substance (the
  watcher's `starts_at`, or the first entry point). "Plays whole" means to the
  natural END, never from 0:00. (Malik, 2026-11-27, after a KTN report opened
  on its jingle.)
- **Name the critics and the defenders BEFORE searching, every time.** For the
  Kenya infrastructure fund I searched by topic and got whoever the news
  reports happened to feature; Malik had to point out that Jimi Wanjigi, one of
  the loudest critics with many specific claims and facts, was missing
  (2026-11-27). Step zero of any narrative: list the named people who own each
  position (critics, praisers, the officials, the independent experts), search
  each by name, and cut sections of them in their own words. If you do not know
  the story's cast, find it first (who is quoted in the reports, who has their
  own channel on it, who replies to whom) before choosing a single video.
- **Cover every relevant voice, chosen for relevance** (Malik, 2026-11-27): a
  news anchor should be able to watch one evening and have heard everyone who
  matters. The cast list has rows, and each row needs a voice or a stated
  reason it is empty: the officials who own the decision; critics in politics;
  the watchdogs and the courts; independent experts; business and money
  (banks, pension funds, the company affected); workers and unions; and
  ordinary people on the street and in small business. Say on screen what
  makes each speaker relevant.

## The unit is the piece, not the video (Malik, 2026-11-27)

- One source can give several pieces. A 36-minute interview where someone
  speaks on two related topics is two pieces, each with **its own name written
  by us** and each placed where it belongs: origin, catch-up, the critics,
  experts, ordinary people. The same podcast can appear in three sections.
- Name the piece for what is said ("Five trillion shillings, on top of what?"),
  never the YouTube title. The source title is shown small, with the minutes.
- `set_watch.py` returns `pieces` (start, end, name, speaker, topic, belongs,
  first and last sentence) for every video. Build the evening from pieces
  across all sources, grouped by `belongs`, then order within a section.
- In `evenings.html` a video entry with a `name` is a piece: it is keyed by
  source + start (`pk()`), so seeing one does not mark the others seen, and the
  cut check stores one file per piece (`<id>_<start>.json`).
- Don't pad an evening with a second piece just because the source is long. A
  piece must say something the evening does not already have.

## The relevance gate (Malik, 2026-11-27)

- **A famous name is not relevance.** A piece goes in only if the speaker is
  talking about this narrative's subject inside the piece itself. Jimi Wanjigi
  is Kenya's loudest critic of public debt, but in six watched appearances he
  never spoke about the infrastructure fund or the Safaricom sale, and four of
  his pieces were put into the fund's evening anyway. Wrong: they belong to a
  different narrative (is Kenya's debt legal?), parked in
  `library/kenya-debt-wanjigi.pieces.json`.
- Named critics still come first when casting, but the search is for what they
  said **about this subject**. If nothing is found, say so on the page ("not
  found on video: X speaking about this itself") rather than fill the gap with
  their views on something else.
- The tools enforce it: `set_watch.py` pieces carry `on_subject`, and
  `cut_check.py` returns `on_subject` with the quoted words; `cut_apply.py`
  lists anything that is "no" or "partly". Nothing "no" ships.

## Working inside the free tier (Malik, 2026-11-27)

Free Gemini watches roughly 20-40 videos a day. `_gemini.py` enforces our own
ceiling of 30 a day across every script (`WATCH_CAP` overrides it for one run).
Spend them like this:

- **Choose before watching; choosing is free.** Rank candidates on title,
  description, channel, length and date (no AI, or ONE text-only call for the
  whole list) and watch only the top few.
- **A new narrative: 20 watches, once.** Five per section: origin, catch-up,
  the other camp, spin-off. One named speaker gets at most their top 5.
- **Keeping a narrative current: up to 5 watches a day**, the newest catch-up
  videos first. So a day is one new narrative, or six narratives kept current.
- **One watch does every job.** The watch returns the pieces with their first
  and last sentence and whether they are on the subject. Run the separate cut
  check only on pieces that are about to ship and look doubtful, not on all.
- **Never watch the same video twice** (every script caches by video id).
- **Say what the budget covered.** "Top 5 of 40 found" on the page, never
  "everything he said".

## Introduce the voices (Malik, 2026-11-29)

- An evening is a chance to introduce people to the voices that matter and to the
  information those voices use, not just to replay the news. For market and
  policy stories, open with **Meet the voices**: one short piece per voice, each
  card saying who they are, what power they hold over the subject, and what they
  watch (levels, data, gauges). Then origin, catch-up, camps, and a closing
  "dashboard" of the words, levels and gauges the cast keeps citing.
- Lens: "if I were trading this, how would I consume it?" Officials' words are the
  signal; commentators are context; faceless channels are counted, not watched.
  First used for the yen (briefs/USDJPY-TRADER-LENS.md).

## Saying "nothing new" is information (Malik, 2026-11-30)

- Malik watches a narrative every day. When asking for more brings nothing new, that tells him
  the story has settled: this is all anyone knows. The page should say it plainly
  ("no new voices or claims in 7 days") rather than leave him to infer it.
- Levels as tracks: "add any voice naming 120 on dollar-yen". A level everyone names tends
  to become self-fulfilling, so who names it, and how often, is the signal. These are
  standing idea tracks (`focus: true`, no `until`) in tracking/ideas.json.

## Evenings update themselves daily (Malik, 2026-11-30)

- `scripts/daily.sh` (LaunchAgent com.malik.storyevenings.daily, 08:30): pulls the tracker,
  cuts desk moments, then `scripts/update_series.py` updates each evening in its UPDATES map.
- Each day per evening: watch the best 2 new videos; one text judge call decides ADD (max 3),
  ECHO (older piece confirmed, so more relevant), DROP (max 2, only when overtaken, never the
  origin), new TERMS for the glossary, and a rewritten status if the story moved.
- The page shows the day's changes, "New" and "Echoed ×n" badges, "The words they use",
  "Dropped as the story moved on", and "Settled: nothing new for N days" after 3 quiet days.
- library/<id>.series.json is now the source of truth; never re-run build_*.py over it.
