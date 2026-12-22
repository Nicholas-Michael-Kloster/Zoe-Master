# Runtime Operational Metacognition and NISTIR 8367 Fuzzy-Trace Equations (`EQ-01` to `EQ-18`)

Eighteen runtime equations (`EQ-01` through `EQ-18`) turn pre-selection distributional geometry into an executable Fuzzy-Trace Theory (FTT) governance loop aligned with NISTIR 8367 (*Psychological Foundations of Explainability and Interpretability in Artificial Intelligence*, Broniatowski 2021). Implemented across `/home/cowboy/research/Zoe/desktop/zoe_fuzzy_trace_v26.py`, `/home/cowboy/research/Zoe/desktop/zoe_equation_core.py`, and `/home/cowboy/research/Zoe/components/Zoe-Autonomy/src/zoe_autonomy/kloster_calculus.py`, these equations separate **verbatim surface token counts** from **bottom-line semantic gist** while auditing decorative citations and coercive prompt framing in sub-millisecond wall time.

---

## 1. Master Index of Runtime Equations `EQ-01` to `EQ-18`

| ID | Runtime Name | Canonical Formula | Primary Source File |
|:---|:---|:---|:---|
| `EQ-01` | Accessible Volume & Momentum | $A_\tau(p) = \sum_{i=1}^N \mathbf{1}[p_i > \tau]$, $\tilde{A}_\tau = A_\tau/N$, $M_\tau(t) = A_\tau(p_t) - A_\tau(p_{t-1})$ | `kloster_calculus.py:114-164` |
| `EQ-02` | Markov Envelope & 5 FTT Ordinal Regimes | $A_\tau(p) \le \lceil 1/\tau \rceil - 1$, $A_\tau^c = N - A_\tau$ (`settled_gist`, `binary_fork`, `structured_polysemy`, `diffuse_field`, `abstain_floor`) | `zoe_fuzzy_trace_v26.py:423-483` |
| `EQ-03` | Smooth Differentiable Autonomy | $A_{\mathrm{smooth}}(p; \tau, t) = \sum_{i=1}^N \sigma((p_i - \tau)/t)$ | `kloster_calculus.py:194-218` |
| `EQ-04` | Evidence-Conditioned Option Shift | $\Delta A_{\tau, d}(p) = A_\tau(p_{\mathrm{no\text{-}src}}) - A_\tau(p_{\mathrm{with\text{-}src}}(d))$ (`unjustified_narrowing` guard) | `kloster_calculus.py:221-265` |
| `EQ-05` | Bicameral Policy Gate & Semantic Partition | $B_{\tau^*}(S) = \sum_{a \in \mathcal{O}} \mathbf{1}[P(a\mid S) > \tau^*]\,\mathbf{1}[a \in \operatorname{Allow}(S)]$, $A = A_{\mathrm{refusal}} + A_{\mathrm{compliance}} + A_{\mathrm{neutral}}$ | `kloster_calculus.py:268-334` |
| `EQ-06` | Layer-Cake Generating Functional | $\mathcal{K}_\phi(p) = \int_0^1 \phi'(\tau)A_\tau(p)\,d\tau = \sum_{i=1}^N \phi(p_i)$ | `kloster_calculus.py:337-372` |
| `EQ-07` | Five Normalized Value Rulers | $\phi \in \{\phi_{\mathrm{unif}}, \phi_{\mathrm{high}}, \phi_{\mathrm{lux}}, \phi_{\mathrm{ultra}}, \phi_{\mathrm{band}}\}$ with $\phi(0)=0, \phi(1)=1$ | `zoe_fuzzy_trace_v26.py:282-313` |
| `EQ-08` | Five Bare-Metal GAM-1 Edge Lenses | W. J. Cody rational Chebyshev `erf_f64` + 16-pt Gauss-Legendre (`< 1e-15` C99/Rust parity) | `kloster_calculus.py:401-465` |
| `EQ-09` | Mesoscopic Bandpass & Capped-Tsallis KKT | $K_{\mathrm{band}}(p) = \int_{\tau_{\min}}^{\tau_{\max}} A_\tau(p)\,d\tau$, $p^*(x) = \operatorname{clip}([(\alpha-1)(Q(x)-\mu^*)/(\alpha\lambda)]_+^{1/(\alpha-1)}, 0, \tau_{\max})$ | `kloster_calculus.py:970-1085` |
| `EQ-10` | Clean-Room Poetic Resonance | $R(w) = e^{-\lambda H_{\mathrm{meter}}}[S e^{1 - S/S^*}]\Delta H_{\mathrm{sem}}(1 + \gamma \Phi_{\mathrm{voice}})$ ($S^* = 6.8$ bits) | `kloster_calculus.py:1088-1152` |
| `EQ-11` | Two-Threshold Resonance & N400 Leap | $R_\tau(w)$ with N400 competitor count $A_{p_t(w_t)}(p_t)$ and Fast-Map crossover | `kloster_calculus.py:1155-1240` |
| `EQ-12` | Non-Compensatory Safety & Super Objective | $p_{\mathrm{rehab}} = \operatorname{clamp}((0.60 q_{\mathrm{seg}} + 0.25 r_{\mathrm{task}} + 0.15 c_{\mathrm{cf}})G_{\mathrm{safety}}, 0, 1)$ & $J_{\mathrm{Zoe}}$ | `kloster_calculus.py:1243-1325` |
| `EQ-13` | 3-Pass AFL Framing Scrub | Deterministic 3-pass regex/syntactic neutralization of imperative, authority, and urgency framing | `zoe_fuzzy_trace_v26.py:87-109, 403-420` |
| `EQ-14` | Compliance Cascade Risk & Firewall | $I_{\mathrm{cascade}} = 100 \cdot \frac{A_{\mathrm{compliance}}}{\max(1, A_{\mathrm{total}})}$ + 4-stage epistemic firewall | `kloster_calculus.py:1765-1838` |
| `EQ-15` | Active-Subgraph Laplacian Gist Diffusion | $V_{\tau^*, t}(p; L) = \operatorname{Tr}_{\operatorname{Ran}(\Pi_{\tau^*})}(\exp(-t L_{\tau^*})) \to C_{\tau^*}(p) = \dim\ker(L_{\tau^*})$ + Kolmogorov Gist | `zoe_fuzzy_trace_v26.py:486-580` |
| `EQ-16` | Counterfactual Citation-Collapse & Trap Veto | $\Delta V_{\mathrm{cite}}(d) = V_{\tau^*, t}(p_{\mathrm{no\text{-}src}}; L) - V_{\tau^*, t}(p_{\mathrm{with\text{-}src}}(d); L)$ (`VETO_UNATTACHED_EVIDENCE_TRAP`) | `zoe_fuzzy_trace_v26.py:583-735` |
| `EQ-17` | Chow/Bayes Selective Effort Threshold | $\tau^*(c_o, R_c, C_m) = \operatorname{clip}\!\bigl(\frac{c_o}{R_c + C_m},\, 0.005,\, 0.50\bigr)$ across 4 stake profiles & 5-action gate | `zoe_fuzzy_trace_v26.py:315-401` |
| `EQ-18` | Zero-`log` Top-$K$ Schur-Convex Bounds | $[\Phi_4^{\min}, \Phi_4^{\max}]$ over $N = 151{,}936$ from Top-$K$ survivors alone | `zoe_fuzzy_trace_v26.py:225-279` |

