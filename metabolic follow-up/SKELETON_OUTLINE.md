# Metabolic Follow-Up Paper — Skeleton / Outline (Step 1 of N, refined)

**Work product:** standalone follow-up paper (NOT v55), path:
`metabolic follow-up/` seeded from verified claims in `Google-mc companion followup.txt`
and the v54 geometric bridges (fixed_normal_flatness_v51, conical_star_frame_v51,
whitney_common_frame_v51, order_observable_geometry_v51).

**Scope discipline:** v54 is NOT modified. v54's theorem spine (`thm:common-frame-descent`
etc.) and `status_registry.json` (8/8) stay untouched.

**Target length:** ~55 pages (amsart, 11pt). Page estimates below are guides, not
hard caps.

---

## Section plan (refined order)

| § | Title | Est. pp | Role |
|---|-------|---------|------|
| 1 | Introduction | 6 | Finding O1 recap; four obstructions A–D **mapped to stages**; theorem spine A–E; "structure of the paper"; cross-version discipline |
| 2 | Setup: Conically Stratified Viability Spaces and Exit Paths | 5 | Definitions: regularity, exit-path 2-category, viable-optics 2-category; **Notation and Conventions** |
| 2.x | Imported Hypotheses from v54 | 1 | Table of the four S3 bridges → the stages that use them (black-box imports) |
| 3 | Stage 1 — Conical Collar Lemma | 6 | biequivalence of stratum-level and tubular-neighborhood viable optics |
| 4 | Stage 2 — Exit-Path Optic Pseudofunctor | 7 | pseudofunctor $F$: Exit_{≤2}(X,S)^op → 2Cat, conical limits, pentagonator |
| 5 | Stage 3 — Codimension-2 Gerbe Obstruction & Exactness | 12 | codim-1 exactness, link 2-holonomy class [ω], global gluing iff [ω]=0, torsor |
| 6 | Worked Example — Three-Sector Phase-Twisted Corner + Computational Certificate | 9 | ℝ² codim-2 corner, Hol₂ = −1, numerical certificate |
| 7 | Stage 4 — Inductive k-Gerbe Generalization | 6 | k≥3, abelianization, discrete/continuous dichotomy |
| 8 | Related Work | 4 | Giraud/Breen/Bartels; Lurie HTT exit-path ∞-categories; Ayala–Francis–Tanaka conically stratified spaces; optics (Riley et al.); viability (Aubin) |
| 9 | Relationship to v54 & Claim Ledger | 2 | no v54 modification, new status_registry, citation posture |
| A | Proof Expansions (Stage 1, Stage 2, tetrahedral proposition) | 6 | formal expanded proofs |
| B | Computational Certificate (Python script) | 1 | script + verified output |
| C | SHA-256 Manifest | 0.5 | artifact list and hash policy |
| D | Risks & Mitigations | 3 | R1–R5 with mitigations (moved here from a main section) |
| **Total** | | **~63** | target ~55 after tightening |

---

## Mapping tables (to be added to the outline and to Section 2 / Introduction)

### (i) Obstruction → stage resolution

| Obstruction (from the task) | Resolved by |
|---|---|
| (A) Verified Grothendieck topology (exit-path/conical coverage) | Stage 2 (exit-path pseudofunctor F) |
| (B) Full 2-cocycle / tetrahedral (3-simplex/pentagonator) coherence | Proposition 5.1 (tetrahedral coherence ⇔ trivial link 2-holonomy) + Stage 2 pentagonator coherence |
| (C) Link monodromy / gerbe obstruction classes around codim ≥ 2 | Stage 3 part (2) ([ω] ∈ H²_strat(X; ℤ₂)) |
| (D) Essential surjectivity of gluing | Stage 3 part (3) (global gluing iff [ω]=0) + Stage 4 torsor classification |

### (ii) v54 bridge → stage that uses it

| v54 bridge | Role | Used in |
|---|---|---|
| fixed_normal_flatness_v51 | normal flatness (radial rays have constant active normal cone) | Stage 1 (essential surjectivity of the collar lemma) |
| conical_star_frame_v51 | radial transport along conical fibers | Stage 1, Stage 2 |
| whitney_common_frame_v51 | trivialization of normal cones on wall intersections | Stage 2 (conical boundary limits for backward costates, composition coherences) |
| order_observable_geometry_v51 | projections Π_{αβ} locally constant along radial rays | Stage 2 (backward costate boundary limits) |

### (iii) Proof-status legend (to state in Section 2)

- **Proved here:** Lemma 3.1, Theorem 4.1, Theorem 5.1 (parts 1–3), Proposition 5.1, Example 6.1, Theorem 8.1, Corollary 8.1.
- **Expanded in Appendix A:** proofs of Lemma 3.1, Theorem 4.1, Proposition 5.1.
- **Imported from v54 (black boxes):** the four S3 bridges (above) and v54's Matched transitions versus physical resets theorem (used in R2 mitigation).
- **Standard:** Giraud–Breen–Bartels 2-cocycle / gerbe cohomology (cited, not re-proved).

---

## The theorem spine (claim ledger)

- **Theorem A** (`thm:exit-path-pseudofunctor`): Exit-Path Pseudofunctoriality of Wall-Compatible Viable Optics.
- **Theorem B** (`thm:codim2-gerbe-obstruction`): Codimension-1 exactness / Codimension-2 link 2-holonomy obstruction / Global gluing criterion ([ω]=0).
- **Theorem C** (`thm:inductive-k-gerbe`): Inductive Postnikov gluing + codimension-k k-gerbe obstruction.
- **Corollary D** (`cor:discrete-group-vanishing`): Automatic vanishing for homotopy-discrete residual symmetry groups.
- **Example E** (`ex:codim2-gerbe-twist`): Three-sector phase-twisted corner, Hol₂ = −1, blocks global gluing.

Every theorem carries: label, statement, proof sketch (expanded in Appendix A), and a hash+reviewer slot to be recorded in a NEW `status/status_registry.md` (NOT v54's).

---

## Cross-version discipline

- v54 remains airtight: do not touch `companion_categorical_v54.tex`, `companion_refs_v54.bib`, `status/status_registry.json`.
- The follow-up imports v54's four S3 bridges *by reference* as hypotheses, not by copying claims.
- Citations `giraud1971cohomologie`, `breen1994classification`, `bartels2004higher` are used to *prove an explicit obstruction*, never to skip a proof.

---

## Immediate next step (Step 2 — continue)

Write `manuscript/companion_followup.tex` with the refined order: Sections 1–2 (as already drafted), then the new subsection "Imported Hypotheses from v54" (in Section 2), then Stages 1–4, the Worked Example (with Computational Certificate folded in as a subsection or kept adjacent), Related Work, Relationship to v54, and appendices A–D (with Risks moved to Appendix D). Fix the two `\cite*` misuse items already done, and re-verify compilation.
