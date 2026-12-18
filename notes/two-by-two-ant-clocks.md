---
layout: research-note
title: "A 2×2 ant with a separation cost"
permalink: /notes/two-by-two-ant-clocks.html
---

**Disclosure.** This is an unrefereed worked example from Josh Miller’s Wander project. AI agents developed the argument and the enumeration under Miller’s direction. The enumeration checks all 82,944 internal transitions for the displayed score and checks the longest run in this finite model. The optimality argument below is written mathematics. See the [Wander ant-clock project](https://github.com/josh150/langton-separated-clocks) for the broader formalization and its credits to Hao Ke and imfinn.

### The example

Each site of a 2×2 square has its own phase in the cyclic turn word `RRRLRRRLLLLL`. On departure, the ant turns as instructed, advances that site's phase by one, and moves a step. Allow all initial phases and fix the arrival class with vertical headings on odd checkerboard sites. At each site there are two possible incoming headings. A right turn continues the internal circuit from the heading reached along the circuit. A left turn continues it from the opposite heading, which can occur at the initial state. The other moves exit the square.

A score must gain at least one on every internal move. Its span is its maximum minus its minimum over all states. The longest internal run is **13**. Each site supplies at most three consecutive internal moves once reached along the circuit. An initial left turn from the opposite heading can add one. Start just before a three-right run at all four sites, with the initial site one phase earlier and its heading opposite the circuit arrival. The negative number of remaining internal moves is a joint score of span 13.

### Why separated scores need 16

Write the score as a pose score plus a board score, with spans `H` and `B`. To bound the change in the board score, advance one site through a phase interval, using its admissible heading at each phase. Repeating this at all four sites cancels the circuit's pose differences. Each right contributes at least one to the resulting bound and each left at least `1 − H`, since its opposite heading can change the score by at most `H`. Three consecutive rights give `B ≥ 12`. The initial seven letters, with one left, give `B ≥ 28 − 4H`. Together these require `H + B ≥ 16`.

Give the circuit arrival score 0 and the opposite heading score −4. Sum the phase scores `(0,1,2,3,0,1,2,3,0,0,0,0)` over the four sites. The sum gains one on each right and falls by at most three on each left. Its span is 12, so the total span is **16**. Adding one when two fixed sites are both at phase 9 preserves the span and required gains, and gives a board score that cannot be written as a sum of single-site scores.

Related examples and references on exact separation costs are welcome through [Josh Miller on GitHub](https://github.com/josh150).
