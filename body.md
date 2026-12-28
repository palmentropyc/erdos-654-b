## Statement

`d(x)` is the number of distinct distances from a point `x` of a finite planar set to its other points. Erdős asked whether every set of `n`
points with no four on a circle has a point with `d(x) >= (1-o(1))n`. T. Feng et al. answered this in the negative ([arXiv:2601.22401](https://arxiv.org/abs/2601.22401)); nothing here re-answers it. New here are lower bounds for sets on few lines in two perpendicular directions, and the exact constant for two lines in each direction.

## Known

* The set of Feng et al. lies on two perpendicular lines and has `max d < 3n/4`.
* One line in each direction: the best constant is exactly `3/4` ([ai-math-notes/erdos-654](https://github.com/ai-math-notes/erdos-654), Theorems 1 and 2). The same note conjectures the lower bound `(3/4-o(1))n` for every bounded number of lines.
* Sets on `k` lines in any directions: `max d >= n/3 + 2n/(3k) - O(k n^{8/9})` ([ukniusanqian-alt/erdos654-notes](https://github.com/ukniusanqian-alt/erdos654-notes), from Theorem B).
* Our companion note [palmentropyc/erdos-654](https://github.com/palmentropyc/erdos-654): one vertical and three horizontal lines with `max d <= ceil((13n-3)/18)`. So the conjecture is false. Its notes already mention 8/11, and 5/7 as a plausible lower bound, without proof.

## Result

For sets of `n` points with no four on a circle on at most `k` vertical and at most `k` horizontal lines:

* **Theorem A.** `max d >= 5n/7 - C k^6 n^{23/24}`, with an absolute constant `C`.
* **Theorem B.** For `k = 2`: `max d >= 8n/11 - C n^{47/48}`.
* **Theorem C.** For every `n >= 4` there is such a set on the three lines `x=0`, `y=0`, `y=1` with `max d <= ceil((8n-2)/11)`.

So the exact constant for two lines in each direction is `8/11`. For every fixed `k >= 3` the best constant is between `5/7 = 0.7142...` and `13/18 = 0.7222...`.

## Method

Let `x` be on a vertical line. For all types but four of pairs at equal distance from `x`, the theorem of Raz, Sharir and de Zeeuw ([arXiv:1504.05012](https://arxiv.org/abs/1504.05012)) shows that they are rare. Three of the others are: pairs on vertical lines, one above and one below `x`;
pairs on one horizontal line symmetric about the vertical line of `x`; pairs on two different horizontal lines ("Q-pairs"). The fourth type, two points at the same height on two vertical lines symmetric about the line of `x`, gives at most `k` pairs, because two such pairs at different heights lie on a circle.

* The first type is rare at the highest and the lowest points of all vertical lines together. The second type for a given vertical line lives on a single horizontal line, for the same reason as above.
* Q-pairs are not rare in general. But an incidence bound shows that, with few exceptions, a point `y` in many Q-pairs loses, as a centre, up to `o(n)` only the pairs symmetric about its own horizontal line. These are on one vertical line. So many Q-pairs force many points on vertical lines; if there are few in both directions, the bound `3n/4` follows.
* Theorem A: with `v` points on the vertical lines, the loss at `y` is at most about `v/2`, and at the top point of the vertical lines at most about `2(n-v)/3`. The worst case is `v = 4n/7`.
* Theorem B: two points on different horizontal lines are at equal distance from at most one point of a given vertical line, and the pairs used near its two ends exclude others. Counting gives `11 s <= (3+o(1))n` for the smallest loss `s`.
* Theorem C: `(0,r)` for `|r| <= p`, pairs `(±sqrt(alpha+2i),0)` for two intervals of `i`, single points `(sqrt(alpha+2j-1),1)`, and up to three further points on `y=0`, with `alpha` transcendental.

## How to check

`sh run_all.sh` (about 40 seconds, needs numpy and sympy) checks Theorem C in exact arithmetic for `n = 7..400` (distances) and `n = 7..60` (all 4-subsets); a second program checks explicit points for 11 values of `n` up to 58. A third tests single steps of the lower bounds. There are controls that must fail. Theorems A and B are proved by hand in `PROOF.md`, with two published theorems quoted without proof.

## What is not ours

The question, its answer, the two-line theorems, the use of the Raz-Sharir-de Zeeuw theorem here, the incidence bound of Solymosi and de Zeeuw, and the observation on symmetric pairs ([1337isnot1337/solved-conjectures](https://github.com/1337isnot1337/solved-conjectures), Appendix B; A. Henriksson, doi 10.5281/zenodo.25052894, section 11).

## Status

Not peer reviewed. The lower bounds hold only for lines in two perpendicular directions and say nothing for small `n`. The value in Theorem C is not optimal for every `n` (`n = 46`, found by a reviewing AI agent). The constant for `k >= 3` is open. Proofs, programs and text were written by an AI model (Claude Opus 5.6); no human mathematician has checked them.
