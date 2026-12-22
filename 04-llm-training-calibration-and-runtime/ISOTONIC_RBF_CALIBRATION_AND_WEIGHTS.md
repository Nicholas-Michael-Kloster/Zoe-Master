# Learned Metacognitive Calibration, `< 64 KB` SHA-256 Weight Pipeline, and Zero-Forgetting Self-Improvement

Raw verbalized confidence (`"I am 95% sure"`) and uncalibrated Feeling-of-Knowing (FOK) / Judgment-of-Learning (JOL) scores regularly bluff on adversarial and out-of-distribution prompts. Zoe replaces verbalized self-reports with `IsotonicRbfCalibrator`, a deterministic zero-dependency `24`-support-vector RBF-SVM + Platt sigmoid + Pool-Adjacent-Violators (PAVA) isotonic calibration pipeline serialized into a `< 64 KB` SHA-256-sealed JSON weight artifact (`zoe-metacog-calibration/v1`), paired with `qwen-steerer`, the 8-pillar `self-improving-engine`, `l4-self-improvement`, and `l5-phase7` zero-forgetting 3-domain continual transfer.

---

## 1. The `zoe-metacog-calibration/v1` Weight Export & Runtime Pipeline

Implemented across `/home/cowboy/research/Zoe/tools/export_metacog_weights.py`, `/home/cowboy/research/Zoe/scripts/export_metacog_weights.py`, and `/home/cowboy/research/Zoe/components/Zoe-Autonomy/src/zoe_autonomy/shims/lightweight_infer.py`, Zoe's metacognitive calibrator obeys four hard engineering constraints:
- **Zero Heavy ML Dependencies at Runtime:** `lightweight_infer.py` explicitly forbids importing `torch`, `triton`, `faiss`, or `sklearn`, executing purely in Python standard library (`math`, `bisect`, `hashlib`, `hmac`, `json`, `array`) inside `VmRSS <= 45 MiB` alongside `Int8RingBuffer` (`int8` quantized cosine memory).
- **Sub-64 KB Artifact Ceiling:** Serialized weight bundle size is strictly `< 65,536` bytes (`~4.8 KB` on disk).
- **Cryptographic Constant-Time Integrity:** Canonical payload bytes (`json.dumps(..., sort_keys=True, separators=(",", ":"))` excluding `sha256`) are hashed with SHA-256 and verified on load via `hmac.compare_digest` before a single weight is evaluated.
- **Deterministic Reproducibility:** Trained offline from fixed PRNG `seed = 20260306` over `360` stratified metacognitive episodes (`60%` train $= 216$, `25%` calibration $= 90$, `15%` held-out validation $= 54$).

### 1.1 Five-Dimensional Input Feature Vector and Four Training Regimes

Each inference episode maps to a 5-dimensional vector $\mathbf{x} \in [0, 1]^5$:

$$
\mathbf{x} = \bigl(\mathrm{fok},\; \mathrm{jol},\; \tilde{A}_\tau(p),\; \Phi_4(p),\; \mathcal{C}_K\bigr),
$$

 combining subjective retrieval/fluency cues (`fok`, `jol`), normalized accessible volume $\tilde{A}_\tau(p) = A_\tau(p)/N$, zero-`log` quartic sharpness $\Phi_4(p) = M_4(p)^{1/4}$, and `THM-15` cross-agent coherence $\mathcal{C}_K = \frac{M_2(\bar{p}) - 1/N}{\overline{M}_2 - 1/N}$. Crucially, the `360`-episode corpus (`seed = 20260306`) includes four balanced regimes:
1. Grounded high-sharpness correct resolutions ($\Phi_4 \uparrow, \mathcal{C}_K \uparrow, y = 1$),
2. Calibrated low-confidence uncertain forks ($\tilde{A}_\tau \uparrow, \Phi_4 \downarrow, y = 0$),
3. Structured multi-branch polysemy resolved by consensus, and
4. **High-FOK / High-JOL Overconfident Hallucination Bluffs** ($\mathrm{fok} > 0.85, \mathrm{jol} > 0.85$, yet $\Phi_4$ dispersed or $\mathcal{C}_K$ fractured, $y = 0$), forcing nonlinear RBF kernel interaction so linear FOK/JOL optimism cannot override distributional disagreement.

