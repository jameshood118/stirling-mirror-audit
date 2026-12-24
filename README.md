# A Two-Sided Integral-Point Classification and the Stirling Mirror Problem

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25612721.svg)](https://doi.org/10.5281/zenodo.25612721)


> "We don't assume what the other pilot meant—we match the box on the paper to the box on the screen, link the parent receipt, and keep the seams visible."

This is a **standalone clean-room verification archive** for **Brian Eisold's** 23 December 2026 addendum (*A two-sided integral-point classification and the Stirling mirror problem*). It is linked directly as a supplement to the 19 December 2026 proof candidate:

* **Parent Deposit (`stirling-triangular-audit`):** `https://doi.org/10.5281/zenodo.25608268`
* **Primary Author / Lead Inquiry:** Brian Eisold (`creators[]`)
* **Red Team, Researcher & Archive Curator:** James Jerrell Hood / Saiph House LLC (`contributors[]`)
* **License:** CC-BY-4.0

## What This Addendum Does

The December 19 manuscript treated the positive half-line `x >= 4`. This addendum shows that the same 12 square classes, 80 relative ideal patterns, 320 real logarithmic branches, and finite Jacobian sieve apply on both half-lines `|x| >= 4`. Using the exact polynomial reflection `P1(n) = P2(3 - n)` between unsigned first-kind Stirling numbers `c(n, n-3)` and second-kind Stirling numbers `S(n, n-3)`, both problems map to the same genus-two curve `C: z^2 = 6f(x)`.

* **Complete affine integral points on `C` (candidate):** `(-3, +-42)`, `(-2, +-6)`, `(-1, +-6)`, `(0, +-6)`, `(1, +-6)`, `(2, +-18)`, `(3, +-66)`, `(12, +-4362)`.
* **First-kind corollary (`c(n, n-3) = T_m`, `n >= 4`):** only `(n, m) = (4, 3)`, value `6 = c(4, 1)` (no further solutions for `n >= 5`).
* **Second-kind recovery (`S(n, n-3) = T_m`, `n >= 4`):** `(4, 1) -> 1`, `(5, 5) -> 15`, `(14, 363) -> 66066` (recovering Conjecture 1 of Bazsó, Mező, Pintér, and Tengely 2025).

## Clean-Room Verification Scope

`scripts/verify_mirror_addendum.py` independently verifies the mirror identity, all 16 signed affine integral points, both corollary value sets, and the Section 4 `log X` upper bound. Output is logged to `logs/verify_mirror_local.log`.

## Open Seams & Disclosures

* **Missing Companion Supplement:** The PDF (page 4) references a new Python supplement verifying the reflection, sign-independent numerical margins, survivor set, and final values. That supplement was not attached to the 24 December 2026 email.
* **Inherited External Dependency:** Like the December 19 proof candidate, full Mordell-Weil basis certification relies on Magma V2.30-1 (`magma_basis_recheck.m`, Lemma 8).
* **Minor Draft Notes:** Page 2 writes "do not depend on 2" (for `x`). Page 4 writes `1564 log 10 < 4692`; actual value is approximately `3601.24`, so the upper bound holds with extra headroom.
* **AI-Assistance Disclosure:** ChatGPT (Atlas) assisted Brian Eisold in generating the mathematical arguments, computations, code, and draft manuscript. Attribution is provisional pending independent peer review.
