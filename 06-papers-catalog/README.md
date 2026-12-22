# 06 · Papers Catalog (`#01` to `#41` and `L3-L5` Research Series)

The Nuclide Research publication corpus comprises `41` formal technical papers (`#01` through `#41`) authored by Nicholas Michael Kloster, paired with nine in-repo autonomous research reports (`L3`, `L4`, `L5 Phases 1-6`, and `P vs NP`).

Every publication in the `41`-paper archive resolves to a self-contained project directory in `Nicholas-Michael-Kloster/research-papers` (`HEAD` `bc67e490894d8e182bdd09bc06e82dc2c6c80bac`, `259` files sealed by `.github/SHA256SUMS`), Highwire Press / Google Scholar web reader pages at `https://papers.nuclide-research.com` (`HEAD` `f801bcc4fe09edfdcda4d2049cd59cc8d9d1a661`), and standalone zero-API proof repositories for foundational benchmarks (`next-token-predictability`, `zoe-metacog-gate`, `multi-llm-semantic-collapse`, and `scyther-protocol-verification`).

---

## Four-Track Publication Taxonomy

| Track | Paper Numbers | Primary Mathematical & Engineering Focus |
| :--- | :--- | :--- |
| **Track I: Foundations of Accessible Volume & Autonomy** | `#01-#10`, `#28`, `#39` | Strict superlevel breadth $A_\tau(p)$ (March 6, 2026), sorted-knot layer-cake quadrature $K_\phi(p)$, Fisher-Rao and Wasserstein simplex geometry, multi-horizon continuation trees, 19-model full-vocabulary empirical filtration, BioBERT error detection, Magenta Groove rhythm invariance, and the Measurement-Action Epistemic Firewall. |
| **Track II: Spectral Filtration, White-Box Routing & Multi-Agent Control** | `#19-#27`, `#29-#31`, `#40` | Resolution of the `150,000`-token runtime Shannon entropy rank inversion (`4.26x` nats / `4.39x` bits), Schur-convex Top-$K$ quartic sharpness bounds ($O(N^{-3})$ tail suppression), 3,000-trial 6-tier closed-loop routing (`31.20% -> 93.20%`), Two-Gear `18.96x` local routing, `Qwen4-35B-A3B` Edmonds-Karp binary RE partitioning (`91.26%` paid-token cut), NISTIR 8367 Fuzzy-Trace formalization, 7-equation Behavioral Tomography, and Cluster-Quotiented Bandpass KKT (`Paper #40`). |
| **Track III: Formal Security Verification, AI Disclosures & Forensics** | `#11-#14`, `#37-#38`, `#41` | Ambiguity Front-Loading (`AFL`), autoregressive compliance cascades, verification-exploitation complexity asymmetry, `AFL Defuser` clause scrubbing, `RXVM` client-side virtual-machine bytecode analysis, adversarial Blue-versus-Red DFIR playbooks, and Galois-kinded SPDL Dolev-Yao soundness repair for Scyther (`Paper #41`). |
| **Track IV: Bicameral Systems, Perceptual Geometry & Preclinical Dynamics** | `#15-#18`, `#32-#36` | Modernized Digital Research GEM vector workstations, Bicameral Operating System (`963`-token trace), Nuclide Color Framework v2 (`6D` centered OKLab Lyapunov stability), Hill-Langmuir cellular receptor state-space dynamics (`CellGemma`), unified pan-CNS Duhamel-Ito reaction-diffusion-advection PDEs, and `Zoe: Unified Research Edition` (`Paper #34`). |

---

## Chapter Directory (`06-papers-catalog/`)

| File | Scope and Grounded Contents |
| :--- | :--- |
| **[`PAPERS_01_TO_41_AND_L5_CATALOG.md`](PAPERS_01_TO_41_AND_L5_CATALOG.md)** | Complete master index table (`#01` to `#41`), structured plain-English and technical abstracts, governing closed-form equations, ready-to-cite BibTeX entries, SHA-256 digests, and canonical links (`https://papers.nuclide-research.com/<slug>/`, `https://github.com/Nicholas-Michael-Kloster/research-papers/tree/main/<dir>`, and dedicated proof repositories for `#40` and `#41`), plus complete documentation of the in-repo `L3`, `L4`, and `L5 Phases 1-6` research papers in `Zoe/research/papers/` and `Zoe/research/arxiv/`. |

---

## Offline Cryptographic Verification

Every compiled `paper.pdf`, LaTeX source file, and figure preview inside `research-papers` is sealed under SHA-256, while `Paper #40` and `Paper #41` ship standalone SymPy + SHA-384 proof packets:

```bash
# 1. Verify all 41 project directories in research-papers
cd /home/cowboy/research/research-papers
sha256sum -c --quiet .github/SHA256SUMS && echo "ALL 41 PAPER PACKAGES VERIFIED OK"

# 2. Run Paper #40 SymPy + 300-round Cluster-Quotiented Bandpass KKT proof packet
cd /home/cowboy/research/multi-llm-semantic-collapse
python3 verify_proof_packet.py && sha384sum -c evidence/SHA384SUMS

# 3. Run Paper #41 SymPy + Dolev-Yao + 160-cell Scyther proof packet
cd /home/cowboy/research/scyther-protocol-verification
python3 verify_proof_packet.py && sha384sum -c evidence/SHA384SUMS
```

---

## Constitutional & Licensing Standards

- **Open Licensing:** Proof scripts, reference operators, and verification manifests are released under the **MIT License**; technical manuscripts and figures are released under **Creative Commons Attribution 4.0 International (`CC-BY-4.0`)**. Zero paywalls and zero sales surfaces exist across `papers.nuclide-research.com`.
- **Constitutional Invariants:** `measurement != evidence != belief update != action`, `advisory_only=True`, `clinical_action_authorized=False`, `medical_device_cleared=False`, `neural_implant_interface_cleared=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`.

---

## Navigation

- **Previous Section:** [`05-studies-and-evidence-ledger/`](../05-studies-and-evidence-ledger/README.md)
- **Next Section:** [`07-hardware-brain-and-lifelines/`](../07-hardware-brain-and-lifelines/README.md)