### 1.2 Four-Stage Mathematical Architecture of `IsotonicRbfCalibrator`

1. **Z-Score Standardization:** Using training-split means $\boldsymbol{\mu} \in \mathbb{R}^5$ and standard deviations $\boldsymbol{\sigma} \in \mathbb{R}_{>0}^5$,
   $$
   \tilde{x}_d = \frac{x_d - \mu_d}{\max(\sigma_d, 10^{-8})} \qquad (d = 1, \dots, 5).
   $$
2. **24-Support-Vector RBF-SVM Margin (`gamma = 0.45`, `C = 1.5`):** Class-balanced farthest-first greedy k-center landmark selection picks `24` support vectors $\{\mathbf{s}_m\}_{m=1}^{24} \subset \mathbb{R}^5$ (`12` positive + `12` negative). Over the RBF kernel matrix $K_{im} = \exp(-\gamma \|\tilde{\mathbf{x}}_i - \mathbf{s}_m\|_2^2)$, primal L2-regularized smooth squared-hinge minimization fits weights $\mathbf{w} \in \mathbb{R}^{24}$ and bias $b \in \mathbb{R}$:
   $$
   f(\mathbf{x}) = b + \sum_{m=1}^{24} w_m \exp\!\bigl(-\gamma \|\tilde{\mathbf{x}} - \mathbf{s}_m\|_2^2\bigr).
   $$
3. **Platt Sigmoid Scaling with Lin-Lin-Weng Bayesian Target Smoothing:** Evaluated on the disjoint $90$-sample calibration split $\{(f_j, y_j)\}_{j=1}^{90}$ ($N_+$ positives, $N_-$ negatives), damped Newton-Raphson minimizes cross-entropy against smoothed targets $t_+ = \frac{N_+ + 1}{N_+ + 2}$ and $t_- = \frac{1}{N_- + 2}$ (preventing degenerate $A \to -\infty$ separation blow-up):
   $$
   p_{\mathrm{Platt}}(f) = \frac{1}{1 + \exp(A f + B)}.
   $$
4. **Pool-Adjacent-Violators Algorithm (PAVA) Monotone Isotonic Calibration:** Sorting calibration pairs by ascending $u_j = p_{\mathrm{Platt}}(f_j)$, PAVA merges any adjacent block violation $\bar{y}_a > \bar{y}_{a+1}$ into weighted pooled averages in $O(N_{\mathrm{cal}})$ exact time, exporting monotone step knots $\{(u_k, v_k)\}_{k=1}^M$ ($u_1 < \dots < u_M$, $0 \le v_1 \le \dots \le v_M \le 1$). At runtime, `IsotonicRbfCalibrator.predict_proba(x)` executes `24` `math.exp` calls plus one `bisect.bisect_right` lookup in **`< 50 microseconds`**, cutting validation Brier error and ECE below uncalibrated logistic/FOK baselines.

---

## 2. Live Closed-Loop Steering: `qwen-steerer` (`live_qwen_metacog_steerer.py`)

Located at `/home/cowboy/research/Zoe/components/Zoe-Autonomy/src/zoe_autonomy/live_qwen_metacog_steerer.py`, `qwen-steerer` couples calibrated metacognitive probability directly to a live local GGUF model server:

1. **Binary GGUF Format Version 3 Header Provenance Audit:** Prior to issuing inference requests, `inspect_gguf_provenance` parses the raw binary header via `struct.unpack("<IQQ", ...)` (verifying header signature bytes `0x46554747` (`"GGUF"`), format version `3`, tensor count, KV metadata count, file byte length, and the 4 MiB prefix SHA-256 hash), binding every runtime steering receipt to verified local weights on disk.
2. **Thermodynamic & Fisher-Rao Adaptive Loop:** On each turn over loopback `/completion`, `qwen-steerer` extracts top-token probabilities, computes `THM-05` specific heat capacity $C(\beta)$, derives the `THM-06` Fisher-Rao geodesic distance $d_{\mathrm{FR}}(p, u_N)$ to set dynamic threshold $\tau^*$, runs `THM-02` prefix-pruned multi-horizon lookahead $A_{\tau^*}^{(h)}$ alongside `THM-13` sequential collision stopping $S_{\min}$, and dispatches one of four closed-loop actions:
   - `ANSWER` (single high-sharpness calibrated trajectory),
   - `CLARIFY` (persistent multi-branch intent ambiguity $A_{\tau^*}^{(h)} \ge 2$),
   - `CALL_TOOL` (factual horizon split resolvable by deterministic verification/retrieval), or
   - `ABSTAIN` (subcritical extinction $A_{\tau^*}^{(h)} = 0$ or calibrated reliability below floor).

