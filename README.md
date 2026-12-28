# Erdős Problem 654 on few lines in two perpendicular directions

For a planar set of `n` points with no four on a circle, `d(x)` is the number of distinct distances from `x`. The question of the problem was
answered in the negative by T. Feng et al. ([arXiv:2601.22401](https://arxiv.org/abs/2601.22401)). The known sets with small `max d` for large `n` lie on a few lines in two perpendicular directions. Proved here, for
at most `k` lines in each of the two directions:

* `max d >= (5/7 - o(1)) n` for every fixed `k`;
* for `k = 2` the exact constant is `8/11`: `max d >= (8/11 - o(1)) n`, and sets of `n` points on three lines with `max d <= ceil((8n-2)/11)` exist for every `n >= 4`.

* `PROOF.md`: statement, known results, full proof, limits.
* `body.md`: short version.
* `check_construction.py`, `check_modp.py`: two separate checks of the construction for finite `n`, with controls.
* `check_lemmas.py`: tests of single steps of the lower bound proof (the lower bound itself is proved by hand).
* `run_all.sh`: runs all three (about 40 seconds; needs numpy and sympy) and exits non-zero on any failure. `logs/`: last output.
* `NOTES.md`: searches for prior work, attempts that did not work, doubts.

## Use of AI

The proofs, the programs and the texts were written by Claude Opus 5.6 in Claude Code at the request of Daniel Seijo.
No human mathematician has checked them.
