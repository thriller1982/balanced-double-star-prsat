#!/usr/bin/env python3
"""Independent verification for Section 6 (the s=2 component-accounting proof).

Verifies:
1. Connected-component deficit inequality 1.5*n1 - 0.25*n2 - 2.25*n3 <= 1.5*(2-q) - 0.25*n2 - 0.75*n3
   and worst-case outer-hub demands (1.75 for size 1, 1.25 for size 2, <= 1 for size >= 3, <= 0 for q >= 2)
   using exact fractions.Fraction arithmetic.
2. Excess-2 and excess-3 outer hub expenditure bounds against B(2) = 15/2 and B(3) = 51/4.
3. Exhaustive color-table check of the three-branch recoloring for (x, y, v, u, z) in Section 15.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product


def check_component_budgets() -> None:
    B1, B2, B3 = Fraction(9, 4), Fraction(15, 2), Fraction(51, 4)
    assert B1 == Fraction(9, 4)
    assert B2 == Fraction(15, 2)
    assert B3 == Fraction(51, 4)

    # Independent components (q=0): b=0 -> 3*0.75=9/4, b=1 -> 2*1.125=9/4, b=2 -> 1*1.5=3/2 <= 9/4
    assert 3 * Fraction(3, 4) <= B1
    assert 2 * Fraction(9, 8) <= B1
    assert 1 * Fraction(3, 2) <= B1

    # Single-vertex q=1 component: 2 edges paid 2 each => demand = 4 - 9/4 = 7/4
    assert 2 * Fraction(2) - B1 == Fraction(7, 4)

    # Non-independent components other than single-vertex q=1:
    # Connected graph with n1 deg-1, n2 deg-2, n3 deg-3 vertices in G[H1] has
    # sum(deg) = n1 + 2*n2 + 3*n3 = 2*e_int + q >= 2*(V - 1) + q = 2*(n1+n2+n3) - 2 + q,
    # hence n1 <= n3 + 2 - q.
    max_demand_size2_q1 = Fraction(-100)
    max_demand_ge3_q1 = Fraction(-100)
    max_demand_qge2 = Fraction(-100)
    checked = 0
    for V in range(2, 31):
        for n1 in range(0, V + 1):
            for n2 in range(0, V - n1 + 1):
                n3 = V - n1 - n2
                for q in range(1, 3 * V + 1):
                    # Valid degree sum for a connected multigraph/simple component of size V
                    deg_sum = n1 + 2 * n2 + 3 * n3
                    if deg_sum < 2 * (V - 1) + q:
                        continue
                    checked += 1
                    # Deficit: n1*(2*1.875 - 2.25) + n2*(1*2 - 2.25) + n3*(0 - 2.25)
                    deficit = Fraction(3, 2) * n1 - Fraction(1, 4) * n2 - Fraction(9, 4) * n3
                    rhs = Fraction(3, 2) * (2 - q) - Fraction(1, 4) * n2 - Fraction(3, 4) * n3
                    assert deficit <= rhs
                    if q == 1 and V == 2:
                        max_demand_size2_q1 = max(max_demand_size2_q1, deficit)
                    elif q == 1 and V >= 3:
                        max_demand_ge3_q1 = max(max_demand_ge3_q1, deficit)
                    elif q >= 2:
                        max_demand_qge2 = max(max_demand_qge2, deficit)

    assert max_demand_size2_q1 == Fraction(5, 4)
    assert max_demand_ge3_q1 == Fraction(1)
    assert max_demand_qge2 <= 0
    print(
        f"Checked {checked} component degree profiles: "
        f"q=1,V=2 max={max_demand_size2_q1}; q=1,V>=3 max={max_demand_ge3_q1}; q>=2 max={max_demand_qge2}."
    )

    # Excess-2 outer hub expenditure with a weak neighbor: 3 + 1.5*(3-b) + 1 + 1.75*(b-1) <= 7.5
    for b in (1, 2, 3):
        spend = Fraction(3) + Fraction(3, 2) * (3 - b) + Fraction(1) + Fraction(7, 4) * (b - 1)
        assert spend <= B2, f"b={b}: spend={spend} > {B2}"
    # Excess-2 without a weak neighbor: 4 * 1.875 == 7.5
    assert 4 * Fraction(15, 8) == B2
    # Excess-3 outer hub: at most 2 pure neighbors paid 3, remaining <= 3 low edges paid 2.25
    assert 2 * Fraction(3) + 3 * Fraction(9, 4) == B3
    print("Excess-2 and excess-3 outer hub expenditure bounds verified.")


def check_s2_yvuz_recoloring() -> None:
    """Exhaustively checks all color assignments for col(vu), col(hy), and forbidden color at z."""
    overlaps = [
        ({"q1", "q2"}, {"a1", "a2"}),             # |Q cap A| = 0
        ({"q1", "a2"}, {"a1", "a2"}),             # |Q cap A| = 1
        ({"a1", "a2"}, {"a1", "a2"}),             # |Q cap A| = 2
    ]
    checked = 0
    for Q_set, A_set in overlaps:
        universe = sorted(Q_set | A_set | {"ext1", "ext2"})
        for col_vu in universe:
            if col_vu in A_set:
                # A is the set of two colors at u other than vu, so col(vu) not in A
                continue
            for col_hy in universe:
                if col_hy in Q_set:
                    # Q is the set of two colors at h other than hx, hy, so col(hy) not in Q
                    continue
                for z_forbid in universe + [None]:
                    checked += 1
                    a = col_hy
                    if col_vu == a or col_vu in Q_set:
                        c = col_vu if col_vu in Q_set else min(Q_set)
                        vz_choices = sorted(x for x in A_set if x != z_forbid)
                        assert vz_choices
                        col_vz = vz_choices[0]
                        col_yv = "FRESH"
                    elif a in A_set and a != z_forbid:
                        c = min(Q_set)
                        col_vz = a
                        col_yv = "FRESH"
                    elif a in A_set and a == z_forbid:
                        diff = sorted(x for x in Q_set if x not in A_set)
                        assert diff
                        c = diff[0]
                        col_vz = c
                        other_A = sorted(x for x in A_set if x != a)
                        assert other_A
                        col_yv = other_A[0]
                    else:
                        c_choices = sorted(x for x in Q_set if x != z_forbid)
                        assert c_choices
                        c = c_choices[0]
                        col_vz = c
                        other_A = sorted(x for x in A_set if x != c)
                        assert other_A
                        col_yv = other_A[0]

                    # Properness at y (edges xy, hy, yv), v (edges vu, vz, yv), and z (vz != z_forbid)
                    assert len({c, col_hy, col_yv}) == 3, "Improper at y"
                    assert len({col_vu, col_vz, col_yv}) == 3, "Improper at v"
                    assert col_vz != z_forbid, "Conflict at z"

                    # Target 1: v has a color in A among {vz, yv} -> blocks uv as center edge
                    assert col_vz in A_set or col_yv in A_set
                    # Target 2: {col_vu, col_vz} meets {c, col_hy} -> blocks yv as center edge
                    assert col_vu in {c, col_hy} or col_vz in {c, col_hy}
    print(f"Exhaustive Section 6 (y,v,u,z) recoloring check passed ({checked} valid configurations).")


if __name__ == "__main__":
    check_component_budgets()
    check_s2_yvuz_recoloring()
