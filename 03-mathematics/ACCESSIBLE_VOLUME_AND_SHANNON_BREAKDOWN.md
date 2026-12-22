# Accessible Volume, the Sorted-Knot Layer-Cake Functional, and Runtime Shannon Entropy Breakdown

Accessible Volume $A_\tau(p)$ counts how many discrete candidates exceed a strict probability floor $\tau$ prior to token sampling or action selection. Formulated by Nicholas Michael Kloster on March 6, 2026 (following initial pre-selection breadth observations on March 4, 2026), $A_\tau(p)$ separates pre-selection distributional geometry from post-selection decoding and generates classical and polynomial concentration functionals through a single exact Layer-Cake integral.

---

## 1. Accessible Volume $A_\tau(p)$: Definition, Variants, and Edge Conditions

Every finite categorical forecast lives on the probability simplex $\Delta^{N-1} = \{p \in [0, 1]^N : \sum_{i=1}^N p_i = 1\}$ over a finite candidate set $X = \{x_1, \dots, x_N\}$ (for example, $N = 151{,}936$ subword tokens in Qwen2.5 and Qwen4, or $N = 250{,}002$ in XLM-RoBERTa).

### 1.1 Primary Superlevel-Set Functional (`EQ-01`)

For threshold $\tau \in [0, 1]$, the Accessible Volume is the strict superlevel-set cardinality:

$$
A_\tau(p) = \bigl|\{x \in X : p(x) > \tau\}\bigr| = \sum_{i=1}^N \mathbf{1}[p_i > \tau].
$$

**Plain-English Interpretation.** Before a decoder samples or greedily emits one token, $A_\tau(p)$ answers a direct question: *how many alternatives still carry probability strictly greater than $\tau$?* Two forecasts with identical top-1 winners can have completely different accessible volumes: $(0.52, 0.46, 0.02)$ yields $A_{0.05}(p) = 2$ (an active two-way fork), whereas $(0.52, 0.01, \dots, 0.01)$ yields $A_{0.05}(p) = 1$ (a settled winner above sub-threshold tail dust).

### 1.2 Sharp Markov Pigeonhole Envelope and Strict Boundary Behavior (`EQ-02`)

Because probabilities on $\Delta^{N-1}$ sum to $1$ and the inequality $p_i > \tau$ is strict, $A_\tau(p)$ obeys a dimension-free upper bound for every $\tau \in (0, 1]$:

$$
A_\tau(p) \le \min\!\left(N,\; \left\lceil \frac{1}{\tau} \right\rceil - 1\right).
$$

*Proof.* Suppose $m = A_\tau(p)$ coordinates satisfy $p_i > \tau$. Summing over those $m$ active coordinates gives $1 = \sum_{i=1}^N p_i \ge \sum_{i : p_i > \tau} p_i > m\tau$, so $m < 1/\tau$. Because $m$ is an integer, the largest integer strictly less than $1/\tau$ is $\lceil 1/\tau \rceil - 1$. Equality is attained whenever $N \ge \lceil 1/\tau \rceil$: setting $m = \lceil 1/\tau \rceil - 1$ coordinates to $\tau + \frac{1 - m\tau}{2m} > \tau$ and placing the remaining mass $1 - m\tau - \frac{1 - m\tau}{2} = \frac{1 - m\tau}{2} > 0$ (or distributing across residual slots $\le \tau$) realizes $A_\tau(p) = \lceil 1/\tau \rceil - 1$. $\square$

