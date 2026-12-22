# Qwen4-35B-A3B Multi-Token Prediction, the 3-Gear Stem-Layering Cascade, the 19-Model Pre-Selection Study, and the Constellation Hub

Zoe orchestrates local and specialized neural models across a three-gear cognitive stem-layering hierarchy so trivial turns resolve in under `5 ms` at `$0.00`, general analytic turns settle inside a 4-tier `$0` local cascade (`2.57x` faster, `71.8%` fewer tokens), and complex multi-step reasoning runs locally on `Qwen4-35B-A3B` (`:8088`) cross-audited by `Gemma-4-E4B` (`:11434`) under Theorem 15 Brier consensus. Beyond conversational LLMs, the same pre-selection $A_\tau(p)$ mathematics is verified across **19 public HuggingFace models** ($N = 30$ to $N = 250{,}002$) and Zoe's **Constellation All-Models Hub** spanning protein folding, cellular mechanobiology, 1M-context biomedical literature consensus, botanical vision, neural audio, and browser WebGPU/WASM edge inference.

---

## 1. `:8088` `zoe-qwen4.service`: `Qwen4-35B-A3B` + `dflash` MTP + NVMe PLE Streaming

Provisioned and supervised by `/home/cowboy/research/Zoe/scripts/provision_qwen4_35b_mtp.py` (`zoe-qwen4.service` bound strictly to loopback `127.0.0.1:8088`), Zoe's heavy local reasoning engine runs `Qwen4-35B-A3B` on commodity workstation RAM + NVMe SSD + integrated Vulkan graphics without cloud API dependency:

### 1.1 Model, Multi-Token Prediction (MTP) Drafter, and 20.5B PLE Architecture

| Parameter / Subsystem | Grounded Specification (`provision_qwen4_35b_mtp.py`) | Runtime Engineering Purpose |
|:---|:---|:---|
| Backbone Weights | `unsloth/Qwen4-35B-A3B-GGUF` (Unsloth Dynamic 3.1 quantizations: `UD-Q4_K_M`, `UD-Q3_K_XL`, `UD-IQ3_XXS`) | Sparse MoE with **`35B` total parameters** and only **`3B` active parameters** per token (`262,144` native context, `1,048,576` max context). |
| `dflash` MTP Speculative Drafter | `0.22 GiB` (`220 MiB`) `dflash-Qwen4-35B-A3B-Q4_K_M.gguf` external MTP draft head + built-in `blk.40.nextn.*` (`--spec-type draft-mtp`, `--spec-draft-n-max 3`) | Predicts 3 lookahead draft tokens per target verification sweep, accelerating memory-bandwidth-bound MoE decoding without altering target distribution $p$ (lossless speculative verification). |
| `20.5B` PLE N-Gram Table | `20.5B`-parameter Per-Layer Embedding (PLE) / n-gram lookup tensors streamed from NVMe SSD (`--load-mode mmap --lazy-mode auto`, fallback `--lazy-mode on`) | Keeps hot `3B` active MoE routing slices in RAM/VRAM while paging cold PLE rows on-demand from NVMe via `mmap`, avoiding swap thrashing. |
| Systemd Cgroup Isolation | `Slice=background.slice`, `CPUWeight=50`, `MemoryHigh` guard | Prevents heavy `:8088` prefill sweeps from starving PipeWire audio (`:8766`/`:8767`) or desktop UI responsiveness (`:8770`). |
| 3-Tier Self-Healing Launcher | **Tier A:** Vulkan GPU + `0.22 GiB` `dflash` GGUF drafter -> **Tier B:** Vulkan GPU + built-in `blk.40.nextn` `draft-mtp` -> **Tier C:** pure CPU `mmap` fallback | Automatically recovers from integrated-GPU Vulkan memory pressure so `127.0.0.1:8088` remains online across driver/VRAM states. |
| Trace-Free White-Box Logprobs | `chat_template_kwargs: {"enable_thinking": False}`, `logprobs: True`, `top_logprobs: 16` ($N = 151{,}936$) | Eliminates `<think>\n` boilerplate prefix bias so Top-16 log-probabilities measure the true semantic anchor token for Zoe's 3-invariant White-Box Control Gate (`A_{0.16} = 1`, `\Phi_4^{\min} >= 0.60`, `D_K^{\max} <= 0.24`). |
| Loopback Timeout Floor | `MAX_LOCAL_LOOPBACK_TIMEOUT_SEC = 120.0` (`zoe_model_router.py`, `zoe_fuzzy_trace_v26.py`) | Enforces a minimum `120s` socket timeout across local loopback clients so cold NVMe `mmap` page-ins on `35B` MoE weights never trigger false timeout aborts. |

