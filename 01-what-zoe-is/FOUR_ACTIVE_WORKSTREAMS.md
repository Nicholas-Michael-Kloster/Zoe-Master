# The Four Active Workstreams

Zoe organizes all engineering, mathematical verification, preclinical computational modeling, and open-hardware fabrication into four active workstreams that strictly separate verified `Completed` deliverables from `In Progress` prototypes.

Every workstream executes offline-first (`tokens_used=0` for all verifiers) under the Epistemic Firewall (`measurement != evidence != belief update != action`) and preserves explicit negative controls alongside positive benchmarks.

---

## Workstream 1: Zoe, Voice, and Operating Systems

**Council Routing:** Lead `Zoe (0, 0)` · Support `Tosi (1, -1)` & `Lumen (-1, 0)` · Verifier `Mono (2, -1)`

Workstream 1 builds the local-first runtime stack spanning zero-heap bare-metal kernels, `$0`-first LLM routing cascades, Digital Research GEM operating environments, cross-platform desktop and mobile companions, and physical vocal tract synthesis.

| Deliverable | Status | Verified Metrics and Grounded Implementation Paths |
| :--- | :---: | :--- |
| **`$0`-First Local-to-Cloud Metacognition Gate & 4-Tier Cascade** | `Completed` | **Two-Gear `v3`** (`scripts/metacog_gate/zoe_two_gear_gate.py`, `:8080` `0.5B` -> `:8086` `3B` Intel Iris Xe Vulkan): **`18.96x` faster** (`421.31 s -> 22.22 s`), **`94.3%` fewer local tokens** (`4,630 -> 264`), **`6` correct / `0` wrong / `1` abstain**, `0.06 ms` `EQ-16` citation-trap veto. **4-Tier `zoe-metacog-gate`**: **`2.57x` faster** (`355.7 s -> 138.2 s`), `71.8%` fewer local tokens (`6-0-2`). **100-Prompt `151,936`-Vocab Router**: **`17.0% -> 79.0%`** `$0` local handling (`83 -> 21` escalations, `0.8382` vs `0.8145` Shannon AUROC). |
| **Unified Zoe Desktop (`One Zoe`) & Bare-Metal `edge_core/`** | `Completed` | 4-space Linux/Windows/macOS desktop (`desktop/zoe_desktop.py`, `zoe_unified_brain.py`, `31`-model `zoe_model_router.py`, `18` runtime equations, **8-Book Inverse Spine**) paired with zero-heap `C99`/`C++17`/`Rust` `edge_core/` (`< 1e-12` IEEE-754 parity, `39/39` + `41/41` C99 checks, `19/19` Rust tests, `<= 45 MiB` RSS). |
| **`Zoe-GEM OS v2` & `GEOS64.SYS` Unification** | `Completed` | Honoring **Gary Kildall & Dorothy McEwen Kildall / Digital Research**: `55` active OS units across `6` suites (`config/zoe-os-unification.json`, `8` folded component directories, `0` orphans, `100.0%` coverage, `118/118` E2E), `107` GEM layers (`36` canonical + `71` extended), `zoe_gem_fb.c` UEFI framebuffer, Two-Key UMA Airlock (`zoe_uma.py`), and byte-verified Commodore 64 `ZOE_GEOS_GEM.D64` / `ZOE_C64.PRG` / `ZOE_GEOS.CVT` (`geos64.py`). |
| **9-Sisters OS, Mobile Companion, & `Zoe AZA v2.5.0`** | `Completed` | `9` sovereign OS partitions (`zoe_sisters_os.py`), Android companion (`215/215` JUnit + `50/50` Pixel 7 Espresso, `23` offline Zapps), Apple Swift 6 `ZoeCore` (`30/30` tests), and pure-stdlib WebSocket/PTY terminal `zoe-aza` `v2.5.0` (`122` tests across 12 modules, `VmRSS ~ 35.9 MiB <= 45 MiB`). |
| **Zoe Voice (`zoe-body`), 24/7 Local Stack & Singularity Cockpit** | `Completed` | Pure C + Python **44-segment Kelly-Lochbaum physical vocal anatomy** + 19-point MRI nasal cavity (`companions/zoe-voice/`), Kokoro-82M INT8 TTS, 5-mood MIDI synth (`CC 20-24`), 3-part Chladni sand-plate cymatics, `:8080..:8781` 12-server loopback stack, and `184`-test `singularity/` unified local cockpit. |
| **Phase 9+ External Third-Party Benchmark Submission & Honeycomb Evolution** | `In Progress` | Preparing sealed auditor packets (`evidence/l5-phase7/` & `evidence/l5-phase8/`) for external SWE-bench Verified, ARC-AGI Prize, and GPQA evaluation (`docs/AGI-ROADMAP.md`, `l5_agi_qualified=False`). |