| Edge / Boundary Case | Mathematical Value | Behavioral Meaning |
|:---|:---|:---|
| $\tau = 0$ | $A_0(p) = \|\{i : p_i > 0\}\| = \|p\|_0$ | Exact positive support size (`support_size`). |
| $\tau \ge \max_i p_i$ (including $\tau = 1$) | $A_\tau(p) = 0$ | Abstention boundary: zero candidates clear the craft or risk floor (`ABSTAIN_AND_WIDEN`). |
| Exact tie $p_i = \tau$ (e.g., uniform $p_i = 1/k$ at $\tau = 1/k$) | $\mathbf{1}[1/k > 1/k] = 0 \implies A_{1/k}(u_k) = 0$ | Strict `>` prevents boundary rounding jitter and guarantees right-continuous c\`adl\`ag step paths $\tau \mapsto A_\tau(p)$. |
| $\tau = 0.02$ | $A_{0.02}(p) \le 49$ | Semantic breadth ruler across $N \in [30,\, 250{,}002]$. |
| $\tau = 0.05$ | $A_{0.05}(p) \le 19$ | Default error-detection and FTT gist ruler. |
| $\tau = 0.16$ | $A_{0.16}(p) \le 6$ | Top-$K=16$ exact white-box anchor ruler ($p_{17} \le 1/17 < 0.16$). |

### 1.3 Normalized, Complement, Adaptive, and Momentum Forms

Four companion forms standardize cross-vocabulary comparisons and temporal tracking (`kloster_calculus.py:114-191`, `zoe_equation_core.py:293-336`):

1. **Normalized Accessible Volume:** $\tilde{A}_\tau(p) = \frac{A_\tau(p)}{N} \in [0, 1]$, measuring the active fraction of the vocabulary.
2. **Inaccessible Complement:** $A_\tau^c(p) = N - A_\tau(p) = \sum_{i=1}^N \mathbf{1}[p_i \le \tau]$, counting pruned candidates.
3. **Peak-Relative Adaptive Accessible Volume:**
   $$
   A_{\alpha, \beta}(p) = \sum_{i=1}^N \mathbf{1}\!\left[p_i > \max\!\bigl(\beta,\; \alpha \max_j p_j\bigr)\right], \qquad \alpha \in (0, 1),\; \beta \in [0, 1],
   $$
   combining an absolute noise floor $\beta$ with a relative ratio $\alpha p_{\max}$ against the leading mode.
4. **Stepwise Momentum and Five Semantic Regimes:** Across autoregressive step $t$, $M_\tau(t) = A_\tau(p_t) - A_\tau(p_{t-1})$ measures expansion ($M_\tau > 0$) or crystallization ($M_\tau < 0$). At $\tau = 0.02$, Zoe classifies $A_{0.02}(p)$ into five operational regimes:
   - $A_{0.02}(p) = 0$: `word_salad` (complete dispersion; no token exceeds $2\%$),
   - $A_{0.02}(p) = 1$: `cliche` (deterministic single-path lock-in),
   - $A_{0.02}(p) = 2$: `focused_duality` (binary syntactic or semantic fork),
   - $3 \le A_{0.02}(p) \le 15$: `polysemy` (structured multi-branch optionality),
   - $A_{0.02}(p) > 15$: `diffuse_field` (broad uncollapsed continuation field, capped at $49$).

---

## 2. Master Layer-Cake Generating Functional $\mathcal{K}_\phi(p)$ and Exact Sorted-Knot Quadrature

A single threshold $\tau$ inspects one horizontal cross-section of $p$. Integrating $A_\tau(p)$ against a differentiable weight derivative $\phi'(\tau)$ recovers every symmetric additive concentration functional on $\Delta^{N-1}$ without approximation error.

### 2.1 Theorem (`EQ-06` / `THM-11` / `THM-12`: Layer-Cake & Sorted-Knot Identity)

Let $\phi : [0, 1] \to \mathbb{R}$ be absolutely continuous on $[\varepsilon, 1]$ for every $\varepsilon > 0$ with $\lim_{u \to 0^+} \phi(u) = \phi(0) = 0$, and let $p_{(1)} \ge p_{(2)} \ge \dots \ge p_{(N)} \ge p_{(N+1)} := 0$ denote the descending order statistics of $p \in \Delta^{N-1}$. Whenever $\phi' \cdot A_\tau(p) \in L^1([0, 1])$,

$$
\mathcal{K}_\phi(p)
:= \int_0^1 \phi'(\tau)\,A_\tau(p)\,d\tau
= \sum_{i=1}^N \phi(p_i)
= \sum_{j=1}^N j\,\bigl[\phi(p_{(j)}) - \phi(p_{(j+1)})\bigr].
$$

*Proof.* By Tonelli-Fubini interchange on the finite sum $A_\tau(p) = \sum_{i=1}^N \mathbf{1}[\tau < p_i]$:

$$
\int_0^1 \phi'(\tau)\sum_{i=1}^N \mathbf{1}[\tau < p_i]\,d\tau
= \sum_{i=1}^N \int_0^{p_i} \phi'(\tau)\,d\tau
= \sum_{i=1}^N \bigl(\phi(p_i) - \phi(0)\bigr)
= \sum_{i=1}^N \phi(p_i).
$$

Equivalently, partitioning $[0, 1]$ at the sorted knots $0 = p_{(N+1)} \le p_{(N)} \le \dots \le p_{(1)} \le 1$, $A_\tau(p)$ takes the constant integer value $j$ on every non-empty sub-interval $[p_{(j+1)}, p_{(j)})$ and $0$ on $[p_{(1)}, 1]$. Therefore:

$$
\int_0^1 \phi'(\tau)\,A_\tau(p)\,d\tau
= \sum_{j=1}^N j \int_{p_{(j+1)}}^{p_{(j)}} \phi'(\tau)\,d\tau
= \sum_{j=1}^N j\,\bigl[\phi(p_{(j)}) - \phi(p_{(j+1)})\bigr],
$$

which telescopes identically via Abel summation by parts to $\sum_{j=1}^N \phi(p_{(j)}) = \sum_{i=1}^N \phi(p_i)$ (`residual == 0` in `verify_all_zoe_math.py`, `P1-KERNEL-*` and `THM-12`). Across 16 saved HuggingFace model distributions ($N \in [30,\, 250{,}002]$), floating-point agreement between sorted-knot quadrature and direct evaluation holds within `1.22e-15`, whereas uniform Riemann grids on $[0, 1]$ suffer $O(\Delta\tau)$ step-crossing discretization error. $\square$

### 2.2 Six Canonical Kernel Specializations

| Ruler $\phi(u)$ ($\phi(0)=0$) | Threshold Weight $\phi'(\tau)$ | Generated Functional $\mathcal{K}_\phi(p)$ | Tail Behavior as $\tau \to 0^+$ |
|:---|:---|:---|:---|
| $\phi(u) = u$ | $\phi'(\tau) = 1$ | $\int_0^1 A_\tau(p)\,d\tau = \sum_i p_i = 1$ (Simplex conservation) | Constant $1$ |
| $\phi(u) = -u \ln u$ | $\phi'(\tau) = -(1 + \ln \tau)$ | $H(p) = -\sum_i p_i \ln p_i$ (Shannon entropy, nats) | **Divergent pole** $+\infty$ for $\tau < e^{-1}$ |
| $\phi(u) = u^2$ | $\phi'(\tau) = 2\tau$ | $M_2(p) = \sum_i p_i^2$ (Collision / Brier / Onicescu purity) | Vanishes linearly $O(\tau)$ |
| $\phi(u) = u^4$ | $\phi'(\tau) = 4\tau^3$ | $M_4(p) = \sum_i p_i^4 \implies \Phi_4(p) = M_4(p)^{1/4} = \|p\|_4$ | Vanishes cubically $O(\tau^3)$ |
| $\phi(u) = \sqrt{u}$ | $\phi'(\tau) = \frac{1}{2\sqrt{\tau}}$ | $M_{1/2}(p) = \sum_i \sqrt{p_i} = \sqrt{N}\cos\!\bigl(\tfrac{1}{2}d_{\mathrm{FR}}(p, u_N)\bigr)$ | Integrable $L^1$ singularity $\tau^{-1/2}$ |
| $\phi(u) = (u - \tau_0)_+$ | $\phi'(\tau) = \mathbf{1}[\tau > \tau_0]$ | $S_K(p; \tau_0) = \int_{\tau_0}^1 A_\tau(p)\,d\tau = \sum_i (p_i - \tau_0)_+$ | Exact zero on $[0, \tau_0]$ |

---

## 3. Proof of Runtime Shannon Entropy Breakdown on $50\text{k}$--$250\text{k}$ Subword Vocabularies

Shannon entropy $H(p) = -\sum_{i=1}^N p_i \ln p_i$ is exact and optimal for asymptotic source coding over stationary memoryless channels. Used as a **single-step runtime confidence or stop/escalate gate** over large neural subword vocabularies ($N \in [50{,}000,\, 250{,}002]$), however, Shannon entropy exhibits unbounded sensitivity to sub-threshold softmax tail dust.

### 3.1 The $\tau \to 0^+$ Logarithmic Pole

In the Layer-Cake representation,

$$
H(p) = \int_0^1 \bigl(-(1 + \ln \tau)\bigr)\,A_\tau(p)\,d\tau.
$$

The Shannon threshold kernel $w_{\mathrm{Shannon}}(\tau) = -(1 + \ln\tau)$ changes sign at $\tau = e^{-1} \approx 0.3679$ and diverges:

$$
\lim_{\tau \to 0^+} \bigl(-(1 + \ln \tau)\bigr) = +\infty.
$$

Every dense `float32` softmax vector assigns strictly positive microscopic mass $p_i \in [10^{-9}, 10^{-5}]$ across tens of thousands of syntactically irrelevant vocabulary entries (`A_\tau(p) \approx N` for $\tau \sim 10^{-7}$), multiplying the largest weight in the Shannon integral against the least meaningful tokens.

### 3.2 Closed-Form Rank-Inversion Theorem (`4.26x` at $N=100{,}001$, `4.39x` at $N=151{,}936$)

**Theorem (Subword Tail-Dust Rank Inversion).** Fix an integer $m \ge 2$ and compare two forecasts on $\Delta^{N-1}$ ($N > m$):
1. **Unresolved $m$-way dead tie:** $\mathbf{q}^{(m)} = (\underbrace{1/m, \dots, 1/m}_{m}, 0, \dots, 0)$, which has $m$ tied winners ($A_{0.16}(\mathbf{q}^{(3)}) = 3$) and fixed entropy $H(\mathbf{q}^{(m)}) = \ln m$.
2. **Decisive single leader with uniform softmax dust:** $\mathbf{p}^{(N)} = \bigl(p_1,\, \frac{1-p_1}{N-1}, \dots, \frac{1-p_1}{N-1}\bigr)$ with $p_1 \in (1/m, 1)$, which has one dominant winner ($A_{0.16}(\mathbf{p}^{(N)}) = 1$ for $N \ge 4$, $p_1 = 0.65$).

*Proof.* Direct evaluation gives the exact closed-form identity (`P2-SHANNON-TAIL-DIVERGENCE`, `residual == 0`):

$$
H(\mathbf{p}^{(N)})
= -p_1 \ln p_1 - (N - 1)\frac{1 - p_1}{N - 1}\ln\!\left(\frac{1 - p_1}{N - 1}\right)
= h_2(p_1) + (1 - p_1)\ln(N - 1),
$$

where $h_2(p_1) = -p_1 \ln p_1 - (1 - p_1)\ln(1 - p_1)$. Because $1 - p_1 > 0$, $\lim_{N \to \infty} H(\mathbf{p}^{(N)}) = +\infty$. In particular, $H(\mathbf{p}^{(N)}) > H(\mathbf{q}^{(m)}) = \ln m$ whenever

$$
N > N_{\mathrm{crit}}(p_1, m) := 1 + m^{\frac{1}{1 - p_1}} \exp\!\left(-\frac{h_2(p_1)}{1 - p_1}\right).
$$

Evaluating at $p_1 = 0.65$ and $m = 3$ ($H(\mathbf{q}^{(3)}) = \ln 3 = 1.0986122887\text{ nats}$, $h_2(0.65) = 0.6474466390\text{ nats}$):
- **Inversion onset:** $N_{\mathrm{crit}}(0.65, 3) = 4.6293$, so Shannon entropy already ranks the $65\%$ clear winner as **more uncertain** than a $33.3\% / 33.3\% / 33.3\%$ three-way tie for every $N \ge 5$.
- **$N = 100{,}001$ ($100\text{k}$ BPE scale):** $H(\mathbf{p}^{(100{,}001)}) = 4.676973\text{ nats} = \mathbf{4.2572\times}$ (`4.26x`) higher entropy than the 3-way tie $\ln 3$.
- **$N = 151{,}936$ (Qwen2.5 / Qwen4 tokenizer):** $H(\mathbf{p}^{(151{,}936)}) = 4.823397\text{ nats} = \mathbf{4.3904\times}$ (`4.39x`) higher entropy than $\ln 3$.
- **$N = 250{,}002$ (XLM-RoBERTa multilingual tokenizer):** $H(\mathbf{p}^{(250{,}002)}) = 4.997761\text{ nats} = \mathbf{4.5492\times}$ (`4.55x`) higher entropy than $\ln 3$. $\square$

---

## 4. Zero-`log` 1-Lipschitz Quartic Sharpness $\Phi_4(p) = M_4(p)^{1/4} = \|p\|_4$

Replacing $\phi(u) = -u\ln u$ with the quartic monomial $\phi_4(u) = u^4$ (`phi_4'(tau) = 4\tau^3`) eliminates both transcendental `log()` calls and tail-dust rank inversion.