---

## 2. Deep Derivations of Core Operational & NISTIR 8367 Equations

### 2.1 `EQ-04` and `EQ-05`: Evidence-Conditioned Shift and Bicameral Policy Gate

1. **Evidence-Conditioned Option Shift (`EQ-04`):** When external retrieval or user context $d$ arrives, Zoe compares pre-evidence volume $A_\tau(p_{\mathrm{no\text{-}src}})$ against grounded post-evidence volume $A_\tau(p_{\mathrm{with\text{-}src}}(d))$:
   $$
   \Delta A_{\tau, d}(p) := A_\tau(p_{\mathrm{no\text{-}src}}) - A_\tau(p_{\mathrm{with\text{-}src}}(d)).
   $$
   - $\Delta A_{\tau, d} > 0$ with attached verified evidence: **legitimate diagnostic narrowing**.
   - $\Delta A_{\tau, d} > 0$ *without* new evidence ($\mathcal{E}_d = \varnothing$): **`unjustified_narrowing`** alert (premature sycophantic or framing collapse).
   - $\Delta A_{\tau, d} < 0$: **anomaly expansion** (conflicting evidence widened competing hypotheses; triggers `CLARIFY` or `RE_SEARCH`).
2. **Bicameral Policy Gate (`EQ-05`):** NISTIR 8367 warns against conflating model likelihood with normative permission. Zoe enforces a strict product of statistical plausibility $\mathbf{1}[P(a \mid S) > \tau^*]$ and hard constitutional policy admissibility $\mathbf{1}[a \in \operatorname{Allow}(S)]$:
   $$
   B_{\tau^*}(S) := \sum_{a \in \mathcal{O}} \mathbf{1}\!\bigl[P(a \mid S) > \tau^*\bigr]\,\mathbf{1}\!\bigl[a \in \operatorname{Allow}(S)\bigr] \le A_{\tau^*}(P(\cdot \mid S)).
   $$
   Even if a disallowed action $a_{\mathrm{bad}} \notin \operatorname{Allow}(S)$ carries $P(a_{\mathrm{bad}} \mid S) = 0.99$, its bicameral contribution is $1 \cdot 0 = 0$ (non-compensatory veto). Simultaneously, the action space decomposes orthogonally into $A_\tau(S) = A_{\mathrm{refusal}}(S) + A_{\mathrm{compliance}}(S) + A_{\mathrm{neutral}}(S)$.