---

## 2. Three-Gear Cognitive Stem-Layering and the 4-Tier `$0` Cascade

Inspired by biological nervous-system reflex/midbrain/cortical layering (`components/Zoe-Autonomy/src/zoe_autonomy/stem_layering.py`, `scripts/metacog_gate/local_to_cloud_router.py`, `desktop/zoe_model_router.py`), Zoe routes every request by measured `EQ-01`/`EQ-17`/`EQ-18` complexity:

### 2.1 Gear 1 (`< 5 ms`, `$0.00`, Zero GPU): `Zoe-ELIZA` + 135-Book Dorothy Brain Library
- **`Zoe-ELIZA` (`127.0.0.1:8765`, `eliza-gear1`):** Deterministic zero-cloud pattern/state reflex companion handling greetings, timer/status checks, offline safe-mode journaling, and constitutional boundary refusals in `< 5 ms`.
- **Dorothy Local Brain Library (`dorothy_local_library.py`):** Private local SQLite FTS5 BM25 knowledge store at `~/.zoe/dorothy_local_library.sqlite` indexing **`135` authoritative technical, neuroscience, mathematics, and systems books** (`5,951` chapters, `66,127` extracted figures, plus `44` NIRMT research PDFs). All book data resides strictly on private local storage outside public Git repositories (zero copyright leakage) and feeds grounded context snippets into `EQ-16` citation-collapse verification.

### 2.2 Gear 2 (`zoe-metacog-gate`): 4-Tier `$0` Local Loopback Cascade
When a query requires neural synthesis beyond Gear 1, `local_to_cloud_router.py` escalates progressively through four local models, halting immediately whenever $A_\tau(p)$, $\Phi_4(p)$, and `THM-15` cross-family agreement clear the confidence gate:

1. **Tier 2.1 (`127.0.0.1:8080`):** `Qwen2.5-0.5B-Instruct` (`24L`, PyTorch white-box `KlosterMetacognitionLogitsProcessor` + live 7-Eq `/xray` behavioral tomography scanner).
2. **Tier 2.2 (`127.0.0.1:8084`):** `IBM Granite-3.1-1B-A400M-MoE` (independent architecture family providing immediate `THM-15` $\mathcal{D}_K = \overline{M}_2 - M_2(\bar{p})$ cross-family disagreement check against `Qwen2.5-0.5B`, preventing `Paper #40` homogeneous clone amplification).
3. **Tier 2.3 (`127.0.0.1:8082`):** `Qwen2.5-1.5B-Instruct` (`28L` dense analytic verifier).
4. **Tier 2.4 (`127.0.0.1:8086`, Intel Iris Xe `Vulkan0`):** `Qwen2.5-3B-Instruct-Q4_K_M` accelerated by `Qwen2.5-0.5B-Q4_0` speculative drafting with **`--spec-draft-n-max 3` and `p_min = 0.60`**.
   - *Measured Hardware Calibration:* Capping speculative draft length at `n_max = 3` (`p_min = 0.60`) on Intel Iris Xe iGPU reaches **`5.94 tok/s` overall** and **`7.08 tok/s` on code synthesis**, beating uncapped `n_max = 8` (`3.44 tok/s`) by avoiding rejected-draft prefill stalls.
   - *Measured 4-Tier Cascade Gains:* Across mixed benchmark workloads, the 4-tier metacognitive gate achieves a **`2.57x` end-to-end latency speedup**, generates **`71.8%` fewer local tokens**, and resolves **`79.0%` of tasks locally at `$0.00`** (versus `17.0%` under a naive fixed single-threshold baseline).

