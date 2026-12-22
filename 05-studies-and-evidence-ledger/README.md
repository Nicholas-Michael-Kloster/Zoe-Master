# 05 · Studies and Evidence Ledger

Zoe validates every mathematical theorem, runtime router, cryptanalysis solver, and preclinical simulator against `108` offline evidence entries in `Zoe/evidence/` and four standalone companion proof repositories.

Each empirical benchmark separates raw distributional measurement from evidential provenance, belief update, and action (`measurement != evidence != belief update != action`). Every experiment pairs its positive signal against pre-registered negative controls, null permutation tests, or mathematical impossibility boundaries, and records SHA-256 or CNSA 2.0 SHA-384 integrity digests so independent reviewers can reproduce results offline at `$0.00` cloud cost.

---

## Empirical Validation Architecture

Across `8,111` files and `466` test and verification scripts in the `Nicholas-Michael-Kloster/Zoe` monorepo (`HEAD` `1be5eccb3bf0e85b6e794137a0a1d97b505bfd68`), empirical evaluation follows a four-gate protocol overseen by the 9-Sister Honeycomb Council (Lead **Mono** `(2, -1)`, Support **Tetra** `(1, 0)` and **Flora** `(-2, 1)`, Coordinator **Zoe** `(0, 0)`):

1. **Zero-Residual Symbolic Pre-Verification:** SymPy 1.14.0 scripts verify algebraic identities (`residual == 0`) for sorted-knot layer-cake quadrature, Capped-Tsallis Bandpass KKT, Hoeffding's collision U-statistic (Theorem 13), Kloster-Jensen Brier variance decomposition (Theorem 15), and homogeneous clone error amplification before running numerical benchmarks.
2. **Saved Full-Vocabulary & White-Box Tensor Replay:** Real saved probability distributions (`N = 30` to `N = 250,002`), live PyTorch autograd Jacobians (`:8080`), and live `Qwen4-35B-A3B` `top_logprobs=16` telemetry (`:8088`) test pre-selection geometry without synthetic logit shortcuts.
3. **Mandatory Negative & Impossibility Controls:** Every positive claim is paired with an explicit falsification or impossibility boundary, including `200`-trial uniform null calibration (`0/200` false alarms), single-use Shannon OTP and full-round `AES-128`/`SIMON`/`SPECK`/`ML-KEM`/`ML-DSA` refusals, Baell-Holloway PAINS compound traps (`0` leaks), HOP linear Procrustes falsification (`11.3%` vs `46.6%`), and open-ended creative prose speculative-decoding slowdown (`0.85x`).
4. **Cryptographic Chain of Custody:** Output JSON packets, CSV trajectories, and figure scorecards are sealed under deterministic SHA-256 or SHA-384 manifests (`SHA256SUMS.*`, `SHA384SUMS.*`) without leaking proprietary commercial code, third-party PII, or clinical claims.

---

## Chapter Directory (`05-studies-and-evidence-ledger/`)

| File | Scope and Grounded Contents |
| :--- | :--- |
| **[`MAJOR_EMPIRICAL_STUDIES_DEEP_DIVE.md`](MAJOR_EMPIRICAL_STUDIES_DEEP_DIVE.md)** | Exhaustive four-beat technical breakdown (context and problem, mathematical method, sample sizes and negative controls, measured p-values and SHA-256/SHA-384 receipts) across **18 major empirical study suites**: 19-model pre-selection geometry, BioBERT 120-case error detection, 514-session Magenta Groove rhythm invariance, 3,000-trial 6-tier closed-loop routing (`Paper #21`), 100-prompt `151,936`-vocab local-to-cloud routing (`Papers #23/#25`), Two-Gear `18.96x` white-box + Vulkan `v3` cascade, 30-task stripped-binary Edmonds-Karp RE partitioning (`Paper #26`), live `:8088` NISTIR 8367 Fuzzy-Trace (`Paper #27`), 7-equation Behavioral Tomography (`135M -> 1.54B`), Theorem 12 causal control & hallucination reduction, Theorem 13 stopping & 38-family unified cryptanalysis, Theorem 15 `1,920`-observation HELEN consensus, preclinical neuro-oncology & 512-sweep Dorothy MNI152 biomechanics, `L3-L5` Phases 1-8 benchmarks, CERN HELIOS / P vs NP / ALife / Voice, IBM RE Sessions 103-128, Multi-LLM Semantic Collapse (`Paper #40`), and Scyther Formal Protocol Verification (`Paper #41`). |
| **[`EVIDENCE_108_MASTER_LEDGER.md`](EVIDENCE_108_MASTER_LEDGER.md)** | Complete `1`-to-`108` numbered inventory of every directory and top-level verification artifact inside `/home/cowboy/research/Zoe/evidence/` (generated directly from `zoe_universe_harvest_v37.json` with exact file counts, manifest status, cryptographic digest prefixes, and technical summaries), followed by the four standalone companion proof packets (`multi-llm-semantic-collapse`, `scyther-protocol-verification`, `next-token-predictability`, and `zoe-metacog-gate`). |

---

## Headline Empirical Scorecard

