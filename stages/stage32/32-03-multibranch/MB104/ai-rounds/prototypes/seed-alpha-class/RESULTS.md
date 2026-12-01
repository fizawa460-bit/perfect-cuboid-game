# Seed α — first test: the class [Z] of the preimage component

Date: 2026-11-27. Status: conditional / unaudited / no credit.
Script: `class_test.py` (exact rational arithmetic; all checks reproduced below).

**Verdict: no teeth.** The preimage construction *does* determine [Z̄] for
k = 8 — there is no splitting ambiguity — but the correlation part is
equivalent to a class component that the records never record, and every
constraint the construction imposes (product adjunction, box adjunction,
G8-invariance, integrality parity) is simultaneously satisfiable for the
ε=1 ray passport at every N. The seed's key premise — that δ(Z̄) must stay
linear, forcing near-total cancellation of 2n₁n₂ — is false: δ(Z̄) is
legitimately quadratic for preimage components (F70's own saturated class
has δ(Z̄) = 3136ℓ² + 224ℓ, reproduced exactly by the class formalism in §5).

---

## 1. The construction of Z (F70, exact)

Source: `MB104-F70.md` in the repo
(`stages/stage32/32-03-multibranch/MB104/drive-research/research/`).

- **B** is the box surface in P⁶ defined by four quadrics in coordinates
  (Z₁,Z₂,Z₃,W₁,W₂,W₃,C₀):
  Z₁²=W₂²+W₃², Z₂²=W₁²+W₃², Z₃²=W₁²+W₂², C₀²=W₁²+W₂²+W₃².
  Normal, 48 nodes; X = minimal resolution, H hyperplane class,
  F_j exceptional curves (H²=16, F_j²=−2).
- **C8** ⊂ P⁴: a²=c²+d², b²=c²−d², e²=2cd — smooth complete intersection
  of three quadrics, degree 8, genus 5. G8 ≅ (Z/2)³ = sign flips of a, b, e.
  Each single involution has 8 fixed points, the other non-identity
  elements have none; the three fixed sets are disjoint.
- **q : C8×C8 → B** is built from seven bilinear sections
  (C₀=c₁c₂+d₁d₂, W₃=c₁c₂−d₁d₂, W₁=d₁c₂+c₁d₂, W₂=i(d₁c₂−c₁d₂),
  Z₁=b₁b₂, Z₂=a₁a₂, Z₃=e₁e₂). F70 §2:
  「これは大域射q:C_8×C_8→Bであり q^*H = pr_1^*h + pr_2^*h, deg h = 8」
  「一般点では…逆像はちょうど8点、対角G_8の一軌道である。従ってqは次数8で
  … B ≃ (C_8×C_8)/G_{8,diag} を得る。」
  q is étale outside the preimages of the 48 nodes (inertia −Id there,
  quotient singularities A1).
- **Z** (F70 §3): 「C̄⊂BをCの像、Z̄をq^{-1}(C̄)の既約成分とし、その正規化を
  Zとする。S⊂G_8をZ̄の対角安定化群、k=|S|、逆像成分数をe_qとする。一般点
  ではqはG_8-Galois被覆なので、成分への作用は推移的で e_q=8/k,
  Z/S ≃ E, deg(Z→E)=k。」
  And: 「qは余次元1で非分岐なので、Weil引戻しq^*C̄は異なるe_q成分の和で、
  各重複度1」 — the full preimage class is the sum of the e_q component
  classes, each with multiplicity 1; components are conjugate under the
  diagonal G8 action, which preserves both projection degrees.

**F70's own population is narrow**: actual irreducible reduced
non-exceptional curves C ⊂ X with C ≡ ℓP_Σ,
P_Σ = 7H − 4Σ_{j∈Σ}F_j, |Σ| = 14, g(E) ≤ 1. For this class F70 *forces*
g(E)=1, both legs étale, d₁=d₂=7kℓ, g(Z)=28kℓ+1, 8ℓ transverse branches
per support point (RH saturation, §4). This is the ε=0 saturated class
(M = d = 112ℓ).