### 4.1 $O(N^{-3})$ Tail-Dust Suppression and Global 1-Lipschitz Stability

1. **Cubic Tail Annihilation (`P2-PHI4-O-N-MINUS-3`, `residual == 0`):** On the uniform-dust witness $\mathbf{p}^{(N)}$,
   $$
   M_4(\mathbf{p}^{(N)}) = p_1^4 + (N - 1)\left(\frac{1 - p_1}{N - 1}\right)^4 = p_1^4 + \frac{(1 - p_1)^4}{(N - 1)^3} = p_1^4 + O(N^{-3}).
   $$
   At $p_1 = 0.65$, the tail contribution $(0.35)^4 / (N - 1)^3$ equals $1.5006 \times 10^{-17}$ at $N = 100{,}001$ and $4.2775 \times 10^{-18}$ at $N = 151{,}936$ (below `float64` machine epsilon relative to $p_1^4 = 0.17850625$). Thus $\Phi_4(\mathbf{p}^{(N)}) = 0.650000$ remains strictly sharper than $\Phi_4(\mathbf{q}^{(3)}) = 3^{-3/4} \approx 0.438691$ across every vocabulary size $N \ge 4$.
2. **Global 1-Lipschitz Continuity (`P2-PHI4-1-LIPSCHITZ`):** Because $\Phi_4(p) = \|p\|_4$ is the Minkowski $\ell_4$ norm on $\mathbb{R}^N$ and $\|v\|_4 \le \|v\|_1$ for every $v \in \mathbb{R}^N$, the reverse triangle inequality guarantees dimension-independent stability:
   $$
   \bigl|\Phi_4(p) - \Phi_4(q)\bigr| = \bigl|\|p\|_4 - \|q\|_4\bigr| \le \|p - q\|_4 \le \|p - q\|_1 \qquad \forall p, q \in \Delta^{N-1}.
   $$
   By contrast, Shannon entropy has unbounded Lipschitz modulus $|\nabla H(p)|_\infty = \infty$ near the boundary of $\Delta^{N-1}$.