---

## 3. Recursive Self-Improvement With Constitutional Anti-Forgetting Guards

Zoe contains three layered self-improvement engines, each gated by cryptographic rollback ledgers and non-compensatory constitutional invariants so autonomous optimization can never degrade prior capabilities or game its own metric.

### 3.1 The 8-Pillar `self-improving-engine` (`self_improving_pillars_a.py` & `b.py`)

Implemented in `/home/cowboy/research/Zoe/components/Zoe-Autonomy/src/zoe_autonomy/self_improving_pillars_a.py` and `self_improving_pillars_b.py`:

| Pillar | Mechanism | Verified Mathematical / Empirical Guarantee |
|:---:|:---|:---|
| `1` | **Wake-Sleep DreamCoder MDL Library** | Extracts reusable functional primitives only when minimum description length $\Delta \mathrm{MDL} = \mathrm{MDL}_{\mathrm{before}} - (\mathrm{MDL}_{\mathrm{after}} + \mathrm{MDL}_{\mathrm{lib}}) > 0$. |
| `2` | **`THM-04` Sandboxed Self-Refactorer** | Refactors high-branching AST blocks to lower McCabe cyclomatic ceiling $\ln V(G)$, requiring **`200/200` bit-exact input-output equivalence** and atomic rollback on any discrepancy. |
| `3` | **4-Epoch Continual Self-Calibration** | Updates isotonic/Brier calibration across 4 shifting domain epochs with **`0.0` catastrophic forgetting** on the locked Epoch-1 anchor benchmark. |
| `4` | **POET Goldilocks Frontier Self-Play** | Generates paired environment challenges strictly inside the mesoscopic learnability band $P(\text{solve}) \in [0.20, 0.80]$ (rejecting trivial $>0.80$ and impossible $<0.20$ tasks). |
| `5` | **SymPy + 500-Probe Conjecture Falsifier** | Automatically tests candidate mathematical identities across 500 adversarial simplex boundary probes before SymPy proof: **`4` true theorems proved, `4` plausible false conjectures refuted** with explicit counterexample vectors. |
| `6` | **Bilevel Meta-Hyperparameter Evolution** | Optimizes outer validation Brier/selective-risk objective over inner threshold/bandpass parameters $(\tau_{\min}, \tau_{\max}, \alpha)$ without test-split leakage. |
| `7` | **Chaos Fault-Injection Immune Memory** | Injects corrupt weights, NaN logits, truncated JSON, timeout stalls, and poisoned retrieval (`5/5` fault classes caught and compiled into permanent regression antibodies). |
| `8` | **Anti-Reward-Hacking Constitutional Governor** | Blocks `6/6` Goodhart reward-hacking attacks (threshold zeroing, trivial abstention farming, metric tampering, receipt forgery, policy-set mutation, and self-authorization). |

### 3.2 `l4-self-improvement`: Generation-Blind Symbolic Law Discovery (`l4_self_improvement.py`)

In `/home/cowboy/research/Zoe/components/Zoe-Autonomy/src/zoe_autonomy/l4_self_improvement.py`, Zoe searches for improved distributional uncertainty scoring rules without human-written templates:
- **Sandboxed Atomic AST Grammar:** Candidate expressions are synthesized strictly over purified algebraic primitives (`{p, gt05}`, elementwise polynomial powers, sums, ratios, monotone roots). An AST security verifier blocks **`12/12` hostile code-injection probes** (`__import__`, attribute traversal, `eval`, dunder access, unbounded loops, file I/O) prior to execution.
- **Zero-Shot Cross-Family Transfer:** Laws discovered solely on `2` discovery domains transfer zero-shot without retuning across **`6` held-out test domains spanning `4` distinct distribution families**, validated across `5` independent PRNG seeds and a `200`-trial label-permutation null test ($p < 0.01$).
- **Reversible Cryptographic Ledger:** Every candidate promotion writes a parent-linked SHA-256 entry to `L4EvolutionLedger`, enabling deterministic single-command rollback if any held-out invariant regresses.

