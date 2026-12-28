#!/usr/bin/env python3
"""Program B (independent of program A; shares no code with it).

Uses explicit real points: alpha is replaced by an integer N, so the points are
(0,r), (+-sqrt(N+v),0), (sqrt(N+v),1).  The block sizes are found by search.

1. It checks by factorisation that for every used v some prime divides N+v to an odd power and
   divides no other used N+w.  Hence the N+v are independent modulo squares, the field
   Q(sqrt(N+v): v) has degree 2^m, and X_v -> (any root of N+v mod P) defines a ring
   homomorphism Z[sqrt(N+v): v] -> F_P.
2. It picks a prime P for which all N+v are nonzero squares and evaluates the determinant of every
   4-subset mod P.  Nonzero mod P implies nonzero over the reals.  So "no zero except 4-subsets of x=0
   or of one horizontal line" is a proof that these explicit points have no four on a circle.
3. It computes all distances with 60 significant digits, checks that the gaps between consecutive
   values are either < 1e-45 or > 1e-20, and counts the clusters.  (Numerical count.)

No use of `assert`; exit status 0 only if every line says OK.
"""
import random
import signal
import sys
import time
from decimal import Decimal, getcontext

import numpy as np
from sympy import factorint, nextprime
from sympy.ntheory.residue_ntheory import sqrt_mod

getcontext().prec = 60


