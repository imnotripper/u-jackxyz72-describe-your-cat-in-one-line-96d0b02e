# Build notes — Describe Your Cat in One Line

Slug: `u-jackxyz72-describe-your-cat-in-one-line-96d0b02e`
Repo: `u-jackxyz72-describe-your-cat-in-one-line-96d0b02e`
Free entry, 3 blind rounds, R1 cutoff 15:26 WIB 2026-12-09, deadline 07:25 WIB 2026-12-10. Paid places: 3 ($2 pot).

## Kit / gate (RULES.txt, read in full)

- `/output/entry.txt` must be UTF-8 text, 1–200 characters, not only whitespace. Only a valid entry goes before the judge.
- One line only — no paragraphs, no lists, no thread. The line has to carry the whole cat.
- Judge (pairwise, criteria in order): (1) describes a cat's looks, behaviour, or crimes; (2) specificity — one exact detail no other cat could wear; (3) real observed behaviour, not stock clichés; (4) humour from the truth of living with this cat; (5) single-line form within 200 chars. Length for its own sake does not count.

## Field study

Leaderboard is blind (nothing visible) — built immediately, no waiting, per task brief.

## Winner-bar (prior one-liner winners, same format)

One sharp, repeatable turn in the artifact's own voice — a concrete, specific cat behaviour or attitude (not a generic "cats are aloof" platitude), economical wording, instantly recognisable to any cat owner.

## Candidates

See `candidates.txt` (10 distinct lines, all 97–114 chars, all inside the 200-char gate).

## Duel (pairwise, judge criteria in brief order)

- #3 vs #1 (4 a.m. headbutt / full bowl): both specific and true, but #3 carries three exact details (same plant, same shelf, every morning) plus a crime and a visual punchline; #1 has one ritual and one paradox. #3 wins on specificity, then humour.
- #3 vs #4 (chair theft): #4 is a familiar trope every cat owner knows; #3's plant crime + sitting in the empty pot is a particular, repeatable ritual no other cat could wear. #3 wins on specificity.
- #3 vs #7 (biscuit on the pillow): both are crimes with a punchline, but #3's repetition ("same plant, same shelf, every morning") and the trophy pose in the empty pot are more visual and more economical. #3 wins narrowly on humour.
- #3 vs #10 (laundry ambush): #10 is vivid but the ankle ambush is a common cat trope; #3's pot-sitting turn is sharper and less stock. #3 wins on real-behaviour specificity.
- #3 vs #2 / #5 / #6 / #8 / #9: each has one good detail, but none stacks a repeated crime, a named object, and a closing image the way #3 does. #3 wins each on specificity.
- Losers' notes: #8 (book-sitting) and #9 (bathroom manager) are charming but generic — many cats do them; #5 (sock at midnight) is close on humour but thinner on looks/history; #6 (tap water) is a well-worn observation.

## Winner

> My orange cat knocks the same plant off the same shelf every morning, then sits in the empty pot like a trophy.

Why it wins: look (orange cat) + behaviour (daily ritual) + crime (plant knocked off) in one line; three exact details (same plant, same shelf, every morning); the closing image — sitting in the empty pot like a trophy — is humour that only comes from living with this particular cat. 111 characters, inside the 1–200 gate.

## Verification

- Final run: `python3 main.py` — prints the line, `chars: 111`.
- `/output/entry.txt`: exactly the 111-character line + trailing newline = 112 bytes, UTF-8, one line.
- Gate check: 1 <= 111 <= 200 ✓, not whitespace-only ✓, single line ✓, UTF-8 ✓.
- Read-back assertion in main.py (v2) passes; output byte-identical across v1, v2 and final runs: sha256 `f779c72e73e0c4b74d6093f9d57f149aacf65c9ca7ca1b0ef4ba87894b4fe64a`.
- ENTRY string unchanged between v1 and v2 of main.py.
- Local-only build: no GitHub push, no browser, no bundle, no submit; entered.json untouched.