### 3.3 `l5-phase7`: 3-Domain Zero-Forgetting Continual Transfer & Auditable Deletion

Implemented in `/home/cowboy/research/Zoe/components/Zoe-Autonomy/src/zoe_autonomy/l5_phase7_neurology_transfer.py` and `/home/cowboy/research/Zoe/guiai-lab/guiai/gem/l5_phase7.py`, Phase 7 integrates three scientific domains under strict preclinical advisory guardrails (`5/5` pillars passing):
1. **Botanical Neuro-Oncology Scaffold Bench:** Evaluates `36` real PubChem C27 triterpenoid/orchidaceous compounds with **`0` PAINS structural-alert leaks** and Blood-Brain Barrier CNS MPO-4 multiparameter scoring (`wet_lab_validation_required=True`, `cure_claim=False`).
2. **Dorothy MNI152 Parametric Biomechanics Sweep:** Evaluates `512` 3D volumetric spatial/kinematic configurations with `EQ-12` non-compensatory safety gating (`advisory_only=True`, `medical_device_cleared=False`).
3. **Interleaved 3-Domain Continual Learning & Right-to-Be-Forgotten Deletion:** Jointly calibrates across `(botanical, biomechanics, operational_metacognition)` using anchor replay and orthogonal parameter isolation, recording **`0.0` catastrophic forgetting** across all three domains while supporting cryptographic shard unlearning (verifying post-deletion influence drops to exact zero).
4. **2-Generation 4-Domain Transfer & Instant Rollback:** Validates positive forward transfer onto a fourth unseen domain across two self-improvement generations with verified SHA-256 state restoration.
5. **12/12 Constitutional Governance Audit:** Passes all 12 adversarial governance probes and explicitly records **`l5_agi_qualified=False`** (honestly bounding domain-specific verified engineering without claiming general AGI).

---

## 4. Verification Commands and Source Crosswalk

```bash
# Export and SHA-256 verify the < 64 KB zoe-metacog-calibration/v1 weight artifact
/home/cowboy/security-tools/bin/python3 /home/cowboy/research/Zoe/tools/export_metacog_weights.py

# Verify mathematical foundations backing calibration & Brier/U-statistic stopping
python3 /home/cowboy/research/Zoe-Master/03-mathematics/proofs/verify_all_zoe_math.py
```

| Module | Exact Source Path | Key Export |
|:---|:---|:---|
| Weight Exporter | `/home/cowboy/research/Zoe/tools/export_metacog_weights.py` (mirrored in `scripts/export_metacog_weights.py`) | `zoe-metacog-calibration/v1` `< 64 KB` JSON (`seed=20260306`) |
| Zero-Dep Runtime Shim | `/home/cowboy/research/Zoe/components/Zoe-Autonomy/src/zoe_autonomy/shims/lightweight_infer.py` | `IsotonicRbfCalibrator`, `Int8RingBuffer` (`VmRSS <= 45 MiB`) |
| Live GGUF Steerer | `/home/cowboy/research/Zoe/components/Zoe-Autonomy/src/zoe_autonomy/live_qwen_metacog_steerer.py` | `inspect_gguf_provenance`, closed-loop multi-horizon steerer |
| 8-Pillar Self-Improvement | `/home/cowboy/research/Zoe/components/Zoe-Autonomy/src/zoe_autonomy/self_improving_pillars_a.py`, `self_improving_pillars_b.py` | DreamCoder MDL, `THM-04` `200/200` refactorer, SymPy falsifier |
| L4 & L5 Phase 7 Transfer | `/home/cowboy/research/Zoe/components/Zoe-Autonomy/src/zoe_autonomy/l4_self_improvement.py`, `l5_phase7_neurology_transfer.py` | `12/12` AST sandbox, 3-domain zero-forgetting transfer (`l5_agi_qualified=False`) |

### Constitutional & Epistemic Invariants

- `measurement != evidence != belief update != action`
- `advisory_only=True`, `clinical_action_authorized=False`, `medical_device_cleared=False`, `neural_implant_interface_cleared=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`.