**What F70's explicit numbers refer to** (the "ℓ ≤ 14029, C² bounds"):
they are internal to that one class and conditional on F69's analytic
lemma d ≤ 196416 (§5: d=[Γ:K_a] ≤ 196416, applied with the leg degree
d = 7kℓ). Hence ℓ ≤ 196416/(7k): 14029 (k=2), 7014 (k=4), 3507 (k=8);
H·C ≤ 112ℓ; and C² = ℓ²·P_Σ² with
P_Σ² = 49·16 − 16·28 = 336, so C² ≤ 336·14029² = 66,129,114,576.
They are **not** numerical-class data about NS(C8×C8); F70 computes no
class of any curve in C8×C8 beyond q^*H = pr₁^*h + pr₂^*h.

**General population (F71–F73)**: Z is the same object. F73 §1:
「MB101の実既約被約低種数多枝曲線の厳密変換C、その正規化E、g=g(E)∈{0,1}
を取る。…実逆像成分の正規化Z、安定化群S⊂G8、k=|S|、p:Z→E、非定数二脚
f_i:Z→C8、脚次数n_iはF70/71と同じ。」 F71's identities used throughout:
n₁+n₂ = kd/8 and ε = deg 𝒟₁ + deg 𝒟₂ + (M − B_o).

**The ray passport** (F73 §7.2, formal — no curves constructed):
「N≥3に対して、k8,g1、n1=N−1,n2=N、B_o=M=r=2N、D1の次数1、D2=0、
分岐因子は節点枝集合外の別位置という形式会計を取る。L1、c_off0、ε1、
d=2N−1で、今回の数値必要条件と局所passportは通る。」 and the file's own
conclusion: 「これは二つの実大域写像や同じ実S-coverの構成ではない。」

## 2. NS(C8×C8)⊗ℚ from the recorded data

Computed in `class_test.py` §A–B from F70's recorded data alone
(g(C8)=5; fixed points: singles 8, others 0; E_s elliptic, F75 §1;
End(E_s)=ℤ[i], F82 appendix D §D2).

**Intersection form on span{F₁, F₂, Γ_g (g ∈ G8)}** (Γ_g = graph of g,
Δ = Γ₁): F_i²=0, F₁·F₂=1, Γ_g·F_i=1, Γ_g²=2−2g=−8, and for g≠h,
Γ_g·Γ_h = |Fix(g⁻¹h)| ∈ {8 (single), 0 (double/triple flip)} —
transversality holds because a finite-order automorphism of a curve with
a fixed point of derivative 1 is the identity. Primitive parts
D₀(Γ_g) = Γ_g − F₁ − F₂ have Gram matrix D₀(Γ_g)·D₀(Γ_h) = Γ_g·Γ_h − 2
(diagonal −10; 6 if g⁻¹h is a single involution; −2 otherwise).
**Rank 4**, circulant eigenvalues by character: −16 (×3), −32 (×1), 0 (×4)
— negative definite on its span, as Hodge index requires.

**Character decomposition of H⁰(C8, ω)** (traces: id 5; singles −3 since
C8/⟨s⟩ = E_s has genus 1; doubles/triple +1 since RH with 0 fixed points
gives quotient genus 3): multiplicities d_χ = 1 for exactly the three
characters with χ(s_i) = −1 for precisely two i, d_χ = 2 for
χ = (−1,−1,−1), and 0 for the other four characters. Quotient genera by
RH: C8/⟨s⟩ = 1, C8/⟨τ⟩ = 3 (τ fixed-point-free), C8/G8 = 0.
Hence **Jac(C8) ∼ E_{χ₁} × E_{χ₂} × E_{χ₃} × A₂**, the three elliptic
factors being the quotients E_{s_i}, and A₂ a 2-dimensional factor =
Jac of the genus-2 quotient C8/⟨double flips⟩ (the (−−−) isotypic part).
The four characters with d_χ > 0 are exactly the four nonzero-eigenvalue
characters of the graph Gram matrix — the graph classes Γ_g span the
"scalar on each isotypic block" part (dimension 4) of the G8-commutant in
End^s(Jac C8).

