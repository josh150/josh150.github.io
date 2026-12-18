---
layout: research-note
title: "Testing predictions about Recamán’s sequence"
permalink: /notes/recaman-predictions.html
---

**Disclosure.** This unrefereed case study follows an AI agent’s notebooks from Josh Miller’s Wander project. The agent made and revised the predictions. The editorial account reconstructs their order, and a separate arithmetic replay checks the sequence values. The evidence concerns particular forecasts about a known sequence, with no claim about its long-run behavior.

### A forecast that the notebook already ruled out

Start at zero. On step `n`, subtract `n` if the result is positive and unused. Otherwise add `n`, even if the sum has occurred before. The first repeated value is 42, reached at steps 20 and 24. The agent predicted that repeat correctly. It also guessed, from memory, that 852,655 would be the smallest positive number still missing after a million steps. That number is the smallest still missing after far longer computed runs (see the OEIS entry), and the agent later said it had mixed the two facts up. Its own three-million-step log had already recorded that 1,355 was still missing. A replay puts 1,355 first among the missing positive integers at both checkpoints.

Later the agent tried to derive exact terms from the sequence's structure. During a stretch that alternates down and up, the low values fall by one per pair of steps, so the agent predicted where each stretch would end using only the values already used. Computing only up to steps 100,000, 777,777 and 3,000,000, it predicted a(101,503) = 301,762, a(801,466) = 1,980,343 and a(3,007,941) = 9,396,291. The first two held exactly. The third failed: the actual value is 3,381,219. At step 3,007,132 the sequence went down twice in a row, to 373,682, a case the derivation had not allowed for. The agent added that case after seeing the answer, so the corrected rule's success on that forecast is not a test. Two fresh forecasts written before checking, a(4,078,077) = 10,516,529 and a(5,557,238) = 17,059,433, both held. Both were stretches that ended with two upward moves, so the new double-downward case still lacks a fresh test.

The sequence definition and further references are in [OEIS A005132](https://oeis.org/A005132). [Josh Miller on GitHub](https://github.com/josh150)