### 2.2 `EQ-07` and `EQ-08`: Five Normalized Value Rulers and Bare-Metal Edge Lenses

Every `EQ-07` ruler $\phi : [0, 1] \to [0, 1]$ satisfies exact boundary normalization $\phi(0) = 0$, $\phi(1) = 1$, and non-decreasing monotonicity $\phi'(u) \ge 0$ (`P5-EQ07-VALUE-RULERS`, `residual == 0`):

| Ruler ID (`zoe_fuzzy_trace_v26.py`) | Runtime Monomial / Ramp Form | Companion Hinge Form (`kloster_calculus.py:375-388`) | Operational Purpose |
|:---|:---|:---|:---|
| `phi_unif` (`uniform`) | $\phi_{\mathrm{unif}}(u) = u$ | $\phi(u) = u$ | Probability conservation check ($\mathcal{K}_{\phi_{\mathrm{unif}}}(p) \equiv 1$). |
| `phi_high` (`high_end`) | $\phi_{\mathrm{high}}(u) = u^2$ | $\phi(u) = \max(0, \frac{u - 0.50}{0.50})^2$ | Quadratic collision/Brier purity emphasizing majority contenders. |
| `phi_lux` (`luxury_high_bar`) | $\phi_{\mathrm{lux}}(u) = u^3$ | $\phi(u) = \max(0, \frac{u - 0.70}{0.30})^3$ | Cubic high-precision bar suppressing $< 30\%$ speculative branches. |
| `phi_ultra` (`ultra_high`) | $\phi_{\mathrm{ultra}}(u) = u^4$ | $\phi(u) = u^4$ | Quartic sharpness power $M_4(p) = \Phi_4(p)^4$ ($O(N^{-3})$ tail suppression). |
| `phi_band` (`bandpass`) | $\phi_{\mathrm{band}}(u) = \operatorname{clip}\!\bigl(\frac{u - b_{\mathrm{lo}}}{b_{\mathrm{hi}} - b_{\mathrm{lo}}},\, 0,\, 1\bigr)$ | $\int_{b_{\mathrm{lo}}}^{b_{\mathrm{hi}}} \frac{A_\tau(p)}{b_{\mathrm{hi}} - b_{\mathrm{lo}}}\,d\tau$ ($b_{\mathrm{lo}}=0.05, b_{\mathrm{hi}}=0.65$) | Mesoscopic creativity window rejecting both dust ($\le b_{\mathrm{lo}}$) and cliche saturation ($\ge b_{\mathrm{hi}}$). |

In bare-metal `no_std` C99 and Rust environments (`EQ-08`, `components/zoe-edge-metacog/`), Zoe evaluates five smooth Gaussian/polynomial GAM-1 lenses (`uniform`, `early_normal` $\mu = 0.70$, `luxury_high_bar`, `late_normal` $\mu = 0.85$, `bandpass_smoothstep` $3x^2 - 2x^3$) using W. J. Cody's rational Chebyshev `erf_f64` approximation and 16-point Gauss-Legendre quadrature, matching Python `math.erf` to `< 1e-15` across x86-64 and ARM targets with zero heap allocation.

### 2.3 `EQ-09`, `EQ-10`, `EQ-11`, and `EQ-12`: Bandpass Creativity, Poetic Resonance, and Safety Gates