**What the records do NOT determine**:
- the structure of A₂ (simple vs. E′²; End(A₂); whether E′ ≃ E_s);
- whether the three E_{s_i} are pairwise isomorphic (F82-D proves
  End(E_s)=ℤ[i] for the treated s; the F76 model is uniform in s but no
  audited statement covers all three);
- consequently the full NS(C8×C8) lattice, its invariant part's
  discriminant, and all cross-terms Hom(E_{χ_i}, A₂).
None of this is needed for the verdict: the G8-invariant correlation
space has dimension ≥ 4 (the graph span), negative definite, and that
already makes its represented values too dense at scale N² to exclude
the ray by integrality (see §4).

## 3. The class identities (the test setup)

For the ray, k=8, so **e_q = 1: [Z̄] = q^*[C̄] exactly** — no splitting
ambiguity, and diagonal-G8-invariance is automatic. Write

- [Z̄] = n₁F₁ + n₂F₂ + D₀, D₀ ⊥ F₁,F₂, Q := −D₀² ≥ 0, so
  [Z̄]² = 2n₁n₂ − Q, and [Z̄]·K = 8(n₁+n₂) (K_{C8} = h, deg 8).
- [C] = (d/16)H − Σ_j (M_j/2)F_j + C′ on X, C′ ⊥ H, F_j (M_j = C·F_j ≥ 0,
  ΣM_j = M). Mumford pullback π^*[C̄] = [C] + Σ(M_j/2)F_j = (d/16)H + C′.
- For the finite quotient q, (q^*D)² = 8·D²_B = 8·(π^*D)² (standard for
  quotient maps with Mumford intersections; spot-checked in the script
  §E on D = H: 128 = 8·16, and on D = R_g := q(Γ_g), a conic through
  6 nodes with multiplicity 1: Γ_g² = −8 = 8·(−1)).

Hence **[Z̄]² = d²/2 + 8C′²**, and with d = n₁+n₂:

> **Q = −(n₁−n₂)²/2 − 8C′².** For the ray: **Q = −1/2 − 8C′².**

So the correlation part of [Z̄] *is* the carrier's unrecorded extra class
C′ (the component of [C] orthogonal to H and all F_j), rescaled. F70–F82
record [C] only through (d, the M_j, ε) — C′ appears nowhere.

Constraints:
1. **Product adjunction**: δ(Z̄) = p_a(Z̄) − g(Z) ≥ 0,
   p_a(Z̄) = 1 + n₁n₂ − Q/2 + 4(n₁+n₂). Ray: g(Z) = 4N+1 (F70 (4.1) with
   k=8, g(E)=1, B_o=2N; equals the RH bound g(Z) ≥ 4n₂+1).
   ⇒ Q ≤ 2N² + 6N − 8 =: budget(N).
2. **Box adjunction** (the recorded MB102 bound C² ≥ 2g−2−d, cf. F73 §6):
   δ(C) = p_a(C) − g(E) ≥ 0 ⇔ C² ≥ −d
   ⇔ −C′² ≤ d + d²/16 − (1/2)ΣM_j²
   ⇔ Q ≤ d²/2 + 8d − 4ΣM_j² − 1/2 =: boxQ.
   (Using also δ(C̄) = δ(C) + ΣM_j²/4 and δ(Z̄) = 8δ(C̄) − 2B_o:
   the two genus conditions coincide exactly when ΣM_j² = M.)
3. **Parity/integrality at ℚ-level**: p_a(Z̄) ∈ ℤ forces Q ∈ 2ℤ≥0, i.e.
   −C′² = (2Q+1)/16 ∈ {1/16, 5/16, …}: the ray's asymmetry n₁≠n₂ forces
   C′ ≠ 0, but only at the 1/16 scale.
