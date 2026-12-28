#!/usr/bin/env python3
"""Tests of single steps of PROOF.md (a guard against slips, not a part of the proof).

1. Symbolic: the derivative identities of Lemma 1, and that both polynomials are irreducible.
2. Finite tests of inequality (6) of section 7: random strictly increasing sequences lambda and random sets of
   values rho, rho' chosen with many coincidences.
3. Finite tests of Lemma 2 and of inequalities (2), (3) on random sets with no four points on a circle
   that lie on few lines (exact integer arithmetic).
4. The last optimisation of section 7 on a grid (exact rational arithmetic).
No use of `assert`; exit status 0 only if every line says OK.
"""
import random
import signal
import sys
import time
from fractions import Fraction
from itertools import combinations

import sympy as sp

bad = 0


def report(name, ok):
    global bad
    print(("OK    " if ok else "FAIL  ") + name, flush=True)
    bad += 0 if ok else 1


def symbolic():
    a, s, t, P, q = sp.symbols("a s t P q", real=True)
    F1 = s**2 - t**2 - 2*a*(s - t) + P
    F2 = s**2 - 2*a*s + q - t**2
    res = []
    for F in (F1, F2):
        f = sp.solve(F, a)[0]
        ratio = sp.together(sp.diff(f, s) / sp.diff(f, t))
        # d/ds d/dt log|ratio| = d/ds (ratio_t / ratio)
        res.append(sp.simplify(sp.diff(sp.diff(ratio, t) / ratio, s)))
    u = sp.symbols("u")
    g1 = 4*P*u / (u**4 - P**2)
    report("Lemma 1, F1: mixed derivative equals -g''(s-t) with g' = 4Pu/(u^4-P^2)",
           sp.simplify(res[0] + sp.diff(g1, u).subs(u, s - t)) == 0)
    report("Lemma 1, F2: mixed derivative equals -4st/(s^2+t^2-q)^2",
           sp.simplify(res[1] + 4*s*t / (s**2 + t**2 - q)**2) == 0)
    ok = all(len(sp.factor_list(F)[1]) == 1 and sp.factor_list(F)[1][0][1] == 1 for F in (F1, F2))
    report("Lemma 1: F1 and F2 (P, q as variables) do not factor over the rationals", ok)
    ok = all(len(sp.factor_list(F2.subs(q, v))[1]) == 1 for v in (0, 1, 4, 5))
    report("Lemma 1: F2 does not factor for q = 0, 1, 4, 5", ok)
    report("control reject: F1 with P = 0 factors and its mixed derivative vanishes",
           len(sp.factor_list(F1.subs(P, 0))[1]) == 2 and sp.simplify(res[0].subs(P, 0)) == 0)


def inequality6(rng, trials):
    worst = None
    for _ in range(trials):
        g = rng.randrange(2, 30)
        lam = sorted(rng.sample(range(-40, 41), g))           # increasing in the centre
        O = set(rng.sample(range(-60, 61), rng.randrange(1, 40)))
        Z = set(rng.sample(range(-60, 61), rng.randrange(1, 40)))
        total = sum(1 for l in lam for z in Z if z - l in O)
        zp = sum(1 for z in Z if z - lam[-1] in O)
        zm = sum(1 for z in Z if z - lam[0] in O)
        slack = len(Z)*len(O) - zp*(zp - 1)//2 - zm*(zm - 1)//2 - total
        worst = slack if worst is None else min(worst, slack)
    # intervals, where the bound is close to an equality
    for m in range(1, 25):
        for w in range(1, 25):
            O, Z = set(range(m)), set(range(w))
            lam = range(-m, w + 1)
            for lo in range(-m, w + 1):
                for hi in range(lo + 1, w + 1):
                    if (lo + hi) % 3:
                        continue
                    total = sum(max(0, min(w, m + l) - max(0, l)) for l in range(lo, hi + 1))
                    zp = max(0, min(w, m + hi) - max(0, hi))
                    zm = max(0, min(w, m + lo) - max(0, lo))
                    slack = w*m - zp*(zp - 1)//2 - zm*(zm - 1)//2 - total
                    worst = min(worst, slack)
    report(f"inequality (6): smallest slack {worst} >= 0", worst >= 0)


def det4(q):
    (a, b, c, d) = q
    r = []
    for p in (b, c, d):
        x, y = p[0] - a[0], p[1] - a[1]
        r.append((x*x + y*y, x, y))
    (p1, p2, p3), (q1, q2, q3), (r1, r2, r3) = r
    return p1*(q2*r3 - q3*r2) - p2*(q1*r3 - q3*r1) + p3*(q1*r2 - q2*r1)