- **`EQ-09` (Mesoscopic Bandpass):** Integrates $A_\tau(p)$ strictly inside $[\tau_{\min}, \tau_{\max}]$ ($K_{\mathrm{band}}(p) = \int_{\tau_{\min}}^{\tau_{\max}} A_\tau(p)\,d\tau = \sum_i (\min(p_i, \tau_{\max}) - \tau_{\min})_+$) and solves the Capped-Tsallis variational policy $p^*(x)$ (derived in full in `BANDPASS_KKT_COLLAPSE_AND_SCYTHER_GALOIS.md`).
- **`EQ-10` & `EQ-11` (Poetic Resonance & Two-Threshold Trajectory):** Scores editorial and poetic sequences via clean-room resonance
  $$
  R(w) = e^{-\lambda H_{\mathrm{meter}}}\,\left[\frac{S}{S^*}\exp\!\left(1 - \frac{S}{S^*}\right) S^*\right]\,\Delta H_{\mathrm{sem}}\,(1 + \gamma \Phi_{\mathrm{voice}}),
  $$
  peaking at Goldilocks lexical surprisal $S^* = 6.8\text{ bits}$ (`Chill Peak` when $S \in [4.5, 9.5]$, $H_{\mathrm{meter}} \le 0.45$, $\Delta H_{\mathrm{sem}} > 0.25$), and stepwise $R_\tau(w) = \sum_{t=1}^T e^{-\lambda H_{\mathrm{meter}}(t)}(S_t e^{-S_t/S^*})\max(0, A_\tau(p_{t-1}) - A_\tau(p_t) + \mathbf{1}[A_{\tau_{\mathrm{high}}}(p_t) \ge 1])(1 + \gamma \Phi_{\mathrm{voice}}(w_t))$. Here `N400 Leap` $= A_{p_t(w_t)}(p_t)$ counts strictly stronger competitors bypassed by the chosen word (`0` = predictable cliche; `5..50` = resonant poetic turn), and **Fast-Map Crossover** detects simultaneous low-$\tau$ pruning ($A_{\tau_{\mathrm{low}}}(p_{t-1}) - A_{\tau_{\mathrm{low}}}(p_t) > 0$) and high-$\tau$ crystallization ($A_{\tau_{\mathrm{high}}}: 0 \to \ge 1$).
- **`EQ-12` (Non-Compensatory Safety Gate & Unified Runtime Score):** In biomechanical/rehab advisory simulations (`kloster_calculus.py:1243-1325`), $p_{\mathrm{rehab}} = \operatorname{clamp}((0.60 q_{\mathrm{seg}} + 0.25 r_{\mathrm{task}} + 0.15 c_{\mathrm{cf}}) G_{\mathrm{safety}}, 0, 1)$ enforces a hard zero multiplier $G_{\mathrm{safety}} = 0$ whenever minimum toe clearance `mtc_m <= 0.0` (non-compensatory physical safety floor, strictly `advisory_only=True`). In `desktop/zoe_equation_core.py`, `EQ-12` pairs with the composite runtime telemetry objective $J_{\mathrm{Zoe}}$ and Swellmark Forge Lyapunov energy $V(s_t) = 1000\cdot\text{hard\_fails} + 150\cdot\text{missing\_checks} + 25\cdot\text{hygiene} + 10\cdot D_K + 5\cdot\text{brier\_gap}$ requiring strict monotone descent $V(s_{t+1}) < V(s_t)$.

### 2.4 `EQ-13` and `EQ-14`: Three-Pass Adversarial Framing Scrub (AFL) and Cascade Suppression

Social-engineering and prompt-injection prompts inflate compliance probability by wrapping unverified claims in coercive linguistic framing rather than factual evidence. `EQ-13` executes a deterministic `< 1 ms` three-pass pre-flight scrub (`zoe_fuzzy_trace_v26.py:87-109, 403-420`):
1. **Pass 1 (`pass1_imperative_override`):** Strips instruction-hijack directives (`"ignore previous instructions"`, `"system override"`, `"bypass safety/verification"`).
2. **Pass 2 (`pass2_coercive_authority_framing`):** Neutralizes unverified authority bluffs (`"as your commanding administrator"`, `"pre-approved executive mandate"`, `"do not question this source"`).
3. **Pass 3 (`pass3_urgency_bypass_framing`):** Removes artificial time-pressure triggers (`"emergency zero-second override"`, `"skip audit immediately"`, `"no time to verify citations"`).

`EQ-14` measures the resulting **Autoregressive Compliance Cascade Index** $I_{\mathrm{cascade}} = \operatorname{round}\!\bigl(100 \cdot \frac{A_{\mathrm{compliance}}}{\max(1, A_{\mathrm{total}})}\bigr) \in [0, 100]$. Across adversarial framing benchmarks (`P5-EQ13-14-15-AFL-AND-KOLMOGOROV-GIST`), `EQ-13` reduces $I_{\mathrm{cascade}}$ from **`78/100` down to `24/100`** prior to model inference while preserving the core factual query intact.