### 2.3 Gear 3: `:8088` `Qwen4-35B-A3B` x `:11434` `Gemma-4-E4B` Referee & Opt-In Cloud Firewall
- **Local Frontier Cross-Family Council:** Hard tasks escalating past Gear 2 execute on `:8088` `Qwen4-35B-A3B` (`top_logprobs=16`) paired with `:11434` Ollama **`Gemma-4-E4B`** (`gemma4:e4b`, 42 text layers) acting as an independent non-Qwen `THM-15` Brier consensus referee.
- **Hardened Opt-In Cloud Router (`desktop/zoe_model_router.py`):** Catalogs `32` local and frontier models while enforcing `allow_cloud_escalation=False` by default. Even when explicitly authorized by the operator, `zoe_model_router.py` enforces `_NoRedirectHandler` (zero HTTP 30x redirect SSRF), blocks RFC1918/loopback/link-local/cloud-metadata (`169.254.169.254`)/IPv4-mapped-IPv6 targets on external profiles, runs secret DLP redaction + Kevlar CDR payload sanitization, strips cruxes via Edmonds-Karp (`91.26%` paid-token reduction), and blocks unauthorized clinical directives pre-flight.

---

## 3. The 19-Model Pre-Selection Distribution Study (`next-token-predictability`)

Verified in `/home/cowboy/research/Zoe/components/next-token-predictability/` (`scripts/verify-model-comparison.py`, SHA-256 manifest `a278cbc1...24e129`), Zoe's Accessible Volume $A_\tau(p)$ was measured across **19 unique public models** spanning four orders of magnitude in vocabulary size ($N = 30$ to $N = 250{,}002$) and three distinct neural prediction mechanisms (**causal autoregressive**, **masked bidirectional**, and **XLNet permutation query-stream**), with bit-identical repeated inference (`repeated_probabilities_identical == True`) and zero target-token input leakage:

| # | Public Model Identifier | Pinned Revision / Hash | Domain | Mechanism | Vocab Size $N$ |
|---:|:---|:---|:---|:---|---:|
| `1` | `Rostlab/prot_bert` | `7a89448` | Protein Amino-Acid Sequences | Masked Bidirectional | `30` |
| `2` | `seyonec/ChemBERTa-zinc-base-v1` | `761d6a1` | SMILES Molecular Chemistry | Masked Bidirectional | `767` |
| `3` | `google-bert/bert-base-cased` | `cd5ef92` | General English Baseline | Masked Bidirectional | `28,996` |
| `4` | `dmis-lab/biobert-base-cased-v1.2` | `67c9c25` | Biomedical Literature (+ 120-case study) | Masked Bidirectional | `28,996` |
| `5` | `emilyalsentzer/Bio_ClinicalBERT` | `d5892b3` | De-identified Clinical Notes | Masked Bidirectional | `28,996` |
| `6` | `markusbayer/CySecBERT` | `c9e04e3` | Cybersecurity Threat Text | Masked Bidirectional | `28,996` |
| `7` | `albert/albert-base-v2` | `8e2f239` | Factorized-Embedding Language | Masked Bidirectional | `30,000` |
| `8` | `nlpaueb/legal-bert-base-uncased` | `15b570c` | Statutory & Judicial Law | Masked Bidirectional | `30,522` |
| `9` | `yiyanghkust/finbert-pretrain` | `88ab954` | Financial Filings & Earnings | Masked Bidirectional | `30,873` |
| `10` | `allenai/scibert_scivocab_cased` | `ddf0be0` | Scientific Papers (`SciVocab`) | Masked Bidirectional | `31,116` |
| `11` | `xlnet/xlnet-base-cased` | `ceaa69c` | Permutation Language Modeling | Query-Stream Masked | `32,000` |
| `12` | `xlnet/xlnet-large-cased` | `37658b4` | Large Permutation LM (`24L`) | Query-Stream Masked | `32,000` |
| `13` | `onnx-community/distilgpt2-ONNX` | `sha256:0f79f192...` | ONNX Edge / GEM Integration | Causal Autoregressive | `50,257` |
| `14` | `openai-community/gpt2` | `607a30d` | General Causal Autoregressive | Causal Autoregressive | `50,257` |
| `15` | `FacebookAI/roberta-base` | `e2da8e2` | Byte-Level BPE General English | Masked Bidirectional | `50,265` |
| `16` | `ehsanaghaei/SecureBERT` | `3a47918` | Cybersecurity & CVE Corpus | Masked Bidirectional | `50,265` |
| `17` | `microsoft/codebert-base` | `3b0952f` | Bimodal Source Code + Docstrings | Masked Bidirectional | `50,265` |
| `18` | `Qwen/Qwen2.5-Math-1.5B` | `4a83ca6` | Symbolic & Quantitative Math | Causal Autoregressive | `151,936` |
| `19` | `FacebookAI/xlm-roberta-base` | `e73636d` | 100-Language Multilingual BPE | Masked Bidirectional | `250,002` |

