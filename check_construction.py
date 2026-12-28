#!/usr/bin/env python3
"""Program A (exact, symbolic in alpha).

A point is a tuple (eps, v, y): x = eps*sqrt(alpha+v), eps in {-1,0,1}; eps = 0 means x = 0
(then v is ignored).  alpha is an indeterminate (a transcendental real number > 2p).
For distinct integers v the numbers sqrt(alpha+v) are linearly independent over Q(alpha),
so every equality below is decided by integer arithmetic.

  * squared distances are compared through exact normal forms;
  * for every 4-subset the determinant |x^2+y^2, x, y, 1| is written as
    sum_v sqrt(alpha+v) * (A_v + B_v*alpha) with integers A_v, B_v; it vanishes iff all
    A_v = B_v = 0.  A vanishing determinant with four non-collinear points is a concyclic 4-set.

No use of `assert`; exit status 0 only if every line says OK.
"""
import signal
import sys
import time
from itertools import combinations
import numpy as np


def parameters(n):
    """K, p, a, b, c and the number e of extra points, as in PROOF.md, section 8."""
    K = 3 * (n - 3) // 11
    t, j = divmod(K, 3)
    a, b, c = t + (j >= 1), t + (j >= 2), t
    p = K + 1
    e = n - (2 * p + 1) - 2 * (a + b) - c
    return K, p, a, b, c, e


def construction(n, shift=0, double=False):
    """shift and double are used only by the controls."""
    K, p, a, b, c, e = parameters(n)
    if min(a - c, b - c, K - a, a + b + c - K, 2 * a + b - K, e) < 0:
        raise SystemExit("parameter conditions violated")
    D = [i + shift for i in range(1 - p, a - p + 1)] + list(range(p + 1, p + b + 1))
    pts = [(0, 0, r) for r in range(-p, p + 1)]
    for i in D:
        pts += [(1, 2 * i, 0), (-1, 2 * i, 0)]
    pts += [(1, 2 * j - 1, 1) for j in range(1, c + 1)]
    if double:
        pts += [(-1, 1, 1)]
    pts += [(1, 2 * i, 0) for i in range(p + b + 1, p + b + e + 1)]
    return pts


def two_line(p):
    """The classical perpendicular pair: n = 4p+1, max count 3p = ceil(3n/4)-1."""
    pts = [(0, 0, r) for r in range(-p, p + 1)]
    for i in range(p):
        pts += [(1, 2 * i, 0), (-1, 2 * i, 0)]
    return pts


def dist_key(a, b):
    (e, v, y), (f, w, z) = a, b
    d2 = (y - z) ** 2
    if e == 0 and f == 0:
        return ("int", d2)
    if e == 0 or f == 0:
        return ("alpha+", d2 + (w if e == 0 else v))
    if v == w:
        return ("int", d2) if e == f else ("4alpha+", d2 + 4 * v)
    return ("root", d2 + v + w, e * f, min(v, w), max(v, w))


def max_count(pts):
    return max(len({dist_key(a, b) for b in pts if b != a}) for a in pts)


