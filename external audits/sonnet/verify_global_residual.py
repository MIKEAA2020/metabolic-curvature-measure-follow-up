#!/usr/bin/env python3
"""Numerical checks for global_residual_supplement.tex (supplement to companion_followup_v2).

These are regression and counterexample checks, not proofs. Requires numpy only.
"""
import numpy as np

rng = np.random.default_rng(20261225)
FAILS = []


def check(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}  {detail}")
    if not ok:
        FAILS.append(name)


def H(a):
    return np.conj(np.swapaxes(a, -1, -2))


def rand(shape, cplx):
    x = rng.standard_normal(shape)
    return x + 1j * rng.standard_normal(shape) if cplx else x


def family(dim, m, n, cplx):
    """Lipschitz family of m x n matrices over the d-torus, sampled on a grid."""
    g = {1: 600, 2: 48, 3: 16}[dim]
    t = np.linspace(0, 2 * np.pi, g, endpoint=False)
    pts = np.stack(np.meshgrid(*([t] * dim), indexing="ij"), -1).reshape(-1, dim)
    R = np.broadcast_to(rand((m, n), cplx), (len(pts), m, n)).copy()
    for a in range(dim):
        for f in (1, 2):
            R = R + np.cos(f * pts[:, a])[:, None, None] * rand((m, n), cplx) / f
            R = R + np.sin(f * pts[:, a])[:, None, None] * rand((m, n), cplx) / f
    return R


def sv(R):
    return np.linalg.svd(R, compute_uv=False)


def opnorm(R):
    return sv(R)[..., 0]


# ---- Theorem 1: a continuous rank-k approximant always attains Eckart-Young
for cplx in (False, True):
    R = family(2, 6, 6, cplx)
    for k in (1, 3):
        t = sv(R)[:, k].max()
        U, s, Vh = np.linalg.svd(R)
        S = (U * np.maximum(s - t, 0)[:, None, :]) @ Vh
        err = opnorm(R - S).max()
        ranks = (sv(S) > 1e-9).sum(1).max()
        check(f"Thm1 soft threshold cplx={cplx} k={k}", err <= t * (1 + 1e-10) and ranks <= k,
              f"err={err:.4f} sigma_(k+1)={t:.4f} rank<={ranks}")

# ---- Theorem 2: ridge decoders reach sup ||R restricted to ker E||
R = family(2, 6, 6, False)
E = family(2, 3, 6, False)
_, _, Vh = np.linalg.svd(E)
rank_ok = sv(E)[:, -1].min() > 1e-3
K = H(Vh[:, 3:, :])
tau = opnorm(R @ K).max()
errs = []
for lam in (1e-2, 1e-5, 1e-9):
    D = R @ H(E) @ np.linalg.inv(E @ H(E) + lam * np.eye(3))
    errs.append(opnorm(R - D @ E).max())
check("Thm2 decoder elimination", errs[-1] <= tau * (1 + 1e-3) and errs[-1] >= tau * (1 - 1e-9),
      f"sup||R|kerE||={tau:.5f} errors(lambda)={['%.5f' % e for e in errs]} full-rank E: {rank_ok}")

# ---- Theorem 3: the retraction (eps, beta) -> (eps, t beta) stays admissible
for cplx in (False, True):
    n, k = 6, 4
    tried = bad = 0
    while tried < 400:
        A = rand((n, n), cplx)
        _, s, Vh = np.linalg.svd(A)
        j = int(rng.integers(1, k))
        tau = 0.5 * (s[j - 1] + s[j])
        V = H(Vh)
        w = np.r_[np.ones(j), rng.uniform(0, 0.6, n - j)]
        Eb = (rand((k, n), cplx) * w)          # coordinates in the right singular basis

        def worst(t):
            Et = Eb.copy()
            Et[:, j:] *= t
            Et = Et @ H(V)
            _, _, W = np.linalg.svd(Et)
            return np.linalg.norm(A @ H(W)[:, k:], 2)

        if worst(1.0) >= tau:
            continue
        tried += 1
        bad += any(worst(t) >= tau for t in np.linspace(0, 1, 21))
    check(f"Thm3 retraction cplx={cplx}", bad == 0, f"{tried} admissible encoders, {bad} violations")

# ---- Theorem 5: constant random G, q = floor(dim/beta) spare coordinates
for cplx in (False, True):
    beta = 2 if cplx else 1
    for dim in (1, 2, 3):
        q = dim // beta
        R = family(dim, 6, 6, cplx)
        for k in (q + 1, q + 2):
            tau = sv(R)[:, k - q].max()        # sigma_{k-q+1}
            G = rand((k, 6), cplx)
            w, V = np.linalg.eigh(H(R) @ R)
            h = np.maximum(w - tau**2, 0)
            E = G @ ((V * h[:, None, :]) @ H(V))
            we, Ve = np.linalg.eigh(H(E) @ E)
            we = np.maximum(we, 0)
            lam = 1e-10
            err = opnorm(R @ ((Ve * (lam / (we + lam))[:, None, :]) @ H(Ve))).max()
            check(f"Thm5 dim={dim} cplx={cplx} k={k}", err <= tau * (1 + 1e-4),
                  f"error={err:.5f}  bound sigma_(k-q+1)={tau:.5f}  pointwise sigma_(k+1)="
                  f"{(sv(R)[:, k].max() if k < 6 else 0):.5f}")

# ---- Theorem 6: with q = d spare coordinates missing, random encoders must fail
th = np.linspace(0, 2 * np.pi, 4001)
u = np.stack([np.cos(th / 2), np.sin(th / 2)], 1)
hits = 0
for _ in range(200):
    c = rng.standard_normal((5, 2))
    s = rng.standard_normal((5, 2))
    E = sum(np.cos(f * th)[:, None] * c[f] + np.sin(f * th)[:, None] * s[f] for f in range(5))
    val = (E * u).sum(1)
    hits += np.any(np.sign(val[:-1]) != np.sign(val[1:]))
check("Thm6 sharpness RP^1 (Mobius), k=1", hits == 200,
      f"E u changes sign for {hits}/200 random continuous encoders")

# ---- Proposition 8: the v2 headline datum is isomorphic to the constant optic
phi = lambda t: np.exp(-0.5j * t)
f_phase = lambda t: np.exp(0.5j * t)
grid = np.linspace(0, 2 * np.pi, 1001)
check("v2: residual gauge trivialises every chart",
      np.allclose(phi(grid) * f_phase(grid), 1) and np.allclose(f_phase(grid).conj() / phi(grid), 1))
g31 = -1
check("v2: gauge compatible across the seam", np.isclose(phi(0) * g31, phi(2 * np.pi)))
check("v2: full loop holonomy (sectors x seam) is +1", np.isclose(f_phase(2 * np.pi) * g31, 1),
      "the reported -1 omits the seam factor")
alpha = 0.25
gq = np.exp(2j * np.pi * alpha)
check("v2 k-sector, alpha=1/4: stated seam map is not a morphism",
      not np.isclose(gq * np.exp(2j * np.pi * alpha), 1), f"g.f_k = {gq * gq:.3f} != f_1 = 1")

print("\nALL CHECKS PASSED" if not FAILS else f"\nFAILED: {FAILS}")
raise SystemExit(bool(FAILS))