def random_set(rng, size):
    """Greedy random set on up to 3 vertical and 3 horizontal lines, no four on a circle, many coincidences."""
    vs = rng.sample(range(-3, 4), rng.randrange(1, 4))
    hs = rng.sample(range(-3, 4), rng.randrange(1, 4))
    pool = [(c, y) for c in vs for y in range(-9, 10)] + [(x, h) for h in hs for x in range(-9, 10)]
    pool = list(set(pool))
    rng.shuffle(pool)
    S = []
    for p in pool:
        ok = True
        for tr in combinations(S, 3):
            q = tr + (p,)
            if det4(q) == 0:
                # collinear 4-subsets are allowed
                (x1, y1), (x2, y2), (x3, y3) = tr
                if (x2-x1)*(y3-y1) != (x3-x1)*(y2-y1) or (x2-x1)*(p[1]-y1) != (p[0]-x1)*(y2-y1):
                    ok = False
                    break
        if ok:
            S.append(p)
        if len(S) == size:
            break
    return S, vs, hs


def lemma2(rng, trials):
    fails, tested, level = 0, 0, 0
    for _ in range(trials):
        S, vs, hs = random_set(rng, 26)
        k = max(len(vs), len(hs))
        V = [p for p in S if p[0] in vs]
        H = [p for p in S if p[0] not in vs]
        for x in V:
            c, a = x
            tested += 1
            d = {}
            for p in S:
                if p != x:
                    d.setdefault((p[0]-c)**2 + (p[1]-a)**2, []).append(p)
            sav = sum(len(t) - 1 for t in d.values())
            if max(len(t) for t in d.values()) > 3:
                fails += 1
            wild = 0
            for t in d.values():
                for y, z in combinations(t, 2):
                    yv, zv = y[0] in vs, z[0] in vs
                    plain = (not yv and not zv) or (yv and zv and abs(y[0]-c) == abs(z[0]-c))
                    wild += not plain
            comp = {}
            for p in V:
                if p != x:
                    comp.setdefault((abs(p[0]-c), abs(p[1]-a)), []).append(p)
            savV = sum(len(t) - 1 for t in comp.values())
            compH = {}
            for p in H:
                compH.setdefault((p[0]-c)**2 + (p[1]-a)**2, []).append(p)
            savH = sum(len(t) - 1 for t in compH.values())
            up = sum(1 for p in V if p[1] > a)
            down = sum(1 for p in V if p[1] < a)
            pairs = [(y, z) for y, z in combinations(H, 2) if y[1] == z[1] and y[0] + z[0] == 2*c]
            if len({y[1] for y, _ in pairs}) > 1:
                fails += 1
            r = sum(1 for y, z in combinations(H, 2) if y[1] != z[1]
                    and (y[0]-c)**2 + (y[1]-a)**2 == (z[0]-c)**2 + (z[1]-a)**2)
            level += savV > min(up, down)
            if savV > 2*k + min(up, down) or sav > wild + savV + savH or savH > len(pairs) + r or 3*savH > 2*len(H):
                fails += 1
    report(f"Lemma 2 and (2), (3): {tested} centres in {trials} random sets, {fails} failures "
           f"(term 2k needed {level} times)", fails == 0 and tested > 500)


def optimisation(factor, target):
    """min of (3n - target*s0)/P over a grid with q >= P, q*o >= factor*P^2, n = 2s0+2o+q+u, s0 = o+P+u/2 (e = 0)."""
    best = None
    P = Fraction(1)
    for i in range(0, 201):
        q = P + Fraction(i, 50)
        o = factor * P * P / q
        for u in (Fraction(0), Fraction(1, 2), Fraction(3)):
            s0 = o + P + u / 2
            n = 2*s0 + u + 2*o + q
            v = 3*n - target*s0
            best = v if best is None else min(best, v)
    return best


def main():
    signal.alarm(600)
    t0 = time.time()
    rng = random.Random(6542)
    symbolic()
    inequality6(rng, 4000)
    lemma2(rng, 60)
    report("section 7: 3n - 11 s0 >= 0 on the grid, with equality at q = P, u = 0", optimisation(2, 11) == 0)
    report("control reject: with q(N+e) >= 1.9 P^2 only, 3n - 11 s0 becomes negative", optimisation(Fraction(19, 10), 11) < 0)
    print(f"time {time.time()-t0:.1f}s, failures {bad}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