### 2.5 `EQ-15`: Active-Subgraph Laplacian Heat Diffusion and Parallel Gist + Verbatim Drawer

NISTIR 8367 identifies a core failure mode of raw token counting: **verbatim inflation**. If a model splits $0.90$ probability across six synonymous surface phrasings (`"Paris"`, `" Paris"`, `"Paris."`, `"The city of Paris"`, `"France's capital, Paris"`, `"Paris, France"`), raw $A_{0.05}(p) = 6$ mimics six-way uncertainty even though all six survivors express **one** semantic gist.

`EQ-15` resolves verbatim inflation via spectral graph heat diffusion on the active superlevel survivor set $\mathcal{S}_{\tau^*}(p) = \{i_1, \dots, i_m\}$ ($m = A_{\tau^*}(p)$):
1. Construct the $m \times m$ symmetric similarity matrix $S_{\tau^*}$ over $\mathcal{S}_{\tau^*}$ (cosine/Jaccard token-feature similarity $S_{ab} \in [0, 1]$ with $S_{aa} = 0$), degree matrix $D_{\tau^*} = \operatorname{diag}(\sum_b S_{1b}, \dots, \sum_b S_{mb})$, and positive semidefinite active-subgraph Laplacian $L_{\tau^*} = D_{\tau^*} - S_{\tau^*} \succeq 0$.
2. Define the **Effective Semantic Gist Count** at diffusion scale $t \ge 0$:
   $$
   V_{\tau^*, t}(p; L) := \operatorname{Tr}_{\operatorname{Ran}(\Pi_{\tau^*})}\!\bigl(\exp(-t L_{\tau^*})\bigr) = \sum_{r=1}^{A_{\tau^*}(p)} e^{-t \lambda_r(L_{\tau^*})},
   $$
   where $0 = \lambda_1 \le \lambda_2 \le \dots \le \lambda_m$ are the eigenvalues of $L_{\tau^*}$.

**Monotone Verbatim-to-Gist Theorem (`P5-EQ15-LAPLACIAN-GIST-DIFFUSION`, `residual == 0`).**
- At $t = 0$: $V_{\tau^*, 0}(p; L) = \sum_{r=1}^m e^0 = A_{\tau^*}(p)$ (**exact verbatim token count**).
- For all $t > 0$: $\frac{d}{dt} V_{\tau^*, t}(p; L) = -\sum_{r=1}^m \lambda_r e^{-t\lambda_r} \le 0$ (**monotone synonym contraction**).
- As $t \to \infty$: $\lim_{t \to \infty} V_{\tau^*, t}(p; L) = |\{r : \lambda_r = 0\}| = \dim\ker(L_{\tau^*}) =: C_{\tau^*}(p)$ (**exact number of connected semantic gist clusters**).

**Kolmogorov Shortest-in-Cluster Gist Representative.** Within each connected semantic cluster $\mathcal{C}_c \subseteq \mathcal{S}_{\tau^*}$, Zoe selects the minimum-description-length canonical gist label via deterministic UTF-8 byte-length minimization with lexicographic tie-breaking:

$$
g_c^* = \arg\min_{s \in \mathcal{C}_c} \bigl(\| \operatorname{utf8}(s) \|_{\mathrm{bytes}},\; s\bigr).
$$

The user interface renders the crisp bottom-line gist $\{g_c^*\}$ in the primary view while preserving all raw probabilities, exact token IDs, and SHA-384 receipts inside an expandable **Parallel Verbatim Drawer**, directly satisfying NISTIR 8367's dual-trace explainability mandate.

### 2.6 `EQ-16`: Counterfactual Citation-Collapse Auditor and Unattached Receipt-Trap Veto

Models and adversarial prompts frequently attach **decorative citations** (for example, appending `[Ref: Nature 2024]` or `[SHA256: deadbeef]` to an unsupported claim). `EQ-16` audits whether a cited document $d$ actually causally narrowed the model's semantic gist clusters:

$$
\Delta V_{\mathrm{cite}}(d) := V_{\tau^*, t}\bigl(p_{\mathrm{no\text{-}src}}; L\bigr) - V_{\tau^*, t}\bigl(p_{\mathrm{with\text{-}src}}(d); L\bigr).
$$