def count_concyclic(pts):
    """Number of concyclic 4-subsets (exact)."""
    n = len(pts)
    e = np.array([a[0] for a in pts], dtype=np.int64)
    v = np.array([a[1] if a[0] else 10 ** 6 for a in pts], dtype=np.int64)
    y = np.array([a[2] for a in pts], dtype=np.int64)
    c1 = np.abs(e)                                   # coefficient of alpha in x^2+y^2
    c0 = np.where(e != 0, v, 0) + y * y              # constant term

    def minor(c, a, b, d):                           # det of rows (c, y, 1) for points a,b,d
        return (c[a] * (y[b] - y[d]) - c[b] * (y[a] - y[d]) + c[d] * (y[a] - y[b]))

    found = 0
    for i, j, k in combinations(range(n), 3):
        l = np.arange(k + 1, n)
        if l.size == 0:
            continue
        idx = [np.full(l.size, i), np.full(l.size, j), np.full(l.size, k), l]
        total = np.zeros(l.size, dtype=bool)
        terms = []
        for t in range(4):
            o = [idx[s] for s in range(4) if s != t]
            sg = (-1) ** t
            terms.append((v[idx[t]], sg * e[idx[t]] * minor(c0, *o), sg * e[idx[t]] * minor(c1, *o)))
        for t in range(4):
            A = sum(np.where(terms[s][0] == terms[t][0], terms[s][1], 0) for s in range(4))
            B = sum(np.where(terms[s][0] == terms[t][0], terms[s][2], 0) for s in range(4))
            total |= (A != 0) | (B != 0)
        for m in l[~total]:
            q = [pts[i], pts[j], pts[k], pts[int(m)]]
            vertical = all(a[0] == 0 for a in q)
            horizontal = len({a[2] for a in q}) == 1
            slanted = False
            if not vertical and not horizontal:
                slanted = collinear(q)
            if not (vertical or horizontal or slanted):
                found += 1
    return found


def collinear(q):
    """Exact test that all four points lie on one line (|x, y, 1| = 0 for the triples)."""
    for a, b, c in combinations(q, 3):
        s = {}
        for (P, Q, R, sg) in ((a, b, c, 1), (b, a, c, -1), (c, a, b, 1)):
            if P[0]:
                s[P[1]] = s.get(P[1], 0) + sg * P[0] * (Q[2] - R[2])
        if any(s.values()):
            return False
    return True


def main():
    signal.alarm(600)                                # hard time limit: the process is killed, status != 0
    t0 = time.time()
    bad = 0

    def report(name, ok):
        nonlocal bad
        print(("OK    " if ok else "FAIL  ") + name, flush=True)
        if not ok:
            bad += 1

    def claim(n):
        return -(-(8 * n - 2) // 11)

    equal = 0
    for n in range(7, 401):
        pts = construction(n)
        m = max_count(pts)
        equal += m == claim(n)
        if len(set(pts)) != n or len(pts) != n or m > claim(n) or claim(n) != n - 1 - 3 * (n - 3) // 11:
            report(f"n={n}: points {len(set(pts))}, max {m}, claimed {claim(n)}", False)
    report(f"n=7..400: n points, max distinct distances <= ceil((8n-2)/11) (equal for {equal} of 394)", bad == 0)
    total = 0
    for n in range(7, 61):
        c = count_concyclic(construction(n))
        total += c
        if c:
            report(f"n={n} concyclic 4-subsets={c}", False)
    report(f"n=7..60: concyclic 4-subsets={total}", total == 0)
    # control that must be accepted: the classical configuration, max = 3p for n = 4p+1
    pts = two_line(6)
    report(f"control accept: two perpendicular lines n={len(pts)} max={max_count(pts)} concyclic={count_concyclic(pts)}",
           max_count(pts) == 18 and count_concyclic(pts) == 0)
    # the example with n = 46 in PROOF.md, section 10
    pts = [(0, 0, r) for r in range(-13, 15) if abs(r) != 1]
    pts += [(s, 2 * i, 0) for i in list(range(-17, -13)) + list(range(10, 14)) for s in (1, -1)]
    pts += [(1, 2 * i - 1, 1) for i in range(-3, 1)]
    report(f"example n={len(set(pts))}: max={max_count(pts)} (Theorem C gives {claim(46)}), concyclic={count_concyclic(pts)}",
           len(set(pts)) == len(pts) == 46 and max_count(pts) == 33 and count_concyclic(pts) == 0)
    # controls that must be rejected
    c = count_concyclic(construction(36, double=True))
    report(f"control reject: a symmetric pair on y=1 gives {c} concyclic 4-subsets", c > 0)
    m = max_count(construction(36, shift=-1))
    report(f"control reject: first block shifted by one gives max={m} > {claim(36)}", m > claim(36))
    print(f"time {time.time()-t0:.1f}s, failures {bad}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