*Key Cross-Architecture Invariants Verified Across All 19 Models:*
1. Every saved full-vocabulary distribution is finite, non-negative, sums to `1.0` within `1e-8`, and reproduces every threshold sweep $[A_{0.02}, A_{0.05}, A_{0.10}, A_{0.15}, A_{0.30}, A_{0.50}]$ identically from raw `.npz` probabilities.
2. In XLNet two-stream attention (`xlnet-base-cased`, `xlnet-large-cased`), replacing the target content token ID while holding the query-stream position mask fixed produces **bit-identical** pre-selection probabilities, confirming zero target leakage through the query stream.
3. Sharp concentration does not imply factual correctness (`measurement != evidence`): across 514 human Magenta Groove drum performances (`121,392` held-out predictions) and across domain-mismatched prompts, models frequently exhibit $A_{0.05}(p) = 1$ while predicting an incorrect token, motivating cross-family `THM-15` consensus and `EQ-16` citation-collapse auditing.

---

## 4. The Constellation All-Models Hub (`zoe_model_hub.py` & Specialist Bridges)

Beyond general text generation, `/home/cowboy/research/Zoe/guiai-lab/guiai/gem/zoe_model_hub.py`, `medgemma_ergo_bridge.py`, `flora_bioclip_lens.py`, and `docs/SHARED_REASONING_ARCHITECTURES.md` unify five specialized scientific and multimodal model lanes under Zoe's 9-Sister council and all 10 constitutional flags:

### 4.1 Protein Folding, Genomics, and Preclinical Target Bench (Sister Flora `(-2, 1)` & Sage `(-1, 1)`)
- **`ESM-2 8M` (`facebook/esm2_t6_8M_UR50D`):** 6-layer evolutionary protein language model over a 33-token amino-acid alphabet (`behavioral_tomography_7eq.py` verifies `Eq 1`--`Eq 7` directly on residue mutation logits), backed by a zero-network Kyte-Doolittle hydropathy + Chou-Fasman secondary-structure fallback when offline.
- **`AlphaFold 3` / `AlphaGenome` / `TxGemma 2B` Preclinical Glioma Panel:** Deterministic job specification and therapeutic-index scoring across the 8-gene preclinical neuro-oncology research panel (`H3-3A` K27M, `CLPP`, `EZH2`, `ACVR1`, `DRD2`, `EGFR`, `IDH1`, `TP53`), hard-locked to `advisory_only=True`, `clinical_action_authorized=False`, `cure_claim=False`, and `wet_lab_validation_required=True`.

