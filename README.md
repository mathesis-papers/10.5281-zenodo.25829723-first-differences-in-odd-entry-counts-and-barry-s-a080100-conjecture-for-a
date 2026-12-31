# First differences in odd-entry counts and Barry's A080100 conjecture for a Sprugnoli vertical half

**Authors:** Haobo Ma, Wenlin Zhang

We apply Beck and Dilcher's signed row factorization (2021, Lemma 2) to prove Barry's A080100 conjecture for both descriptions of the vertical half (arXiv:2612.09989v1, §6, pp. 11–12). Both arrays have 2^{z(n)} odd entries in row n, where z(n) counts zeros in binary without leading zeros and z(0)=0. The triple on p. 12 multiplies each column series of the array on p. 11 by (1−4x²)^(−1/2). Rows one and two distinguish the vertical and horizontal families. For distinct positive integers p,q within either family, the counts first differ in row one if the parameters have opposite parity and otherwise one row past the largest power of two dividing |p−q|.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25829724](https://doi.org/10.5281/zenodo.25829724)
- Concept DOI: [https://doi.org/10.5281/zenodo.25829723](https://doi.org/10.5281/zenodo.25829723)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [barry-2026-sprugnoli-a080100-row-sums](https://mathesis-omega-research.apps.chrono-ai.fun/papers/barry-2026-sprugnoli-a080100-row-sums?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). First differences in odd-entry counts and Barry's A080100 conjecture for a Sprugnoli vertical half. Mathesis, version 3. https://doi.org/10.5281/zenodo.25829724

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/8c0882451d2e03e7c9505dc73c26dc24df23c778/D5/S1/Recurrence/Algebraic/BarryA080100.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/8c0882451d2e03e7c9505dc73c26dc24df23c778/D5/S1/Recurrence/Algebraic/BarryA080100.lean) | No public receipt |
| Proposition (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/8c0882451d2e03e7c9505dc73c26dc24df23c778/D5/S1/Recurrence/Algebraic/BarryA080100.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
