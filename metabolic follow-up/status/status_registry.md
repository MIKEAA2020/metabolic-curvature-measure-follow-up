# Status Registry — Standalone Follow-Up Paper (NOT v54)

Follow-up paper, path: `metabolic follow-up/`
Source target: `metabolic follow-up/manuscript/companion_followup.tex`
This registry is SEPARATE from v54's `status/status_registry.json`; v54 remains untouched.

## Claim ledger

| Claim | Label | Hash | Status |
|-------|-------|------|--------|
| Exit-Path Optic Pseudofunctoriality | `thm:exit-path-pseudofunctor` | `45877f0251c91c2fb9f7ed27e61f0db17978a51dd8660c9cc121ae9699c57dc7` | proved here (Stage 2, Section 4) |
| Codimension-1 exactness / Descent Recognition | `thm:codim1-exactness` | `5860f3ecbaa3b0bc323f89e0ec9d6c7e881e7f48bb59acbc20d29d1fad682515` | proved here (Stage 3, Section 5) |
| Codimension-2 link 2-holonomy obstruction | `thm:codim2-gerbe-obstruction` part (1) | `01d3e1897819a1bf0c3bb63a6f0ec0b5da5238a839f100af6a966256ba5a3b81` | proved here (Stage 3, Section 5) + numerical certificate (Section 6) |
| Global gluing criterion ([omega]=0) | `thm:codim2-gerbe-obstruction` part (2) | `01d3e1897819a1bf0c3bb63a6f0ec0b5da5238a839f100af6a966256ba5a3b81` | proved here (Stage 3, Section 5) |
| Worked example: three-sector phase-twisted corner | `ex:codim2-gerbe-twist` | `6c7f70b6d679d162c9d9d38fd4a50cee4676683c215c699b1505eade706cdcfe` | proved here (Section 6) |
| Discrete-band automatic vanishing | `cor:discrete-group-vanishing` | `6cf083762c29057bc1a13de5b080ed3be55f21471d931585703ed497299cffb7` | proved here under recorded hypothesis (H$_\infty$) plus homotopy-discrete residual symmetry (Stage 4, Section 7; band groups vanish identically for $k\ge3$) |
| Conical Collar Lemma | `lem:conical-collar` | `d60eb468402b60b747b219962b131506439ddd5e6b3dfa58d0ba7e6e5ca63af7` | proved here (Stage 1, Section 3) |
| Tetrahedral coherence ⇔ trivial link 2-holonomy | `prop:tetrahedral-link` | `36558207c839e203efaeda02283425c78d8c4554f3bc01068f4a6eafdadd2e24` | proved here (Stage 3, Section 5) |
| Numerical certificate (Hol₂ = −1) | `prop:codim2-cert` | `b074f95be266ab831d6c7eb6654fd7a8cb3c4f9f4edff24fc77a09038b40dab0` | verified by `scripts/verify_codim2_gerbe_obstruction.py` (PASS) |
| Discrete-wall holonomy (imported from v54) | `lem:discrete-wall-holonomy` | `d0c495796df274b72c4dba3c3e565a705c37489a74e3db388ddce498c6b6eb1f` | imported by reference from v54's Matched transitions versus physical resets theorem |
| Inductive Postnikov Gluing and Codimension-$k$ $k$-Gerbe Obstruction | `thm:inductive-k-gerbe` | `a730032301c3a80ae1b76c6e742fb60996431d23b4648025687da718b4936bd5` | proved under recorded hypotheses (H$_\infty$), (H$_{\mathrm{coeff}}$) (Stage 4, Section 7; open inputs listed in rem:stage4-outlook) |

## Artifact hashes

Hashes recorded externally in `manifest/SHA256SUMS` (per plan §13.2; reference-only attestation excluded):

- `manifest/SHA256SUMS`
- `status/status_registry.json`
- `manuscript/incidence_descent/codim2_gerbe_obstruction.json`