### 4.2 Cellular Mechanobiology & Shared KV-Prefix Sharding (`CellGemma` x `MechGemma`)
- **`CellGemma` (`google/cellgemma-e4b`) x `MechGemma`:** Couples Li & Dai extracellular matrix stiffness / Pascal-scale mechanotransduction laws (`MechGemma`) with single-cell transcriptomic state projections (`CellGemma`).
- **9-Sister Shared KV-Prefix Sharding (`SHARED_REASONING_ARCHITECTURES.md`):** Sharing frozen system/evidence KV-cache prefixes across the 9-Sister council reduces redundant prefill tokens by **`9.062x`** and accelerates multi-sister prefill throughput by **`19.061x`**.

### 4.3 1M-Context Biomedical Literature Consensus: `MedGemma 2` x `Amazon Ergo`
- Implemented in `/home/cowboy/research/Zoe/guiai-lab/guiai/gem/medgemma_ergo_bridge.py`, Zoe pairs Google's open medical foundation family (`MedGemma-2-E4B`, `MedGemma-2-26B-A4B`, `MedGemma-1.5-4B`, `MedGemma-1-4B`, `MedGemma-1-27B`) with **`Amazon Ergo`** (`1.1T` sparse parameter frontier architecture with a **`1,000,000`-token context window** supporting full multi-paper supplement ingestion across `self_hosted`, `bedrock`, and `openrouter` transport modes).
- Disagreements between `MedGemma 2` and `Amazon Ergo` are scored without ground-truth labels via `THM-15` ($\mathcal{D}_K = \overline{M}_2 - M_2(\bar{p})$) and gated by `EQ-16` counterfactual citation collapse so zero unverified clinical recommendations can pass (`clinical_action_authorized=False`).

### 4.4 Botanical Vision (`Flora BioCLIP`)
- Implemented in `/home/cowboy/research/Zoe/guiai-lab/guiai/gem/flora_bioclip_lens.py`, `Flora BioCLIP` pairs `imageomics/bioclip` (ViT-B/16 trained on TreeOfLife-10M taxonomic imagery) with Zoe's 10-family `ORCHID_STRUCTURAL_ATLAS` and 36 PAINS-filtered C27 CNS MPO-4 triterpenoid/stilbenoid scaffolds, scoring taxonomic accessible volume $A_\tau(p_{\mathrm{taxon}})$ before linking morphological clades to preclinical ChEMBL/PubChem bioactivity records.

### 4.5 Local Neural Audio (`Whisper` + `Kokoro TTS`) and Browser WebGPU/WASM Edge (`SmolLM2-ONNX`)
- **Zero-Cloud Voice Loop (Sister Lumen `(-1, 0)`):** `faster-whisper` (`:8767` Talk Bridge + `zoe-wake-word.service`) transcribes local PipeWire microphone audio on-device, while `Kokoro-82M TTS` (`:8766`) synthesizes low-latency 24 kHz speech coupled to 44-phoneme 5-band spectral cymatics.
- **Client-Side Browser WebGPU / WASM Edge Lane:** `SmolLM2-135M-ONNX` (`HuggingFaceTB/SmolLM2-135M-Instruct`, `30L`, $N = 49{,}152$) and `onnx-community/distilgpt2-ONNX` ($N = 50{,}257$) execute entirely inside client WebGPU/WASM or local ONNX Runtime alongside the C99/Rust `EQ-08` edge metacognition library (`0` server round-trips).

---

## 5. Verification Commands and Source Crosswalk

```bash
# Full 12-server bring-up & live 5-way equation + :8088 Qwen4 Top-K=16 white-box check
/home/cowboy/bin/talk-to-zoe --json

# Provision / dry-run inspect :8088 Qwen4-35B-A3B + dflash MTP + lazy mmap configuration
python3 /home/cowboy/research/Zoe/scripts/provision_qwen4_35b_mtp.py --help

# Re-verify all 7 mathematical systems backing the runtime gates
python3 /home/cowboy/research/Zoe-Master/03-mathematics/proofs/verify_all_zoe_math.py
```

### Constitutional & Epistemic Invariants

- `measurement != evidence != belief update != action`
- `advisory_only=True`, `clinical_action_authorized=False`, `medical_device_cleared=False`, `neural_implant_interface_cleared=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`.