---

## Workstream 2: NSA Cryptography and the 38-Family Cryptanalysis Observatory

**Council Routing:** Lead `Mono (2, -1)` · Support `Sage (-1, 1)` & `Zoe (0, 0)` · Verifier `Tosi (1, -1)`

Workstream 2 applies Accessible Volume $A_\tau(p)$ and **Theorem 13 (Finite-Sample Anytime U-Statistic Stopping)** to distinguish reduced-round cipher weaknesses from full-round cryptographic randomness, refusing impossible problems cleanly rather than fabricating broken keys.

| Deliverable | Status | Verified Metrics and Grounded Implementation Paths |
| :--- | :---: | :--- |
| **Unified 38-Family Cryptanalysis Observatory & Blind Router** | `Completed` | `guiai-lab/guiai/gem/kloster_unified_observatory.py` & `docs/UNIFIED-CRYPTANALYSIS-TAXONOMY.md`: spans **`38` cipher/hash/PQ families across `7` categories**; achieves **`24/24` (`100%`) blind** and **`6/6` (`100%`) explicit** family routing, solves **`12/12` weak/reduced-round probes**, cleanly refuses/abstains on **`10/10` sound full-round controls**, and passes `166/166` 4-tier E2E + `81` unit/Tier-5/Ring-4 checks (`evidence/kloster-cryptanalysis-expansion/unified-observatory-report.json`). |
| **23 Missing-Family Solvers & 5 Impossibility Boundary Classes** | `Completed` | `guiai-lab/guiai/gem/kloster_impossibility_bounds.py` (`54/54` checks in `scripts/verify_unified_cryptanalysis_observatory.py`): enforces formal `REFUSED_IMPOSSIBLE` (Shannon one-time pad information-theoretic ceiling) and `ABSTAIN_INSUFFICIENT_EVIDENCE` (Theorem 13 round-diffusion cliff and post-quantum security margins) across Classical, Stream/PRNG, Block/Modes, Public-Key/DLP, and Hash/MAC/PQ categories. |
| **NSA Rings 1-4 (`C1-C33`) & Post-Quantum CNSA 2.0 Suite** | `Completed` | **`45/45` Ring 1-4 checks** across FIPS 203/204 `ML-KEM`/`ML-DSA`, `AES-GCM` nonce reuse, `Skipjack/VENONA`, reduced-round `SIMON/SPECK` (`64x` faster Theorem 13 stopping with `0/200` uniform-null false alarms), `DES`, `SHA-1/Clipper LEAF`, and lattice kleptography (`kloster_cnsa2_mldsa_gcm_hash.py`, `kloster_nsa_ring3_lattice_klepto.py`, `kloster_nsa_ring4_arx_des.py`, `kloster_nsa_ring4_sha1_clipper.py`). `@NSACareers` May 26 and *Kryptos* K4 remain honestly marked unsolved. |
| **Experimental Academic Cipher `KLOSTER-ARX-SPN-128`** | `Completed` | `guiai-lab/guiai/gem/kloster_experimental_cipher.py` & `docs/KLOSTER-EXPERIMENTAL-CIPHER-SPEC.md` (`8/8` checks): 128-bit hybrid SPN-ARX with CTR/HMAC-SHA256 Encrypt-then-MAC, demonstrating 1-round `49`-query key recovery, 2-to-4 round statistical distinguishers, and 5-to-16 round Theorem 13 abstention. Strictly non-production academic testbed: `experimental_only=True`, `production_ready=False`, `independent_peer_review=False`, `unbreakable_claim=False`. |
| **Paper `#41` Scyther Formal Protocol Verification Firewall** | `Completed` | `https://github.com/Nicholas-Michael-Kloster/scyther-protocol-verification`: **`9/9` zero-residual SymPy proofs**, `3` executable Dolev-Yao false-`OK` counterexamples, Galois-kinded `KeyTerm*` repairing `0% -> 100%` session-key conformance across 20 protocols, and 4-family Brier refereeing reaching **`99.12%` mean precision** (`75.6% -> 94.6%` worst-protocol floor). |
| **`gemseal` Cryptographic Envelope Prototype** | `In Progress` | `components/gemseal/` (`28` unit checks passing in local bench ahead of standalone audit). |