def sizes(n):
    """Block sizes found by search from the inequalities of PROOF.md (not from its table)."""
    K = max(k for k in range(n) if 11 * k <= 3 * (n - 3))
    budget = n - 2 * K - 3                      # number of points off the line x = 0
    for total in range(budget + 1):
        for a in range(total // 2 + 1):
            for b in range(total // 2 - a + 1):
                c = total - 2 * (a + b)
                if c <= min(a, b) and a <= K and a + b + c >= K and 2 * a + b >= K:
                    return K, a, b, c, budget - total
    raise SystemExit(f"no admissible sizes for n={n}")


def rows(n, block=None, twin=False):
    """Return (heights on x=0, list of (sign, v, height)) with x = sign*sqrt(N+v)."""
    K, a, b, c, spare = sizes(n)
    top = K + 1
    first = block if block is not None else [2 * (t - top) for t in range(1, a + 1)]
    second = [2 * (t + top) for t in range(1, b + 1)]
    side = []
    for v in first + second:
        side.append((+1, v, 0))
        side.append((-1, v, 0))
    side += [(+1, 2 * t - 1, +1) for t in range(1, c + 1)]
    if twin:
        side.append((-1, 1, +1))
    side += [(+1, 2 * (top + b + t), 0) for t in range(1, spare + 1)]
    return list(range(-top, top + 1)), side


def pick_N(vals, start):
    N = start
    while True:
        N += 1
        if N + min(vals) <= 0:
            continue
        fac = {v: factorint(N + v) for v in vals}
        good = True
        for v in vals:
            if not any(e % 2 == 1 and all((N + w) % q for w in vals if w != v)
                       for q, e in fac[v].items()):
                good = False
                break
        if good:
            return N


def pick_P(nums, rng):
    while True:
        P = nextprime(rng.randrange(2 ** 30, 2 ** 31 - 10 ** 4))
        if all(pow(x, (P - 1) // 2, P) == 1 for x in nums):
            return P


def zero_quadruples(X, Y, P):
    """All 4-subsets i<j<k<l with vanishing determinant |x^2+y^2, x, y, 1| mod P."""
    n = len(X)
    Q = (X * X + Y * Y) % P
    out = []
    for i in range(n - 3):
        a, b, c = (X[i + 1:] - X[i]) % P, (Y[i + 1:] - Y[i]) % P, (Q[i + 1:] - Q[i]) % P
        for s in range(len(a) - 2):
            u = (b[s] * c[s + 1:] % P - c[s] * b[s + 1:] % P) % P
            v = (c[s] * a[s + 1:] % P - a[s] * c[s + 1:] % P) % P
            w = (a[s] * b[s + 1:] % P - b[s] * a[s + 1:] % P) % P
            M = (np.outer(u, a[s + 1:]) % P + np.outer(v, b[s + 1:]) % P + np.outer(w, c[s + 1:]) % P) % P
            kk, ll = np.nonzero(M == 0)
            for k, l in zip(kk, ll):
                if k < l:
                    out.append((i, i + 1 + s, i + 2 + s + int(k), i + 2 + s + int(l)))
    return out


def analyse(size, seed, start=None, points=None, **kw):
    """start: search N upwards from here (default: a value of order n^3)."""
    rng = random.Random(seed)
    ys, side = points if points is not None else rows(size, **kw)
    vals = sorted({v for _, v, _ in side})
    N = pick_N(vals, 4 * (max(ys) + 2) ** 3 + rng.randrange(1000) if start is None else start)
    P = pick_P([N + v for v in vals], rng)
    root = {v: int(sqrt_mod(N + v, P)) for v in vals}
    for v in vals:
        if (root[v] * root[v] - N - v) % P:
            raise SystemExit("bad modular root")
    X = np.array([0] * len(ys) + [(s * root[v]) % P for s, v, _ in side], dtype=np.int64)
    Y = np.array(ys + [h for _, _, h in side], dtype=np.int64) % P
    n = len(X)
    nv = len(ys)
    height = ys + [h for _, _, h in side]
    circ = 0
    for q in zero_quadruples(X, Y, P):
        if all(t < nv for t in q) or len({height[t] for t in q}) == 1:
            continue                                # four points on x=0, or on one horizontal line
        circ += 1
    pts = [(Decimal(0), Decimal(y)) for y in ys]
    pts += [(s * Decimal(N + v).sqrt(), Decimal(h)) for s, v, h in side]
    worst, clean = 0, True
    for i, (x, y) in enumerate(pts):
        ds = sorted(((x - a) ** 2 + (y - b) ** 2).sqrt() for j, (a, b) in enumerate(pts) if j != i)
        cnt = 1
        for g, h in zip(ds, ds[1:]):
            gap = h - g
            if gap > Decimal("1e-20"):
                cnt += 1
            elif gap > Decimal("1e-45"):
                clean = False
        worst = max(worst, cnt)
    return n, N, P, circ, worst, clean


def main():
    signal.alarm(600)                                # hard time limit: the process is killed, status != 0
    t0 = time.time()
    bad = 0

    def report(name, ok):
        nonlocal bad
        print(("OK    " if ok else "FAIL  ") + name, flush=True)
        bad += 0 if ok else 1

    for size in (7, 11, 14, 18, 21, 25, 29, 36, 40, 47, 58):
        n, N, P, circ, worst, clean = analyse(size, 654 + size)
        claim = -(-(8 * size - 2) // 11)
        report(f"n={n} N={N} P={P}: concyclic 4-subsets={circ}, max distinct distances={worst}"
               f" (claimed at most {claim})", circ == 0 and clean and worst <= claim and n == size)
    n, N, P, circ, worst, clean = analyse(36, 2, twin=True)
    report(f"control reject: a symmetric pair on the upper row: concyclic 4-subsets={circ}", circ > 0)
    n, N, P, circ, worst, clean = analyse(36, 3, block=[-20, -18, -16])
    report(f"control reject: first block shifted by one: max={worst} > 26", worst > 26)
    # control accept: two perpendicular lines, n = 4p+1 with p = 6, max = 3p = 18, no four concyclic
    cross = (list(range(-6, 7)), [(s, 2 * t, 0) for t in range(6) for s in (1, -1)])
    n, N, P, circ, worst, clean = analyse(None, 77, points=cross)
    report(f"control accept: two perpendicular lines n={n}: concyclic 4-subsets={circ}, max={worst}",
           circ == 0 and worst == 18 and clean)
    print(f"time {time.time()-t0:.1f}s, failures {bad}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
