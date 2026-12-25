# Status Registry — Standalone Follow-Up Paper (NOT v54)

Follow-up paper, path: `metabolic follow-up v2/`
Source target: `metabolic follow-up v2/manuscript/companion_followup_v2.tex`
This registry is SEPARATE from v54's `status/status_registry.json`; v54 remains untouched.

## Claim ledger

| Claim | Label | Hash | Status |
|-------|-------|------|--------|
| Exit-Path Optic Pseudofunctoriality | `thm:exit-path-pseudofunctor` | `45877f0251c91c2fb9f7ed27e61f0db17978a51dd8660c9cc121ae9699c57dc7` | proved here (Stage 2, Section 4) |
| Codimension-1 exactness / Descent Recognition | `thm:codim1-exactness` | `6c8914f28ec7353c1da725984777c1ea09e747bebd7194ccb754aff727c7e486` | proved here (Stage 3, Section 5) |
| Codimension-2 link 2-holonomy obstruction | `thm:codim2-gerbe-obstruction` part (1) | `01d3e1897819a1bf0c3bb63a6f0ec0b5da5238a839f100af6a966256ba5a3b81` | proved here (Stage 3, Section 5) + numerical certificate (Section 6) |
| Global gluing criterion ([omega]=0) | `thm:codim2-gerbe-obstruction` part (2) | `01d3e1897819a1bf0c3bb63a6f0ec0b5da5238a839f100af6a966256ba5a3b81` | proved here (Stage 3, Section 5) |
| Worked example: three-sector phase-twisted corner | `ex:codim2-gerbe-twist` | `2a4031ed30ebf5d7f8e51b42cfe6d1b37fb1410627d83ababa1de32c3cc2a5e3` | proved here (Section 6) |
| Discrete-band automatic vanishing | `cor:discrete-group-vanishing` | `6cf083762c29057bc1a13de5b080ed3be55f21471d931585703ed497299cffb7` | proved here under recorded hypothesis (H$_\infty$) plus homotopy-discrete residual symmetry (Stage 4, Section 7; band groups vanish identically for $k\ge3$) |
| Conical Collar Lemma | `lem:conical-collar` | `d60eb468402b60b747b219962b131506439ddd5e6b3dfa58d0ba7e6e5ca63af7` | proved here (Stage 1, Section 3) |
| Tetrahedral coherence ⇔ trivial link 2-holonomy | `prop:tetrahedral-link` | `36558207c839e203efaeda02283425c78d8c4554f3bc01068f4a6eafdadd2e24` | proved here (Stage 3, Section 5) |
| Numerical certificate (Hol₂ = −1) | `prop:codim2-cert` | `15c2e4a3b6d4c5405ecee1dfb7b6c77627816283ced4efa053381e000342a0c3` | verified by `scripts/verify_codim2_gerbe_obstruction.py` (PASS) |
| Discrete-wall holonomy (imported from v54) | `lem:discrete-wall-holonomy` | `0c8fa4a7c91f433197669417304379e4183e501ccb7d918b7b5ef69c2570a045` | imported by reference from v54's Matched transitions versus physical resets theorem |
| Inductive Postnikov Gluing and Codimension-$k$ $k$-Gerbe Obstruction | `thm:inductive-k-gerbe` | `3a2d2453f532b02a09ef4715bb367f38fd084fad96ad769d627558ad2acee91a` | proved under recorded hypotheses (H$_\infty$), (H$_{\mathrm{coeff}}$) (Stage 4, Section 7; open inputs listed in rem:stage4-outlook) |

## Artifact hashes

Hashes recorded externally in `manifest/SHA256SUMS` (per plan §13.2; reference-only attestation excluded):

- `manifest/SHA256SUMS`
- `status/status_registry.json`
- `manuscript/incidence_descent/codim2_gerbe_obstruction.json`
