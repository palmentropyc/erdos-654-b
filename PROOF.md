# Problem 654 on few lines in two perpendicular directions: 5/7 is a lower bound, and 8/11 is exact for two lines in each direction

## 1. Statement and what was known

For a finite set `S` in the plane and `x` in `S`, `d(x)` is the number of distinct distances from `x` to the other
points of `S`. All sets below have no four points on a circle. Erdős's question for such sets was whether
`max d(x) >= (1-o(1))n`. It was answered in the negative by T. Feng et al.
([arXiv:2601.22401](https://arxiv.org/abs/2601.22401)) with points on two perpendicular lines, and nothing here
re-answers it. The problem also asks whether `max d(x) > (1/3+c)n` for some `c > 0`; this was answered affirmatively by others (references in the companion note cited below), and it is not the subject here. All constructions for large `n` that we know put the points on a few lines in two
perpendicular directions. This note asks how small `max d` can be for such sets.

Known for this class:

* One line in each direction: `max d >= 3n/4 - O(n^{11/12})`, and `max d <= 3n/4-2` is possible for `n = 4m >= 20`. This is
  Theorems 1 and 2 of [ai-math-notes/erdos-654](https://github.com/ai-math-notes/erdos-654). For any two lines,
  `max d >= 3n/4 - O(n^{8/9})` is Theorem A of [ukniusanqian-alt/erdos654-notes](https://github.com/ukniusanqian-alt/erdos654-notes).
  Conjecture 1 of ai-math-notes/erdos-654 says that `(3/4-o(1))n` is a lower bound for every bounded number of lines.
* Sets on `k` lines in any directions: `max d >= n/3 + 2m/3 - O(k n^{8/9})`, where `m` is the largest number of points on one line, hence `max d >= n/3 + 2n/(3k) - O(k n^{8/9})`. This is Theorem B of ukniusanqian-alt/erdos654-notes.
* Our companion note [palmentropyc/erdos-654](https://github.com/palmentropyc/erdos-654) gives sets on one vertical and three
  horizontal lines with `max d <= ceil((13n-3)/18)`. So Conjecture 1 is false. The companion note proves no lower bound. Its NOTES.md
  mentions the values 3/4, 8/11, 13/18, ... with limit 5/7, the first three as attained, and 5/7 as a plausible lower bound, without proof. Proofs for 8/11 and 5/7 are given here.

The lower bounds below are proved with the method of these notes: rare coincidences by the theorem of Raz, Sharir and de Zeeuw, and points
near the ends of a line. What had to be added is a treatment of the coincidences for which that theorem gives nothing
(distances from a point to two parallel lines perpendicular to its own line; both notes mention this case as one where the relevant polynomial can have the special form).
That the pairs of points symmetric about one line lie on a single perpendicular line, because of the condition on circles, was used before in Appendix B of ARBITRARY-COLLINEARITIES.md in
[1337isnot1337/solved-conjectures](https://github.com/1337isnot1337/solved-conjectures); section 11 of A. Henriksson, [doi 10.5281/zenodo.25052894](https://doi.org/10.5281/zenodo.25052894), counts the same trapezoids.

**Theorem A (lower bound for any bounded number of lines).** There is an absolute constant `C` such that the following holds. Let `S` be a
set of `n` points with no four on a circle, contained in the union of at most `k` vertical and at most `k` horizontal lines. Then

    max d(x) >= 5n/7 - C k^6 n^{23/24}.

**Theorem B (two lines in each direction).** If moreover `k = 2`, then `max d(x) >= 8n/11 - C n^{47/48}`.

**Theorem C (construction).** For every `n >= 4` there is a set of `n` points on the three lines `x=0`, `y=0`, `y=1`, with no four on
a circle, such that `max d(x) <= n-1-floor(3(n-3)/11) = ceil((8n-2)/11)`.

Let `c_k` be the lower limit, as `n` tends to infinity, of the least `max d(x)/n` over the sets of Theorem A with at most `k` lines in each direction.
Then

    c_1 = 3/4 (known),   c_2 = 8/11 = 0.7272... (Theorems B and C),
    5/7 = 0.7142... <= c_k <= 13/18 = 0.7222...   for every k >= 3 (Theorem A and the companion note).

So sets on boundedly many lines in two perpendicular directions cannot lower the coefficient below 5/7, and the remaining gap is 1/126 < 0.008.
We do not know `c_3`. Theorem C also shows that Conjecture 1 fails already for three lines.

**Tools used without proof.** (T1) Raz, Sharir, de Zeeuw, *Polynomials vanishing on Cartesian products: the Elekes-Szabó theorem revisited*
([arXiv:1504.05012](https://arxiv.org/abs/1504.05012)), Theorem 1.1 with its real version, Theorem 1.3. (T2) The incidence bound of Solymosi and de Zeeuw, as stated in
Theorem 4.1 of the same paper (a Szemerédi-Trotter bound for curves and points of a Cartesian product).

`C` denotes absolute constants that may change from line to line. We may assume `k^6 <= n^{1/24}`, otherwise Theorem A is trivial. In particular
`k <= n^{1/144}`.

## 2. Notation

The vertical lines are `V_j: x = c_j` and the horizontal lines are `H_i: y = h_i`, at most `k` of each. Let `V` be the set of points of `S` on a vertical line and
`H = S \ V`; so a point of `H` is on exactly one horizontal line and on no vertical line. Put `v = |V|`, `m = |H|`, `v + m = n`, and let `V_j`, `H_i` also denote
the sets of points of `V` and `H` on these lines.

For `x` in `S` let `sav(x) = n-1-d(x)`. If the circles centred at `x` that meet `S \ {x}` contain `m_1, m_2, ...` points, then `sav(x)` is the sum
of the `m_t - 1`, and every `m_t <= 3`.

A pair `{y,z}` of points of `S \ {x}` with `|xy| = |xz|` is called

* *plain* at `x` in `V` if both `y,z` are in `H`, or both are in `V` and their vertical lines are at the same distance from the vertical line of `x` (possibly the same line);
* *plain* at `x` in `H` if both are in `V`, or both are in `H` and their horizontal lines are at the same distance from the horizontal line of `x`;
* *wild* at `x` otherwise.

Let `w(x)` be the number of pairs that are wild at `x`.

## 3. Wild pairs are rare

**Lemma 1.** `sum_x w(x) <= C k^3 n^{11/6}`. Hence `w(x) >= n^{11/12}` for at most `C k^3 n^{11/12}` points `x`; we call these points *bad* and the others *good*.

*Proof.* By symmetry let `x = (c,a)` be in `V`. There are at most `8k^3` choices for the lines of `x, y, z`. In a wild pair either both points are in `V`,
`y = (c',s)`, `z = (c'',t)` with `P := (c'-c)^2 - (c''-c)^2` different from 0, or (up to order) `y = (c',s)` is in `V` and `z = (t',h)` is in `H`. In the second case write
`s = h+s_1`, `a = h+a_1`, `t' = c+t`, `q = (c'-c)^2`. The condition `|xy| = |xz|` is

    F1 = s^2 - t^2 - 2a(s-t) + P = 0,      F2 = s_1^2 - 2 a_1 s_1 + q - t^2 = 0

respectively. For fixed lines the points `x,y,z` are determined by the coordinates `(a,s,t)`, resp. `(a_1,s_1,t)`, which range over sets of at most `n` real numbers. Both
polynomials have degree 2. They are irreducible over the complex numbers: each is linear in the variable `a` with coefficient `-2(s-t)`, resp. `-2s_1`, and `s-t` does not divide `s^2-t^2+P`, `s_1` does not divide
`s_1^2+q-t^2`. No partial derivative vanishes identically, and the real zero sets have dimension 2. By (T1) either the number of zeros on a product of three sets of
size at most `n` is `O(n^{11/6})`, with an absolute constant (enlarge the sets to size `n`), or the following *special form* holds: around every point of the real zero set outside a one-dimensional subset there are real-analytic
injective functions `f_1,f_2,f_3` of one variable, with analytic inverses, such that locally the zero set is `f_1(a)+f_2(s)+f_3(t) = 0`. We exclude the special form. On an open set of
`(s,t)` the zero set is a graph `a = f(s,t)`. Differentiating `f_1(f(s,t))+f_2(s)+f_3(t) = 0` gives `f_s/f_t = f_2'(s)/f_3'(t)`, with nonzero numerator and denominator. So

    (1)   (d/ds)(d/dt) log|f_s/f_t| = 0   on an open set.

For `F1`, `f = (s+t)/2 + P/(2u)` with `u = s-t`, so `f_s/f_t = (u^2-P)/(u^2+P)`. With `g(u) = log|(u^2-P)/(u^2+P)|` the left side of (1) is `-g''(u)`, and
`g'(u) = 4Pu/(u^4-P^2)` is not constant on any interval because `P` is not 0. For `F2`, `f = (s^2+q-t^2)/(2s)`, `f_s/f_t = -(s^2+t^2-q)/(2st)`, and the left side of (1) is `-4st/(s^2+t^2-q)^2`,
which is not 0 when `st` is not 0. So (1) fails in both cases, and each of the at most `8k^3` choices of lines gives `O(n^{11/6})` wild triples. QED

## 4. Plain pairs

Fix `x` in `V`, `x = (c,a)`. Join two points of `S \ {x}` if they form a plain pair at `x`. The connected components lie inside `V` or inside `H`, and each lies on one circle around `x`. If a circle
splits into `r` components, then at least `r-1` pairs on it are wild. So

    (2)   sav(x) <= w(x) + sav_V(x) + sav_H(x),

where `sav_V(x)` and `sav_H(x)` are the sums of (size - 1) over the components in `V` and in `H`.

**Lemma 2.** For `x = (c,a)` in `V`, `sav_V(x) <= 2k + min(up(x), down(x))`, where `up(x)` and `down(x)` are the numbers of points of `V` with second coordinate `> a` and `< a`.

*Proof.* The points of one component in `V` have the same `|c'-c|` and the same distance to `x`, hence the same `|y-a|`. So a component is contained in a set `{(c±p, a±t)}`; it has at most 3 points. Call a pair of points of `V` at the same height and symmetric about the line `x = c` *level*. Two level pairs
at different heights would be four points on a circle. So all level pairs are at one height and there are at most `k` of them. A component without a level pair and with more than one point has exactly two points, one above and one below the height `a`.
There are at most `min(up(x),down(x))` of these. The at most `k` other components contribute at most 2 each. QED

**The part in H.** Two points of the same `H_i` at equal distance from `x = (c,a)` are symmetric about the line `x = c`. Two such symmetric pairs on different horizontal lines would be on one circle. So for each vertical line `V_j` all pairs of points of `H` symmetric about it are
on one horizontal line; let `N_j <= m/2` be their number. Pairs of points of `H` on different horizontal lines and at equal distance from `x` are called *Q-pairs* at `x`; let `r(x)` be their number. A component is
connected by its symmetric pairs and Q-pairs, so

    (3)   sav_H(x) <= N_j + r(x)   for x in V_j,       and always   sav_H(x) <= 2m/3,

the second because components have at most 3 points.

Everything holds with the two directions exchanged: for `y` in `H` on `H_i`, `sav(y) <= w(y) + sav_H(y) + sav_V(y)`, `sav_H(y) <= 2k + min(right(y),left(y))` and `sav_V(y) <= N'_i + r'(y)`, where `N'_i` is the number of pairs of points of `V` symmetric about `H_i`. These pairs
are all on one vertical line, so `N'_i <= max_j |V_j|/2`.

The points on a vertical and a horizontal line were put into `V`. The proofs use only that `V` and `H` partition `S`, with `V` on vertical and `H` on horizontal lines, so they also hold when these points are put into `H`; this is what the exchange of the two directions means.

## 5. A point that takes part in many Q-pairs saves little as a centre

**Lemma 3.** Let `A_1,...,A_4` be sets of at most `n` real numbers, `c` real and `T > 0`. The number of real `s` that have at least `T` representations `s = b+g`, `b` in `A_1`, `g` in `A_2`, and at the same time at least `T` representations
`(s-c)^2 = p+q`, `p` in `A_3`, `q` in `A_4`, is at most `C n^{8/3}/T^2`.

*Proof.* Consider the points `(g,p)` of `A_2 x A_3` and the at most `n^2` parabolas `Y = (X+b-c)^2 - q`, `b` in `A_1`, `q` in `A_4`. The map `(X,Y) -> (X,Y-X^2)` sends them to the lines of slope `2(b-c)` and intercept `(b-c)^2-q`. So different `(b,q)` give different curves, and two points lie on at most one of them. The parabolas are irreducible and pairwise different, so they have no common component. By (T2) there are at most `C n^{8/3}` incidences. If `s = b+g` and
`(s-c)^2 = p+q`, then `(g,p)` is on the parabola of `(b,q)`. So each `s` in question gives at least `T^2` incidences, and `s = b+g` is determined by the incidence. QED

Put `T = n^{11/12}`. For `y` in `H` let `q(y)` be the number of pairs `(x,z)`, `x` in `V`, `z` in `H`, such that `{y,z}` is a Q-pair at `x`. Let `Y` be the set of the `y` in `H` with `q(y) >= 2k^2 T`.

**Lemma 4.** All but `C k^5 n^{11/12}` points `y` of `Y` satisfy `sav(y) <= max_j|V_j|/2 + 8k^2 n^{11/12}`.

*Proof.* Let `y = (s,h_i)` be a good point of `Y`. For some `j` and `i'` there are at least `2T` pairs `(x,z)` as in the definition with `x = (c_j,a)` in `V_j`, `z = (t,h_i')` in `H_i'`, `i'` different from `i`. The equality of distances is

    (s-c_j)^2 = (t-c_j)^2 + [(h_i'-a)^2 - (h_i-a)^2].

The bracket is `h_i'^2-h_i^2-2a(h_i'-h_i)`, an injective function of `a`, and `t -> (t-c_j)^2` is at most two-to-one. So `(s-c_j)^2` has at least `T` representations as a sum of elements of two sets of size at most `n` that depend only on `(i,i',j)`.

Suppose that `sav(y)` exceeds the bound. As `w(y) < n^{11/12}` and `N'_i <= max_j|V_j|/2`, either `sav_H(y) > 2k + k^2 T` or `r'(y) > 4k^2 T` (note `n^{11/12} + 2k + 5k^2 n^{11/12} <= 8k^2 n^{11/12}`).

*First case.* By the proof of Lemma 2 there are more than `k^2 T` components consisting of one point `(s+t,h)` and one point `(s-t,h')` with `t > 0`. For some pair of horizontal lines there are at least `T` of them, and they have different `t`. So `s` has at least `T`
representations as a sum `b+g` with `b`, `g` in the halved coordinate sets of two horizontal lines.

*Second case.* For some pair of different vertical lines `x = c'`, `x = c''` there are at least `4T` pairs `(c',p)`, `(c'',p')` at equal distance from `y`, that is,

    2s(c''-c') = [c''^2 + (p'-h_i)^2] - [c'^2 + (p-h_i)^2].

At most four pairs `(p,p')` give the same two brackets. So again `s` has at least `T` representations as a sum of elements of two sets of size at most `n`, which depend only on `i` and the two lines.

In both cases Lemma 3 applies. There are at most `k^3` choices of `(i,i',j)` and at most `2k^2` choices of the pair of lines, so at most `C k^5 n^{8/3}/T^2 = C k^5 n^{5/6}` points `y` are exceptional. The bad points of Lemma 1 are at most `C k^3 n^{11/12}`. QED

**Lemma 5.** At least one of the following holds.

* (Q) Some `y` in `H` has `sav(y) <= max_j|V_j|/2 + 8k^2 n^{11/12}`.
* (P) `r(x) <= k^3 n^{23/24}` for all but `C k^3 n^{23/24}` points `x` of `V`.

*Proof.* If (Q) fails then `|Y| <= C k^5 n^{11/12}` by Lemma 4. For every `x` in `V` and `y` in `H` there are at most `2k` points `z` such that `{y,z}` is a Q-pair at `x`, so `q(y) <= 2kn`. Hence `2 sum_x r(x) = sum_y q(y) <= n * 2k^2 T + |Y| * 2kn <= C k^6 n^{23/12}`, and (P) follows. QED

Let (Q') and (P') be the same statements with the two directions exchanged.

## 6. Proof of Theorem A

Let `s0 = min_x sav(x)`. We show `s0 <= 2n/7 + E` with an error `E <= C k^6 n^{23/24}`. In this section `E` stands for any quantity of this size. All exceptional sets above have at most `E` points.

**Case 1: (Q) or (Q') holds.** By symmetry let (Q) hold. Then `s0 <= v/2 + E`. If `v <= E` we are done. Otherwise the highest good point `x` of `V` has at most `E` points of `V` above it. By (2), Lemma 2 and (3), `s0 <= sav(x) <= E + 2m/3 = E + 2(n-v)/3`. So

    s0 <= min( v/2, 2(n-v)/3 ) + E <= 2n/7 + E,

because the first term increases in `v`, the second decreases, and they are equal at `v = 4n/7`.

**Case 2: (P) and (P') hold.** If `v > E`, the highest good point `x` of `V` that is not exceptional in (P) has at most `E` points of `V` above it, and `s0 <= sav(x) <= E + N_j + r(x) <= m/2 + E`. In the same way, if `m > E`, then `s0 <= v/2 + E`.
If `v,m > E`, then `s0 <= min(v,m)/2 + E <= n/4 + E`. If one of them, say `v`, is at most `E`, then `m > E` (or Theorem A is trivial) and `s0 <= v/2 + E <= E`.

As `max d(x) = n-1-s0`, Theorem A follows.

## 7. Proof of Theorem B

Now there are at most two lines in each direction, and `E` stands for any quantity `<= C n^{23/24}`. We show `11 s0 <= 3n + C n^{47/48}`. In Case 2 above `s0 <= n/4 + E` and `1/4 < 3/11`. So by symmetry we may assume (Q). Let `V_1` be the vertical line with the most points, on
`x = c`. Then `|V_1| >= 2 s0 - E`. We may assume `s0 > E`.

*Notation.* All pairs of points of `H` symmetric about `x = c` are on one horizontal line. Call it `H_1` (if there are no such pairs, choose any), and call the other one `H_2`. Let `N` be the number of these pairs, `e` the number of the other points of `H_1`, and `q = |H_2|`. So `m = 2N+e+q`. (If there is only one horizontal line, `q = 0`.)
Let `O` be the set of the `N` pairs and the `e` single points of `H_1`; `|O| = N+e`. For `o` in `O` let `rho(o)` be the squared distance of its points to the line `x = c`, and for `z` in `H_2` let `rho'(z)` be its squared distance to this line.
The numbers `rho(o)` are pairwise different, and so are the numbers `rho'(z)`.

For `x = (c,a)` in `V_1`, `o` and `z` are at the same distance from `x` if and only if

    (4)   rho'(z) - rho(o) = lambda(a) := (h_1-a)^2 - (h_2-a)^2 = h_1^2 - h_2^2 + 2a(h_2-h_1).

Let `f(x)` be the number of such pairs `(o,z)`. At a given `x` each `o` is in at most one such pair, and so is each `z`. So `sav_H(x) = N + f(x)` and `f(x) <= q`. The function `lambda` is strictly monotone; reflecting in a horizontal line if necessary, let it be increasing.

*Lower bounds for f.* Let `x_0, x_1, ...` be the good points of `V_1` from the highest to the lowest, `g` their number, `g >= |V_1| - E`, and let `x'_0, x'_1, ...` be the same points from the lowest to the highest. Let `u_+` and `u_-` be the numbers of points of `V \ V_1` strictly above and strictly below the middle point `x_i`, `i = floor(g/2)`. Then `u_+ + u_- <= u := v - |V_1|`. For `i < g/2`,
`up(x_i) <= i + u_+ + E` and `down(x'_i) <= i + u_- + E`. By (2), Lemma 2 and `sav_H = N+f`,

    f(x_i) >= Q_+ - i,   f(x'_i) >= Q_- - i   for 0 <= i < g/2 - 1,    where  Q_± = s0 - N - u_± - E.

Let `P_± = max(Q_±, 0)`. As `Q_± <= s0 <= g/2 + E`, summing over all good `x` in `V_1` gives

    (5)   sum_x f(x) >= (P_+^2 + P_-^2)/2 - E n.

*Upper bound.* Let `Z_+` be the set of the `z` in `H_2` that are in a pair `(o,z)` at `x_0`, and `Z_-` the same at `x'_0`. So `|Z_±| >= P_±`; in particular `q >= max(P_+,P_-)`. By (4) a pair `(o,z)` is at equal distance from at most one `x` in `V_1`. Fix `z`. If `(o,z)` is at equal distance from some good `x = (c,a)` in `V_1`, then

    rho'(z) - lambda(a_0) <= rho(o) <= rho'(z) - lambda(a'_0),

where `a_0`, `a'_0` are the second coordinates of `x_0`, `x'_0`. If `z*` in `Z_+` has `rho'(z*) < rho'(z)`, its partner `o*` at `x_0` has `rho(o*) = rho'(z*) - lambda(a_0) < rho'(z) - lambda(a_0)`, so it is not a partner of `z` at any good point of `V_1`. In the same way the partner at `x'_0` of every `z*` in `Z_-` with
`rho'(z*) > rho'(z)` has `rho` larger than the upper limit. These excluded elements of `O` are different from each other. Summing over `z`,

    (6)   sum_x f(x) <= q(N+e) - C(|Z_+|,2) - C(|Z_-|,2) <= q(N+e) - (P_+^2+P_-^2)/2 + n,

where `C(.,2)` is the binomial coefficient. (The number of pairs `z*,z` in `Z_+` with `rho'(z*) < rho'(z)` is `C(|Z_+|,2)`, and `C(z,2) >= (P^2-P)/2` for `z >= P >= 0`, as is clear for `P >= 1` and trivial for `P < 1`.)

Let `P = (P_+ + P_-)/2`. Then `P_+^2+P_-^2 >= 2P^2`, `q >= P`, and (5), (6) give

    (7)   q(N+e) >= 2P^2 - E n.

*Conclusion.* We have `s0 = N + (Q_+ + Q_- + u_+ + u_-)/2 + E <= N + P + u/2 + E` and

    n = |V_1| + u + 2N + e + q >= 2 s0 + u + 2N + e + q - E.

Hence

    3n - 11 s0 >= 3u + 6N + 3e + 3q - 5 s0 - E >= N + 3e + 3q - 5P + u/2 - E >= (N+e) + 3q - 5P - E.

If `P <= n^{47/48}`, the right side is at least `-C n^{47/48}`. If `P > n^{47/48}`, then by (7) and `q >= P`, `N+e >= 2P^2/q - E n/P`, where `E n/P <= C n^{47/48}`. The function `2P^2/q + 3q` is increasing for `q >= P` (its derivative `3 - 2P^2/q^2` is at least 1) and equals `5P` at `q = P`. So the right side is again at least `-C n^{47/48}`.
In both cases `s0 <= 3n/11 + C n^{47/48}`, and Theorem B follows.

## 8. Proof of Theorem C

If `n <= 6` the bound is `n-1`. Let `n >= 7`, `K = floor(3(n-3)/11) >= 1`, `K = 3t+j`, `0 <= j <= 2`, and

    (a,b,c) = (t,t,t), (t+1,t,t), (t+1,t+1,t)   for j = 0, 1, 2.

Then `c <= min(a,b)`, `a <= K`, `a+b+c >= K`, `2a+b >= K`, `2(a+b)+c = ceil(5K/3)`. Put `p = K+1` and `e = n - (2p+1) - 2(a+b) - c = n - 3 - ceil(11K/3) >= 0`. Let `alpha > 2p` be transcendental and `D = [1-p, a-p] ∪ [p+1, p+b]` (integers). The set `S` consists of

* `(0,r)` for integers `|r| <= p`;
* `(±sqrt(alpha+2i), 0)` for `i` in `D`;
* `(sqrt(alpha+2j-1), 1)` for `1 <= j <= c`;
* `(sqrt(alpha+2i), 0)` for `p+b < i <= p+b+e`.

These are `n` points. We show `sav(x) >= K` for each of them.

A point on `y=0` has equal distances to `(0,r)` and `(0,-r)`, so it saves at least `p > K`. A point on `y=1` sees the `2p+1` points `(0,r)` at at most `p+2` distances, so it saves at least `p-1 = K`. Let `x = (0,r)`, `|r| = p-w`, `0 <= w <= p`. The points of `x=0` give `2p-w` distances, a saving of `w`.
The squared distances to the points of `y=0` are `alpha+r^2+2i`, those to the points of `y=1` are `alpha+r^2+2(j-r)`. The pairs save `a+b`. If `r = p-w`, the numbers `j-r` fill `[1-p+w, c-p+w]`, which has at least `min(c,(a-w)^+)` elements in `D`. So the total saving is at least `w+a+b+min(c,(a-w)^+)`. This is at least `a+b+c >= K` if `a-w >= c`, equal to `2a+b >= K` if
`0 <= a-w < c`, and more than `2a+b >= K` if `w > a`. If `r = -(p-w)`, the numbers `j-r` fill `[p+1-w, p+c-w]`, which has at least `(c-w)^+` elements in `D`, and the total saving is at least `w+a+b+(c-w)^+ >= a+b+c >= K`.

*No four points on a circle.* Suppose four points of `S` are on a circle. No three of them are collinear, so at most two are on `x=0`. The numbers `sqrt(alpha+v)`, for the different integers `v` that occur, have independent signs over `Q(alpha)`: the `alpha+v` are pairwise non-associate primes of `Q[alpha]`, so for each `v` there is an automorphism of the field generated by these roots over `Q(alpha)` that changes the sign of `sqrt(alpha+v)` only. Take one of the four points with first coordinate `±sqrt(alpha+v)`, not 0.
If no other of the four has first coordinate `±sqrt(alpha+v)`, apply this automorphism to the vanishing determinant `det(|P|^2, x, y, 1)`. It shows that the mirror image of the point in `x=0` is also on the circle. If another one has first coordinate `±sqrt(alpha+v)`, the two are `(±sqrt(alpha+v),0)`, because odd `v` occur only once in `S`. In both cases the centre of the circle is on `x=0`, say `(0,h)`. Let `R` be the squared radius.

* If two of the points are `(0,r)`, `(0,r')`, then `h` and `R` are rational, and `alpha = R - (y-h)^2 - v` for a third point is rational, a contradiction.
* If exactly one is `(0,r)`, two of the other three have different heights `y`, `y'` and `2h(y-r) = alpha+v+y^2-r^2`, `2h(y'-r) = alpha+v'+y'^2-r^2`. The right sides are irrational, so `(y'-r)(alpha+v+y^2-r^2) = (y-r)(alpha+v'+y'^2-r^2)`, and comparing the coefficients of `alpha` gives `y = y'`, a contradiction.
* If none is on `x=0`, at most two are on `y=0` and at most one is on `y=1`, because points of the circle at the same height are mirror images in `x=0` and the points on `y=1` have positive first coordinates. That is at most three points, a contradiction.

So Theorem C holds: `max d(x) <= n-1-K`, and `n-1-floor((3n-9)/11) = ceil((8n-2)/11)`.

## 9. What is proved by hand and what by program

* Theorems A, B, C are proved by hand above, A and B with the two published theorems (T1), (T2) as black boxes. The constants `C` are not computed. For small `n` Theorems A and B say nothing.
* `check_construction.py` confirms, in exact arithmetic, the distance bound of Theorem C for `n = 7..400` and the absence of concyclic 4-subsets for `n = 7..60`, and the example with `n = 46` in section 10. `check_modp.py` checks explicit points for 11 values of `n` up to 58 with separate code.
* `check_lemmas.py` checks the two derivative identities of Lemma 1 symbolically, tests inequality (6) and Lemma 2 on finite sets, and tests the last optimisation on a grid. These are checks against slips. They are not part of the proof.

## 10. Limits

* The value `ceil((8n-2)/11)` in Theorem C is not optimal for every `n`. For `n = 46` it is 34, but the following set has `max d = 33` and no four points on a circle: the points `(0,r)` for `-13 <= r <= 14`, `r` different from 1 and -1; `(±sqrt(alpha+2i),0)` for `i` in `[-17,-14]` and `[10,13]`;
  `(sqrt(alpha+2i-1),1)` for `-3 <= i <= 0`; with `alpha > 34` transcendental. This example was found by a second AI agent (Claude) in a review of this note. It does not contradict Theorem B, which has an error term.
* The lines must be in two perpendicular directions. For other directions nothing is claimed.
* For `k >= 3` there is a gap between 5/7 and 13/18. We expect 13/18 to be the truth, on numerical evidence only.
* The lower bounds hold for sets on few lines. They are not lower bounds for the function `f(n)` of Problem 654.
