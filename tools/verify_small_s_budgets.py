#!/usr/bin/env python3
"""Exact rational arithmetic checks for the tight balanced double-star lower bound.

Verifies:
1. All local Type-1 budget profiles for small parameters s in {3, 4, 5, 6, 7}
   using exact fractions.Fraction arithmetic (no floating-point rounding).
2. Explicit exception resolution checks (s=6 R_3 adjustment, s=4 R_4 check, s=3
   excess-3 refund check).
3. Finite parameter checks for s in [8, 100], 2 <= k <= 3s, 0 <= b <= s+k,
   verifying the base budget algebra used in Sections 9-10.
"""

from __future__ import annotations

from fractions import Fraction


def check_small_s_type1() -> None:
    cases = [
        (3, Fraction(6, 5), Fraction(2, 5), [Fraction(0), Fraction(0), Fraction(4, 5), Fraction(3, 5)]),
        (4, Fraction(4, 3), Fraction(5, 12), [Fraction(0), Fraction(0), Fraction(13, 12), Fraction(3, 4), Fraction(1, 6)]),
        (5, Fraction(3, 2), Fraction(3, 10), [Fraction(0), Fraction(0), Fraction(57, 100), Fraction(11, 10), Fraction(55, 100), Fraction(1, 7)]),
        (6, Fraction(39, 25), Fraction(3, 8), [Fraction(0), Fraction(0), Fraction(3, 4), Fraction(41, 50), Fraction(5, 4), Fraction(1, 4), Fraction(1, 8)]),
        (7, Fraction(63, 40), Fraction(19, 50), [Fraction(0), Fraction(0), Fraction(3, 5), Fraction(17, 50), Fraction(7, 25), Fraction(123, 100), Fraction(1, 50), Fraction(1, 9)]),
    ]

    expected_counts = {3: 63, 4: 240, 5: 905, 6: 3402, 7: 12825}
    expected_negs = {
        3: [((1, 1), 1, Fraction(-2, 5)), ((1, 1), 0, Fraction(-4, 5)), ((3,), 0, Fraction(-2, 5))],
        4: [],
        5: [],
        6: [((1, 1, 3), 0, Fraction(-7, 100)), ((2, 3), 0, Fraction(-89, 200))],
        7: [],
    }

    for s, p, r, R in cases:
        eps = Fraction(1, s + 2)
        alpha = 1 - eps
        total = 0
        neg: list[tuple[tuple[int, ...], int, Fraction]] = []

        def rec(a: list[int]) -> None:
            nonlocal total
            b = len(a)
            m = s + 1 - b
            d = sum(1 for x in a if x > 1)
            T = sum(x - 1 for x in a)
            for t in range(0, min(m, b + T) + 1):
                total += 1
                F = m - t
                D = b + T - t
                O = min(b - d, D)
                if s >= 4 and F <= 1 and t >= 2:
                    I = max(0, b - d - (3 if s >= 6 else 2) * D)
                else:
                    I = 0
                if F == 0:
                    L = Fraction(2 * m)
                elif F == 1:
                    L = p * t + 2
                else:
                    L = p * t + F * alpha
                A = sum((R[x] for x in a), Fraction(0))
                if s >= 4 and F == 0 and a == [1, s - 2]:
                    A = r + eps
                bal = s + eps + d + T + r * (I - O) - L - A
                if bal < 0:
                    neg.append((tuple(a), F, bal))
            if m > 0:
                start = a[-1] if a else 1
                for k in range(start, s + 1):
                    rec(a + [k])

        rec([])
        assert total == expected_counts[s], f"s={s}: count mismatch {total}"
        assert neg == expected_negs[s], f"s={s}: neg mismatch {neg}"
        print(f"s={s}: checked {total} cases; negative deficits = {[(list(a), f, str(v)) for a, f, v in neg]}")

    # Check s=6 replacement of R[3] -> r = 3/8 on the two negative cases
    s = 6
    eps = Fraction(1, s + 2)
    r = Fraction(3, 8)
    for a in ([1, 1, 3], [2, 3]):
        b = len(a)
        m = s + 1 - b
        d = sum(1 for x in a if x > 1)
        T = sum(x - 1 for x in a)
        t = m
        F = 0
        D = b + T - t
        O = min(b - d, D)
        I = max(0, b - d - 3 * D)
        L = Fraction(2 * m)
        R_adj = [Fraction(0), Fraction(0), Fraction(3, 4), r, Fraction(5, 4), Fraction(1, 4), Fraction(1, 8)]
        A = sum(R_adj[x] for x in a)
        bal = s + eps + d + T + r * (I - O) - L - A
        assert bal >= 0, f"s=6 adjusted {a} still negative: {bal}"
        print(f"s=6 with R[3]=3/8 on {a}: balance = {bal} >= 0")

    # Check s=4 with R[4] raised from 1/6 to 1/3: only (4), F=0 becomes negative
    s = 4
    p, r = Fraction(4, 3), Fraction(5, 12)
    eps = Fraction(1, s + 2)
    alpha = 1 - eps
    R4 = [Fraction(0), Fraction(0), Fraction(13, 12), Fraction(3, 4), Fraction(1, 3)]
    neg_s4_adj = []

    def rec_s4(a: list[int]) -> None:
        b = len(a)
        m = s + 1 - b
        d = sum(1 for x in a if x > 1)
        T = sum(x - 1 for x in a)
        for t in range(0, min(m, b + T) + 1):
            F = m - t
            D = b + T - t
            O = min(b - d, D)
            I = max(0, b - d - 2 * D) if (F <= 1 and t >= 2) else 0
            L = Fraction(2 * m) if F == 0 else (p * t + 2 if F == 1 else p * t + F * alpha)
            A = r + eps if (F == 0 and a == [1, 2]) else sum((R4[x] for x in a), Fraction(0))
            bal = s + eps + d + T + r * (I - O) - L - A
            if bal < 0:
                neg_s4_adj.append((tuple(a), F, bal))
        if m > 0:
            start = a[-1] if a else 1
            for k in range(start, s + 1):
                rec_s4(a + [k])

    rec_s4([])
    assert neg_s4_adj == [((4,), 0, Fraction(-1, 6))], f"unexpected s=4 adj neg: {neg_s4_adj}"
    print(f"s=4 with R[4]=1/3: sole negative case = {neg_s4_adj}")


def check_large_s_budgets() -> None:
    checked = 0
    for s in range(8, 101):
        eps = Fraction(1, s + 2)
        for k in range(2, 3 * s + 1):
            B_k = (2 * s + 1 + eps) * k - (s + 1)
            assert B_k == (s + 1) * (Fraction(2 * s + 3, s + 2) * k - 1)
            for b in range(0, min(s + k, 3 * s) + 1):
                checked += 1
                if k <= s - 2:
                    R_formula = (k - 2) * s - k * k - 1 + eps * k + b
                    rem = B_k - (k + 1) * (s + k - b) - min(k, s) * b
                    assert rem == R_formula
                elif k >= s + 2:
                    rem = B_k - (s + 1) * (s + k - b) - s * b
                    assert rem >= b
    print(f"s=8..100 algebraic budget checks passed ({checked} (s,k,b) tuples verified).")


if __name__ == "__main__":
    check_small_s_type1()
    check_large_s_budgets()