4. **Invariance**: D₀ lies in the G8-commutant part of End^s(Jac C8),
   which contains the 4-dimensional graph span of §2 — no restriction
   beyond a ≥4-dimensional negative-definite rational quadratic space.

## 4. Outcome of the class test

Feasibility scan (script §C), N = 3…2000, using the *most favourable*
contact distribution for the ray (ΣM_j² minimal: contacts spread over
the 48 nodes, M_j ≤ d):

- budget(N) = 2N² + 6N − 8; boxQ(N) = budget(N) exactly while 2N ≤ 48
  (all contacts 0/1, so δ(Z̄) = 8δ(C)), and boxQ(N) < budget(N) for
  N ≥ 25, with boxQ/budget → 5/6 (boxQ ~ (5/3)N²).
- **For every N there are admissible classes**: e.g. Q = 0 (i.e.
  C′² = −1/16, D₀ = 0, [Z̄] = (N−1)F₁ + NF₂) satisfies both genus
  conditions whenever the contact is spread, and the full feasible range
  0 ≤ Q ≤ min(budget, boxQ) is available at the rational level.

So the cancellation is **not** forced to near-totality, and no value in
the feasible range is forbidden: δ(Z̄) simply absorbs the quadratic term
(δ(Z̄) ranges from ~N²/3 up to ~N² over the feasible classes). The
binding constraint is the box genus δ(C) ≥ 0 — already recorded (MB102) —
and it sits strictly inside the product adjunction budget for N ≥ 25.
The construction determines [Z̄] = q^*[C̄] but the records determine
[C̄] only modulo exactly the component (C′) that the test needed.

**Consistency check on the one fully known class** (script §D): for
F70's saturated class C ≡ ℓP_Σ one has C′ = 0, π^*[C̄] = 7ℓH,
Q = 0, and δ(Z̄) computed from the cover (8δ(C̄) − 2B_o) and from the
class (p_a(Z̄) − g(Z)) agree exactly: 3136ℓ² + 224ℓ (ℓ=1: 3360).
This validates the formalism — and shows concretely that a preimage
component's δ is quadratic in the degree parameter, with **zero**
correlation part. The seed's premise that g(Z) being linear forces the
correlation part to cancel 2n₁n₂ "down to a linear remainder" conflates
δ(Z̄) ≥ 0 with δ(Z̄) = O(linear); nothing in the construction bounds
δ(Z̄) above by anything sub-quadratic.

## 5. Verdict

- **Mechanism has teeth? No** — at the level of numerical classes over ℚ,
  which is the level the seed proposed to test. The ray passport is
  class-feasible for all N; the would-be rigid quantity Q is a free
  parameter in a wide range [0, ~(5/3)N²], tied by an exact identity to
  the carrier class component C′ that no record computes.
- **Blocked on exactly what**: (i) any teeth beyond ℚ would require the
  actual G8-invariant Néron–Severi lattice of C8×C8 — in particular the
  endomorphism structure of the A₂ factor of Jac(C8), which is not in
  the records; but (ii) even with it, a negative-definite lattice of
  rank ≥ 4 represents values with gaps O(√value), so lattice
  integrality cannot exclude all large N; and (iii) the remaining
  condition would be effectivity of the specific class [C] with the
  ray's contact data — which is the original existence question, not a
  class question.
- **Failure mode (one sentence)**: δ(Z̄) is legitimately quadratic for
  preimage components (F70's saturated class is the counterexample to
  the premise), so the adjunction inequality is satisfiable with any
  correlation part from 0 up to ~(5/3)N², and the construction pins
  [Z̄] = q^*[C̄] only modulo the unrecorded class component C′ — the
  cancellation the seed hoped to forbid is neither forced nor forbidden.

Do not retry in this form. (The identity Q = −(n₁−n₂)²/2 − 8C′² and the
character/Gram data of §2 are recorded here for reuse by other seeds.)