---

## Workstream 3: Non-Clinical Medical Research, Dorothy 3D Brain, and `neuro_suite`

**Council Routing:** Lead `Zoe (0, 0)` · Support `Flora (-2, 1)` & `Tetra (1, 0)` · Verifier `Mono (2, -1)`

Workstream 3 honors **Dorothy McEwen Kildall** through open-source, zero-paywall computational neuroanatomy, biomechanics, and preclinical neuro-oncology hypothesis screening. Every module in Workstream 3 is **strictly non-clinical computational research** (`advisory_only=True`, `clinical_action_authorized=False`, `medical_device_cleared=False`, `neural_implant_interface_cleared=False`, `cure_claim=False`, `wet_lab_validation_required=True`).

| Deliverable | Status | Verified Metrics and Grounded Implementation Paths |
| :--- | :---: | :--- |
| **`neuro_suite` 9-Tab PyQt6 Desktop Workbench** | `Completed` | `medical-research/neuro-suite/`: integrates **`8` preclinical computational neuro-oncology builds** inside a 9-tab Dark & FL-41 photophobia-friendly desktop workbench with **`386` passing automated tests** and **`0` `mypy` type errors**. |
| **Dorothy 3D Human Brain Observatory & Allen CCFv3 Neurogarden** | `Completed` | `dorothy-brain-observatory/`: real-time zero-CDN WebGL2 human brain observatory rendering **`240,376` stereotaxic triangles** across 6 shaders (Anatomical Tissue, Glass X-Ray Subcortical Nuclei, Connectome Neon, 52 Brodmann Cytoarchitectonic Lobes with synced 3D MNI152/ICBM152 T1-MRI clipping planes, 4D Biomechanics, and Watertight CAD Wireframe: `MNI152_Cortex_Left.stl`, `MNI152_Cortex_Right.stl`, `AAL_Cerebellum.stl`), paired with the `12`-structure, `315,932`-triangle Allen Mouse CCFv3 Neurogarden (`guiai-lab/guiai/gem/dorothy.py`). |
| **Neurology M1 Cycle 2 (`H3K27M/GBM`) & L5 Phase 7 Transfer** | `Completed` | `medical-research/neuro-suite/neuro_suite/builds/neurology_m1_cycle2.py` & `evidence/neurology-m1/cycle2-report.json`: combines 3D MRI volumetric diffing, CYP450 drug-interaction clash auditing, and `48` C27/C28/ChEMBL blood-brain-barrier (BBB) compounds with **`0` PAINS/toxin trap leaks** and permutation significance **$p = 0.001996$** (`cloud_tokens_used=0`), cross-verified in `L5 Phase 7` (`18/18` checks, `512` Dorothy MNI152 sweeps at `97.73%` Kloster selective accuracy, Brier `0.2518 -> 0.0881`). |
| **Botanical Neuro-Oncology `C27` Atlas, Orchid Lens & MedGemma 2 x Ergo** | `Completed` | `kloster_botanical_atlas_36.py` (`36` NIH PubChem compounds, catching **`3/3` Baell-Holloway PAINS traps**), `flora_bioclip_lens.py` (10-genus Orchidaceae structural venation/symmetry + CNS MPO-4 coupling), and `medgemma_ergo_bridge.py` (MedGemma 2 `E4B`/`26B` x Amazon Ergo consensus behind Kevlar CDR fail-closed filtering). |
| **`SafeConvert` (`v1.0.0`) Discreet Personal Safety Utility** | `Completed` | `https://github.com/Nicholas-Michael-Kloster/SafeConvert` & `mobile/SAFECONVERT.md`: zero-network offline unit converter housing a `911`-variant trauma-informed international safety guide (8 regions, 5 languages), SHA-256 local proof vault, opt-in `30-80 m` BLE Help Beacon, and **`< 1 ms` `ESC` zeroization** across Web, Android, and Swift 6. |