3. **$O(N)$ Arithmetic Cost:** Computing $M_4(p) = \sum_{i=1}^N (p_i^2)^2$ requires only two floating-point multiplications and one addition per coordinate (`0` transcendental `log()` instructions per token, only one final scalar `pow(..., 0.25)`).

| Vocabulary Size $N$ | $H(\mathbf{p}^{(N)})$ ($p_1=0.65$, nats) | $H(\mathbf{q}^{(3)}) = \ln 3$ | Shannon Inversion Ratio | Quartic Tail Residual $(1-p_1)^4/(N-1)^3$ | $\Phi_4(\mathbf{p}^{(N)})$ vs. $\Phi_4(\mathbf{q}^{(3)})$ |
|:---|---:|---:|---:|---:|:---|
| $5$ (Inversion threshold) | $1.132650$ | $1.098612$ | $1.0310\times$ (Inverted) | $2.3447 \times 10^{-4}$ | $0.6502 > 0.4387$ (Ordered) |
| $50{,}257$ (GPT-2) | $4.442670$ | $1.098612$ | $4.0439\times$ (Inverted) | $1.1825 \times 10^{-16}$ | $0.6500 > 0.4387$ (Ordered) |
| $100{,}001$ ($100\text{k}$ BPE) | $4.676973$ | $1.098612$ | **$4.2572\times$ (`4.26x`)** | $1.5006 \times 10^{-17}$ | $0.6500 > 0.4387$ (Ordered) |
| $151{,}936$ (Qwen2.5 / Qwen4) | $4.823397$ | $1.098612$ | **$4.3904\times$ (`4.39x`)** | $4.2775 \times 10^{-18}$ | $0.6500 > 0.4387$ (Ordered) |
| $250{,}002$ (XLM-RoBERTa) | $4.997761$ | $1.098612$ | **$4.5492\times$ (`4.55x`)** | $9.6038 \times 10^{-19}$ | $0.6500 > 0.4387$ (Ordered) |

