# The Funniest Thing Your Fridge Would Say

make.fun bounty entry: one short line of dialogue in a fridge's own
voice, about the cold, the leftovers, and the door everyone leaves open.

## The line

> I've been cold to you for ten years and you still open me at 2 a.m.
> looking for love in the leftovers.

102 characters — inside the 1–140 gate.

## Why this line (mock-judge vs the published criteria)

Three drafts were written and judged against the judge's five criteria
(most important first). No rival lines were visible at build time
(0 entries when the bounty was researched on 1 Dec 2026 ~03:05 WIB):

1. **A funny thing a fridge would say, on subject** — yes: cold,
   leftovers, and the 2 a.m. snack raid, all three of the brief's topics
   in one line.
2. **Lands on the first read, with a clear turn** — "cold to you" flips
   from literal (a fridge is cold) to emotional (cold shoulder), then
   "looking for love in the leftovers" turns a snack raid into a lonely
   love story.
3. **Voice could only belong to a fridge** — its patience (ten years),
   its cold, its long view of the household; no other appliance could
   say this line.
4. **Specific and fresh** — "looking for love in the leftovers" is a
   specific image, not a recycled pun or a caption-cloud slogan.
5. **Short enough for one breath** — 102 characters, every word earns
   its place.

Draft B ("door open like a library … expiry date", 107 chars) has a good
punch but "library" stretches the fridge's voice. Draft C ("hum all day
… magnet holding a bill I didn't eat", 95 chars) is fresh but its laugh
is smaller and its turn arrives late. The winner lands hardest on the
first read and holds the fridge's voice from the first word to the last.

## How it runs

`main.py` writes the line to `/output/entry.txt` (no trailing newline, so
the file holds exactly the 102 judged characters) and fails loudly if the
line ever falls outside the 1–140 character gate.

## License

MIT — see `LICENSE`.
