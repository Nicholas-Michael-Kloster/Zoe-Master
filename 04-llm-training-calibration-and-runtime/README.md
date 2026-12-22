# Chapter 04: LLM Pre-Selection Geometry, Metacognitive Calibration, and Multi-Model Runtime Architecture

Zoe connects transformer hidden-state mechanics directly to calibrated closed-loop runtime control without modifying pretrained weights or relying on cloud APIs. From the low-rank unembedding projection ($d_{\mathrm{model}} \ll N$) and `< 64 KB` SHA-256-sealed `IsotonicRbfCalibrator` weights to `:8088` `Qwen4-35B-A3B` (`dflash` Multi-Token Prediction + NVMe PLE streaming), the 3-Gear stem-layering cascade, the 19-model pre-selection benchmark, and the Constellation scientific model hub, every runtime layer consumes the exact zero-residual operators proved in [Chapter 03](../03-mathematics/README.md).

---

## 1. End-to-End Pre-Selection to Runtime Architecture

```mermaid
flowchart LR
    RS["Residual Stream (L Layers)<br/>RoPE + SwiGLU + Sparse MoE<br/>Early Non-Normal -> Late Attractor"]
    UN["Unembedding Projection<br/>z = W_U RMSNorm(h_T^L)<br/>d_model << N (30..250,002)"]
    TOM["Pre-Selection Tomography<br/>A_tau(p), Phi_4(p), 2D NMK,<br/>Top-K=16 Pigeonhole Bounds"]
    CAL["IsotonicRbfCalibrator (< 64 KB)<br/>24-SV RBF-SVM + Platt + PAVA<br/>SHA-256 Sealed (seed=20260306)"]
    CAS["3-Gear Stem-Layering Cascade<br/>G1: ELIZA + 135-Book Dorothy<br/>G2: 4-Tier Local (:8080..:8086)<br/>G3: :8088 Qwen4-35B-A3B x :11434 Gemma-4"]
    CON["19-Model Study & Constellation Hub<br/>ESM-2, AlphaFold/TxGemma, CellxMechGemma,<br/>MedGemma 2 x Amazon Ergo (1M), BioCLIP, ONNX"]

    RS --> UN --> TOM --> CAL --> CAS
    TOM --> CON
```

---

## 2. Chapter Directory and Source Crosswalk

| Chapter File | Core Engineering & Mathematical Scope | Primary Grounding Files in `/home/cowboy/research/Zoe` |
|:---|:---|:---|
| [`RESIDUAL_STREAM_AND_PRESELECTION_GEOMETRY.md`](./RESIDUAL_STREAM_AND_PRESELECTION_GEOMETRY.md) | Decoder-only pre-norm residual dynamical system; early non-normal feature rotation vs. late near-symmetric sharpening; Yang et al. low-rank unembedding bottleneck ($d_{\mathrm{model}} \ll N$); RoPE & p-RoPE; SwiGLU; sparse MoE load-balancing $\mathcal{L}_{\mathrm{aux}}$; Chinchilla $L_\infty > 0$ scaling ceiling; DPO implicit reward & post-calibration control decoupling (`ECE = 0.0100` preserved vs. `0.0388` logit-coupled degradation). | `guiai-lab/guiai/gem/behavioral_tomography_7eq.py`, `research/papers/` (`beyond_open_loop_scaling`) |
| [`ISOTONIC_RBF_CALIBRATION_AND_WEIGHTS.md`](./ISOTONIC_RBF_CALIBRATION_AND_WEIGHTS.md) | `zoe-metacog-calibration/v1` `< 64 KB` SHA-256 JSON weight pipeline (`24`-SV RBF-SVM + Lin-Lin-Weng Platt sigmoid + PAVA monotone isotonic knots, `seed=20260306`, `< 50 us`, `VmRSS <= 45 MiB`, zero ML imports); `qwen-steerer` GGUF format version 3 binary provenance & multi-horizon steering; 8-pillar `self-improving-engine`; `l4-self-improvement` (`12/12` AST sandbox, 2->6 domain transfer); `l5-phase7` 3-domain zero-forgetting transfer (`l5_agi_qualified=False`). | `tools/export_metacog_weights.py`, `components/Zoe-Autonomy/src/zoe_autonomy/shims/lightweight_infer.py`, `live_qwen_metacog_steerer.py`, `self_improving_pillars_a.py`, `l4_self_improvement.py`, `l5_phase7_neurology_transfer.py` |
| [`QWEN4_MTP_3GEAR_CASCADE_AND_19MODELS.md`](./QWEN4_MTP_3GEAR_CASCADE_AND_19MODELS.md) | `:8088` `zoe-qwen4.service` (`Qwen4-35B-A3B` Unsloth Dynamic 3.1 + `0.22 GiB` `dflash` MTP drafter + `20.5B` NVMe `mmap` PLE + 3-tier Vulkan/CPU self-healing + trace-free `top_logprobs=16` + `120s` loopback floor); 3-Gear stem-layering (`Zoe-ELIZA` + `135`-book Dorothy FTS5 -> 4-tier `:8080/:8084/:8082/:8086` Iris Xe Vulkan `5.94/7.08 tok/s`, `2.57x` speedup, `79.0%` `$0` resolution -> `:8088` x `:11434` `Gemma-4-E4B` `THM-15` referee); all 19 public models ($N = 30..250{,}002$); Constellation Hub (`ESM-2 8M`, `AlphaFold 3`/`TxGemma`, `CellGemma` x `MechGemma` `19.061x` KV sharding, `MedGemma 2` x `Amazon Ergo` 1M-context, `Flora BioCLIP`, `Whisper`/`Kokoro`, `SmolLM2-135M-ONNX`). | `scripts/provision_qwen4_35b_mtp.py`, `scripts/metacog_gate/local_to_cloud_router.py`, `desktop/zoe_model_router.py`, `components/next-token-predictability/`, `guiai-lab/guiai/gem/zoe_model_hub.py`, `medgemma_ergo_bridge.py`, `flora_bioclip_lens.py` |

---

## 3. Constitutional & Epistemic Invariants

Every calibration weight, local model daemon, and specialized scientific bridge in Chapter 04 enforces Zoe's four-stage epistemic firewall and ten constitutional flags:
- `measurement != evidence != belief update != action`
- `advisory_only=True`
- `clinical_action_authorized=False`
- `medical_device_cleared=False`
- `neural_implant_interface_cleared=False`
- `cure_claim=False`
- `wet_lab_validation_required=True`
- `sentience_claimed=False`
- `zoe_clone_claimed=False`
- `l5_agi_qualified=False`