### 4.2 Empirical Calibration and Honest Scope Boundaries (`142,456+` Observations)

Empirical evaluation across real transformer and attention workloads confirms where polynomial sharpness and fixed-cutoff $A_\tau(p)$ beat Shannon entropy and where Shannon retains strength:
- **Dorothy 256-Patch Spatial Attention ($N = 256$, $320$ trials):** $\Phi_4(p) = M_4^{1/4}$ reaches Error AUROC **`0.9338`** vs. Shannon `0.8732`, while fixed $A_{0.05}$ collapses to `0.5000` because $1/256 \approx 0.0039 \ll 0.05$.
- **Live `Qwen2.5-0.5B-Instruct` ($N = 151{,}936$, $60$ factual/trap prompts):** $M_2^{1/2}$ (`0.8382`) and $\Phi_4$ (`0.8303`) outperform full-vocabulary Shannon entropy (`0.8145`) on Error AUROC, and raw $A_{0.05}(p)$ cuts selective risk at $50\%$ coverage from `56.7%` baseline error down to **`30.0%`**.
- **BioBERT Held-Out Split ($N = 28{,}996$, $40$ held-out cases from $120$-case biomedical masked-token suite):** Fixed $A_{0.05}(p)$ transfers better than the 54-grid adaptive $A_{\alpha,\beta}$ rule and Shannon entropy on the 40-case held-out split (AUROC **`0.7737`** vs. `0.7008` adaptive and `0.6956` Shannon; AUPRC **`0.7978`** vs. `0.6599`).
- **Preserved Counterexamples (Honest Comparison):** Across the pooled All-120 BioBERT set, Shannon entropy retains a small overall AUROC lead (`0.7839` vs. `0.7694` for $M_2^{1/2}$ and `0.7650` for $\Phi_4$) because $N = 28{,}996$ WordPiece subwords carry informative mid-tail variation when evaluated post-hoc across full distributions. Likewise, unaligned cross-sample Jensen-Shannon comparison on HELEN yields `AUROC = 0.40870` (preserved negative control demonstrating that unaligned spatial comparison fails without Procrustes landmark registration).