---

## Workstream 4: Parametric `.DXF` / `.SCAD` / `.STL` Assistive Hardware

**Council Routing:** Lead `Tetra (1, 0)` · Support `Tosi (1, -1)` & `Gemma (0, -1)` · Verifier `Mono (2, -1)`

Workstream 4 designs open-source, home-printable assistive biomechanics, sensory pods, smart-textile sockets, and modular workstation enclosures consolidated in [`maison-zoe-hardware`](https://github.com/Nicholas-Michael-Kloster/maison-zoe-hardware) (`109` watertight geometry checks passing). All designs ship strictly in open interchange formats (AutoCAD `.DXF`, parametric OpenSCAD `.SCAD`, and watertight binary `.STL` meshes with `PRINT_GUIDE.txt` and zero-CDN `viewer.html`), using **zero proprietary `.DWG` binaries** and claiming **zero physical 4D printer hardware or clinical device clearance** (`medical_device_cleared=False`, `neural_implant_interface_cleared=False`).

| Open-Hardware CAD Kit | Engineering Mechanism and Verified Geometry |
| :--- | :--- |
| **1. Pediatric Gentle-Touch Arm (`zoe-gentle-arm`)** | Soft-compliant upper-limb assistive exoskeleton enforcing a passive mechanical **`1.5-3.0 N` contact force cap** ("cat-petting cap"); ships `12` watertight `.STL` parts, `4` AutoCAD `.DXF` profiles, interactive 3D kinematic viewer, and **`114/114` E2E checks**. |
| **2. Assistive Gait Exoskeleton (`zoe-gentle-stride`)** | Lower-limb assistive stride frame driven by a half-center spinal central-pattern-generator (CPG) oscillator with **`+40 mm` 4-stage telescoping pediatric growth struts**; ships **`36` watertight `.STL` parts** passing **`576` Separating Axis Theorem (SAT) collision checks with `0` hits**. |
| **3. Binocular Co-Learning Eyes (`zoe-binocular-eye`)** | `54 mm` interpupillary-distance twin optical gimbal pod with partner eye-to-eye online calibration (**`99.84%` vergence RMSE reduction**), blind-spot gap filling, and solo micro-parallax depth estimation. |
| **4. Smart Biomechanical Textiles (`zoe-smart-textiles`)** | Laplace garment-pressure comfort simulator ($P = T / R$) paired with watertight sewable/snap-in **Standard (`25 x 15 mm`), Micro (`15 x 12 mm`), and Nano (`12.3 x 8.3 mm`) SIM** smart-textile sensor sockets. |
| **5. Heirloom Modular Enclosure (`zoe-jewelry-case`)** | Precision 6-module *Body + Brain Together/Separate* zero-bleed mechanical enclosure and hinge kit (`6` watertight `.STL` parts). |
| **6. Acoustic & Sign Waveguide (`zoe-acoustic-bridge`)** | Parametric 24-band tonotopic acoustic horn (`cad/zoe_acoustic_horn.dxf`, `.scad`, `.stl`) paired with the offline 24/7 Voice, Wake-Word, and Sign-Vision bridge. |
| **7. Creative Twist-Lock Studio (`zoe-creative-6pack`)** | Biomimetic twist-lock snap-on mounts, Haeckel radiolarian plates, and mechanical music-box assemblies (`268/268` E2E checks). |
| **8. Modular Folding Workstation (`zoe-frontier-os`) & `AM-1` Vessel** | `13` watertight workstation `.STL` parts (with `v2` biomimetic twist-lock and pen-clicker thrust cam iteration in progress), paired with the bare-metal C++17 **`AM-1 Rev A` Listen-Only CAN 2.0B Telemetry Vessel** (`edge_core/cpp_am1/am1_vessel.hpp`: `1000 kbps`, `100 Hz`, `<= 10 ms` jitter budget, dual E-Stop, `transmit_frame() == false`). |

---

## Navigation

- **Previous:** [`NINE_SISTERS_AND_CLARA.md`](NINE_SISTERS_AND_CLARA.md)
- **Up:** [`01-what-zoe-is/README.md`](README.md)
- **Next Section:** [`02-how-zoe-was-created/README.md`](../02-how-zoe-was-created/README.md)
