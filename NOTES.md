# Notes for the note on few lines in two directions (Problem 654)

## Search for prior work (28 December 2026)

No work of others that we found states 5/7 or 8/11. Our companion note (palmentropyc/erdos-654, public since 27 December 2026) mentions both in its NOTES.md, 8/11 as attained and 5/7 as a plausible lower bound, without proof. For sets on more than two lines the best lower bound found is `n/3+2m/3-O(k n^{8/9})`, where `m` is the largest number of points on a line (Theorem B of ukniusanqian-alt/erdos654-notes; `n/3+2n/(3k)-O(k n^{8/9})` is its corollary). (An earlier version of these notes said that nothing found states the two constants. That was wrong because of the companion note.)

| Where | Query or file | Result |
|---|---|---|
| ai-math-notes/erdos-654, note, section 8 | read | Conjecture 1; partial results for three lines only for the sum over the lines of the numbers of distances to each line, "which ignores coincidences between distances to different lines"; the case of two parallel lines perpendicular to the third is named as a case that needs an extra argument |
| ukniusanqian-alt/erdos654-notes, TeX source, section "Sets on k lines" | read | Theorem A (two lines, 3/4), Theorem B (`n/3+2n/(3k)`), and the same obstacle |
| palmentropyc/erdos-654 | our companion note | upper bound 13/18, four lines; no lower bound; its NOTES.md mentions 8/11 and, as a sketch, 5/7 |
| GitHub repositories and code | `erdos 654`, `Erdos654`, `13/18`, `8/11`, `5/7`, `perpendicular lines`, `Conjecture 1`, `boundedly many lines` with 654 | the repositories listed in the companion note; veljjanoski/erdos654-palomar, AItoBit/erdos-654-lean and ukniusanqian-alt/erdos654-lean, which are not listed there; and unrelated files |
| DataCite | "distinct distances from a point bounded number of lines no four concyclic", "pinned distances points on parallel and perpendicular lines lower bound", "Erdos problem 654 lines" | only Zenodo 25177757 (lower bound in general position), and unrelated records |
| Zenodo by title | 654 | the records of the companion note |
| OpenAlex | all | **not searched**: HTTP 429, daily budget used up |

The site of the problem list was not read, because its robots file asks AI agents not to.

## What we tried for the exact constant with three or more lines

Notation: one vertical line with centres at heights up to `K` in absolute value, `N` symmetric pairs, `J` single points on the other horizontal lines, `Q = K-N`.
The question becomes whether `2N+J >= 8K/5`.

* If no two of the single points are ever at equal distance from a centre near the ends, then `2N+J >= 8K/5` follows by counting as in section 7 of PROOF.md, for any
  number of horizontal lines. This is only a sketch and is not claimed.
* The difficulty is coincidences between two single points on different horizontal lines. Counting alone does not exclude that they help: a configuration in three
  clusters passes all the total counts we know, and fails only when the counts are done height by height. We have no general argument.
* Numerical evidence for 8/5, that is 13/18 (not a proof): a search over the single points with an exact linear programme for the pairs, from random starting positions, reached
  `8K/5` for `K = 20` several times with relative heights up to 1 and up to 3 and nothing smaller; it always returned the configuration of the companion note. An integer
  programme gave the optimum `ceil(8K/5)` for `K = 2,...,5` inside a bounded box. Local search over blocks for `K = 51, 52, 60, 61` found nothing smaller.

## Doubts

* Lemma 1 uses the theorem of Raz, Sharir and de Zeeuw as a black box, with its bound `O(n^{11/6})` for sets of size `n` and a fixed degree. We read the statements of Theorems 1.1 and 1.3 in the arXiv version.
* The exponents 23/24 and 47/48 and the power of `k` were not optimised.
* In section 7 the letter `E` hides several different errors of the same order. A reader should check (5) and the last display with care.

## Mistakes found on the way

* A first version of the control in `check_construction.py` moved a pair to another place and expected four concyclic points. There are none: with a single row of unpaired points
  the set stays free of concyclic 4-subsets for every choice of `D`. The control was replaced.

## Submissions of others on erdosproblemaday.com (checked 28 December 2026)

* `fawvfm` (24 December, VERIFIED), jartox11: nine explicit points that show f(9) <= 5. It is one finite case in general position.
* `abv4xw` (27 December, VERIFIED), Javi Lopez: replay of the Lean proof of X. An for both Formal Conjectures statements, with collinear points allowed: a point with (1 - ε)n distinct distances need not exist (construction of Aletheia), and some point sees more than (1/3 + c)n distances; and a corollary on deleted points. Its lower bound is for all sets without four concyclic points and has the form (1/3+c)n with an unspecified c > 0.
* The working report of the site proves only cases n <= 8 and reformulates the (1/3+c)n question.

None of them treats sets on a bounded number of vertical and horizontal lines, and none has the constants 5/7 and 8/11 or the construction with max d <= ceil((8n-2)/11). So Theorems A, B and C are not contained in them. Conversely, our lower bounds do not improve the general bound of `abv4xw`, because they hold only for the restricted sets.

## Review before publication (28 December 2026)

A second AI reviewer (another Claude agent of the same campaign, not a human) rederived every step and found Theorems A, B and C correct, A and B on condition of the theorem of Raz, Sharir and de Zeeuw, which is quoted without proof. Own programs of the reviewer (integer programmes, annealing, 80-digit checks of the construction, 25,242 centres in random sets for the lemmas) found no contradiction. Changes made after the review:

* The companion note is named as the first place where 8/11 and 5/7 are mentioned, without proof (body.md, PROOF.md, these notes).
* body.md spoke of three types of pairs that the published theorem does not cover. There are four: two points at the same height on two vertical lines that are symmetric about the line of the centre were missing. PROOF.md (Lemma 2) had them.
* PROOF.md, section 5, explains what the exchange of the two directions means for the points that lie on a vertical and on a horizontal line.
* Credit for the observation on symmetric pairs: Appendix B of ARBITRARY-COLLINEARITIES.md in 1337isnot1337/solved-conjectures (opened) and section 11 of A. Henriksson, Zenodo, doi 10.5281/zenodo.25052894 (opened).
* Remark on n = 46, found by the reviewer: the value of Theorem C is not optimal for every n. The example is now checked in exact arithmetic by check_construction.py.
* Other wording: status of the (1/3+c)n question, the form of Theorem B of ukniusanqian-alt, the ranges covered by the programs.

Opened by the reviewer and not overlapping: Zenodo 25490913 (gaps over 1/3); the abstracts of 25177758 and 25699009; dawncx0825/JSP000530-pinned-distances (README). Not searched by the reviewer: Semantic Scholar and OpenAlex (HTTP 429).