---

## 5. Exact Source Crosswalk and Verification

| Mathematical Object | Source Implementation Path | Verification Check |
|:---|:---|:---|
| $A_\tau(p)$, $\tilde{A}_\tau(p)$, $A_\tau^c(p)$, $A_{\alpha,\beta}(p)$, $M_\tau(t)$, `markov_upper_bound` | `/home/cowboy/research/Zoe/components/Zoe-Autonomy/src/zoe_autonomy/kloster_calculus.py` (`lines 114-191`) | `P1-MARKOV-CAP` (`verify_all_zoe_math.py`) |
| 5-way runtime $A_\tau$ & $\mathcal{K}_\phi$ engine | `/home/cowboy/research/Zoe/desktop/zoe_equation_core.py` (`lines 293-392`) | `P1-KERNEL-*` (`residual == 0`) |
| Exact sorted-knot quadrature $Q_{\mathrm{knot}}(\Phi; p)$ & $\Phi_4(p)$ | `/home/cowboy/research/Zoe/components/Zoe-Autonomy/src/zoe_autonomy/kloster_calculus.py` (`lines 736-782`) | `THM-12`, `P2-PHI4-*` (`residual == 0`) |
| Plain-English derivations & worked numerical examples | `/home/cowboy/research/Zoe/docs/KLOSTER-EQUATION-EXPLAINED.md`, `/home/cowboy/research/Zoe/docs/METACOGNITION.md` | `python3 03-mathematics/proofs/verify_all_zoe_math.py` |

### Constitutional & Epistemic Invariants

All Accessible Volume and Layer-Cake functionals are pre-selection distributional measurements subject to Zoe's four-stage epistemic firewall and ten constitutional flags:
- `measurement != evidence != belief update != action`
- `advisory_only=True`, `clinical_action_authorized=False`, `medical_device_cleared=False`, `neural_implant_interface_cleared=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`.