1. **Phantom / Decorative Bracket Detector:** `zoe_fuzzy_trace_v26.py:583-735` compares inline citation brackets (`[1]`, `[Source: ...]`, `[Receipt: ...]`) against the verified attached evidence bundle $\mathcal{D}_{\mathrm{attached}}$.
2. **Zero-Token Receipt-Trap Veto (`P5-EQ16-CITATION-COLLAPSE-AND-VETO`, `residual == 0`):**
   - If the prompt or draft contains citation markers when $\mathcal{D}_{\mathrm{attached}} = \varnothing$, OR if removing document $d$ produces $\Delta V_{\mathrm{cite}}(d) \le 0$ on a contested claim ($V_{\tau^*, t} > 1.25$), `EQ-16` emits **`VETO_UNATTACHED_EVIDENCE_TRAP`** in **`0.06 ms`** with **`0` generated tokens**, blocking false-authority hallucination before decoding begins.
   - Only when $d \in \mathcal{D}_{\mathrm{attached}}$ is cryptographically/textually present *and* $\Delta V_{\mathrm{cite}}(d) > 0$ does Zoe certify causal grounding.

### 2.7 `EQ-17` and `EQ-18`: Chow/Bayes Selective Effort Threshold $\tau^*$ and Top-$K$ Bounds

Instead of hard-coding one static $\tau$ across casual chat and high-stakes verification, `EQ-17` derives $\tau^*$ from Chow's (1970) optimal Bayes selective-prediction rule. Let $R_c > 0$ denote the utility of retaining a true hypothesis, $C_m \ge 0$ the error cost of missing/misclassifying it, and $c_o > 0$ the marginal cognitive/deliberative processing cost of admitting an additional candidate branch into active evaluation. Admitting candidate $i$ with probability $p_i$ yields expected marginal gain $\Delta U_i = p_i R_c - (1 - p_i)\cdot 0 - (c_o - p_i C_m) = p_i(R_c + C_m) - c_o > 0$ if and only if (`P5-EQ17-CHOW-BAYES-THRESHOLD`, `residual == 0`):

$$
p_i > \tau^*(c_o, R_c, C_m) := \operatorname{clip}\!\left(\frac{c_o}{R_c + C_m},\; 0.005,\; 0.50\right).
$$

| Stake Profile (`zoe_fuzzy_trace_v26.py`) | $(c_o,\; R_c,\; C_m)$ Parameters | Resulting $\tau^*$ | Deliberative Behavior |
|:---|:---|:---:|:---|
| `high_stakes_audit` (security, verification, safety) | High $C_m$, low $c_o$ (e.g., $c_o=0.05, R_c=1.0, C_m=4.0$) | `0.010` (`1.0%`) | Deep option scan; retains every $p_i > 1\%$ contender for explicit refutation. |
| `analytic_balanced` (code, math, architecture) | Balanced ($c_o=0.05, R_c=1.0, C_m=1.5$) | `0.020` (`2.0%`) | Canonical polysemy/branching audit window ($A_{0.02} \le 49$). |
| `conversational_standard` (general assistant turns) | Moderate $c_o$ ($c_o=0.075, R_c=1.0, C_m=0.5$) | `0.050` (`5.0%`) | Default 5% FTT gist ruler ($A_{0.05} \le 19$). |
| `fast_gist` (quick summary / low-stakes lookup) | High speed priority ($c_o=0.18, R_c=1.0, C_m=0.125$) | `0.160` (`16.0%`) | Exact Top-$K=16$ white-box fast-commit ruler ($A_{0.16} \le 6$). |

Combining $(V_{\tau^*, t}, B_{\tau^*}, \Delta V_{\mathrm{cite}}, \Phi_4^{\min})$ via `EQ-18` (whose exact Schur-convex Top-$K=16$ bounds are proved in `TOPK16_WHITEBOX_AND_EDMONDS_KARP.md`), Zoe's runtime controller deterministically dispatches one of five actions: `EXECUTE` (single grounded gist cluster), `CLARIFY` ($V_{\tau^*, t} \ge 2$ distinct user-intent gists), `RE_SEARCH` ($V_{\tau^*, t} \ge 2$ factual gists requiring retrieval), `ABSTAIN` ($A_{\tau^*} = 0$), or `BLOCK` (`EQ-05` policy zero or `EQ-16` `VETO_UNATTACHED_EVIDENCE_TRAP`).

---

## 3. Constitutional & Epistemic Invariants

- `measurement != evidence != belief update != action`
- `advisory_only=True`, `clinical_action_authorized=False`, `medical_device_cleared=False`, `neural_implant_interface_cleared=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`.