| Empirical Study Suite | Sample Size / Scale | Primary Baseline | Zoe / Kloster Measured Outcome | Cryptographic Receipt / Verifier |
| :--- | :--- | :--- | :--- | :--- |
| **19-Model Pre-Selection Geometry** | `19` public transformers (`N = 30` to `250,002`) | Runtime Shannon `H` (`9.89 bits` at `0` viable options) | `Qwen2.5-Math-1.5B` `A_0.05 = 8` at `3.03 bits`; `BioBERT` `A_0.05 = 0` | `next-token-predictability/verify_all.py` |
| **BioBERT Error Detection** | `120` cases, `30` docs (`40` frozen test) | Shannon `H` (`0.6957` AUROC / `0.6538` AUPRC) | `p_max + A_0.05`: **`0.7826` AUROC / `0.8326` AUPRC** (`+17.88 pp`) | `evidence/verification/biobert-optimization.json` |
| **Magenta Groove Rhythm Invariance** | `514` human drum sessions (`121,392` preds/cond) | Forward vs time-reversed log-loss (`3.195 -> 3.333 nats`) | Breadth invariant **`A_0.05 = 6.186 / 6.169 / 6.195`** across shift | `evidence/rhythm-midi/report.json` |
| **6-Tier Closed-Loop Routing (`#21`)** | `3,000` noisy 6-scenario simplex trials | Open-loop (`31.20%` acc, `42.20%` unsafe commits) | **`93.20%` routing accuracy** (`+62.0 pp`), **`4.00%` unsafe commits** | `closed_loop_operational_metacognition` (`000bc570...`) |
| **100-Prompt `151k` Router (`#23/#25`)** | `100` prompts on live `:8080` (`N = 151,936`) | Raw `151k` Shannon (`17.0%` local, `83` cloud calls) | **`79.0%` `$0` local resolution** (`21` cloud calls = **`74.7%` cut**) | `scripts/metacog_gate/benchmark_100_prompts_summary.json` |
| **Two-Gear White-Box + 4-Tier Cascade** | Live local tiers (`0.5B` CPU to `3B` Vulkan GPU) | Unfiltered multi-draft (`421.31 s`, `4,630` tokens) | **`18.96x` speedup** (`22.22 s`), **`94.3%` fewer tokens** (`264`), `0` wrong | `zoe-metacog-gate` (`cacc7f26...`) |
| **30-Task Binary RE Partitioning (`#26`)** | `30` stripped-binary RE tasks (`:8088` `Qwen4`) | Full-context cloud LLM (`16,255` paid tokens) | **`80.0%` `$0` calls**, **`72.79%` min-cut**, **`91.26%` paid-token cut** (`1,217`) | SHA-384 `4b174fa33735b8eb...` |
| **7-Eq Behavioral Tomography** | `3` architectures (`135M -> 1.54B`), `24` attack pairs | MSP / Shannon (`40.0%` raw error on `1.5B`) | **`0.9688` Error AUROC** (`3.3%` err @ `50%` cov); **`22/24` (`91.7%`)** attacks | `SHA256SUMS.tomography7` (`be6546d28b5d24ec...`) |
| **Theorem 12 Causal & Hallucination** | `30` trap episodes + `60` live `Qwen2.5-0.5B` prompts | Feedback OFF (`-45.07`); raw error (`56.7%`) | Feedback ON **`+34.52`** (`p = 8.5e-7`); live error **`56.7% -> 30.0%`** | SHA-256 `8ebc52f6f6a213a0...` |
| **38-Family Unified Cryptanalysis** | `38` families, `24` blind probes, `200` null trials | Uniform null & full-round impossibility bounds | **`0/200` null FP**, **`64x` stopping**, **`24/24` blind**, **`45/45` Rings 1-4** | SHA-256 `a9bf8ab39eeaf823...` |
| **Theorem 15 HELEN Consensus** | `1,920` real HELEN optical observations | Independent Brier vs ensemble consensus | Exact identity verified to **`3.33e-16`** IEEE-754 precision | `evidence/kloster-theorem15/kloster-theorem15-report.json` |
| **Neurology M1 & Dorothy MNI152** | `48` BBB compounds; `512` MNI152 physics sweeps | Unfiltered PAINS traps; raw sweep (`86.76%`, Brier `0.2518`) | **`0` PAINS leaks** (`p = 0.001996`); **`97.73%` selective acc** (Brier `0.0881`) | SHA-256 `4ea53393616796bb...` |
| **L5 Phases 7 & 8 Benchmarks** | `18/18` Phase 7 + `14/14` Phase 8 (`44` ext items) | Naive overwrite (`0.4167` forgetting); controls (`0.3576`) | **`0.0` forgetting**; **`100%` GPQA selective acc** (`ECE = 0.03091`, `0` bluffs) | SHA-256 `86594d4533908149...` |
| **Multi-LLM Semantic Collapse (`#40`)** | `300` rounds, `24 x 8` paraphrases + `10^5` tail | Softmax `T=1.0` (`45.85%` leak, Vendi `0.370`) | **`0.00%` tail leak**, **`5.855` Vendi**, **`96.3%` dead rounds halted** | SHA-384 `8b1b982a995df1f2...` |
| **Scyther Protocol Verification (`#41`)** | `20` protocols x `4` LLMs (`160` Table 2 cells) | Single-LLM open-loop (`75.6%` floor, false `OK`s) | **`9/9` SymPy**, **`3/3` DY traps caught**, **`99.12%` mean / `94.6%` floor** | SHA-384 `7996d124a612431b...` / `871fbb6a...` |

---

## Constitutional & Epistemic Guardrails

All `108` evidence packages and companion benchmarks enforce the full constitutional contract:
- `measurement != evidence != belief update != action`
- `advisory_only=True`, `clinical_action_authorized=False`, `medical_device_cleared=False`, `neural_implant_interface_cleared=False`
- `cure_claim=False`, `wet_lab_validation_required=True`
- `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`

---

## Navigation

- **Previous Section:** [`04-llm-training-calibration-and-runtime/`](../04-llm-training-calibration-and-runtime/README.md)
- **Next Section:** [`06-papers-catalog/`](../06-papers-catalog/README.md)
- **Master Verifier:** [`08-verification-and-crosswalk/verify_zoe_master.py`](../08-verification-and-crosswalk/verify_zoe_master.py)
