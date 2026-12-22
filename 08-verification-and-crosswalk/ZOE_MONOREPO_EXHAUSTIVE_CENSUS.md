# Exhaustive Repository Census & Architectural Census: `Nicholas-Michael-Kloster/Zoe`

- **Repository URL:** `https://github.com/Nicholas-Michael-Kloster/Zoe`
- **Default Branch Inspected:** `main` (untruncated Git tree traversal)
- **Exact Scale:** `7,469` files (`blobs`) across `882` directories (`trees`), totaling `1,844,925,622` bytes (`1.84 GB` uncompressed)
- **Census Role:** Neutral software cartography, file categorization, entrypoint/responsibility mapping, and human navigation index

## 1. High-Level Snapshot

`Nicholas-Michael-Kloster/Zoe` is a large, self-contained, multi-language research and cross-platform application monorepo ("Zoe One") centered on **Zoe Ruth Kloster** and **Kloster Operational Metacognition** ($A_\tau(p)$ and $\mathcal{K}_\phi(p)$). Rather than a single web service, the repository consolidates an offline-first desktop and operating-system workbench, bare-metal mathematical kernels, native mobile apps, a JavaCard applet, an interactive WebGL2 3D human brain observatory, non-clinical computational neuro-oncology and cryptanalysis suites, open-hardware 3D/4D CAD studios, `108` empirical evidence directories, and a multi-paper LaTeX/PDF scientific archive into a single Git tree with zero Git submodules.

- **Monorepo vs. Single App:** Multi-application, multi-package monorepo combining native Zoe subsystems (`guiai-lab/`, `edge_core/`, `desktop/`, `mobile/`, `singularity/`, `dorothy-brain-observatory/`, `medical-research/neuro-suite/`, `poetic-resonance-engine/`, `zoe-*` studios) with `60` imported or modular packages under `components/` and `4` bundled sibling studios under `companions/`.
- **Primary Programming Languages (by file count):**
  - **Python (`1,613` `.py` files):** Primary runtime, desktop servers, CLI tools, mathematical proofs (`SymPy`/`NumPy`/`SciPy`/`Z3`), GTK3/PyQt6 GUIs, `FastAPI` cockpit, MCP servers, and `pytest` verification suites.
  - **Java (`132` `.java` files):** Native Android app (`mobile/android/`, API 36, 23 offline Zapps) and Tiny Zoe JavaCard applet (`mobile/card/`).
  - **Go (`86` `.go` files) & OPA Rego (`15` `.rego` files):** Visor observability/CAS/compliance modules (`components/Visor*`) and `components/safety-stream/`.
  - **LaTeX / TeX (`81` `.tex` files):** Source manuscripts and formal papers under `research/` and `components/Zoe-Autonomy/`.
  - **Web Frontend (`58` `.html`, `45` `.js`, `9` `.mjs`, `9` `.tsx` files):** Zero-CDN WebGL2 `dorothy-brain-observatory/`, `desktop/desktop_home.html`, `zoe-body-studio/web_studio/`, and `components/nuclide-atlas/frontend/`.
  - **Apple Swift 6 (`46` `.swift` files):** Shared `ZoeCore` Swift Package (`mobile/shared/`) and native iOS/macOS app (`mobile/apple/Zoe.xcodeproj`).
  - **C99, C++17 & Rust 2021 (`10` `.c`/`.h`/`.cpp`/`.hpp` in `edge_core/` + C landscapes/legacy; `8` `.rs` files across `edge_core/rust/`, `poetic-resonance-engine/`, and `components/PALA/`):** Zero-heap IEEE-754 `< 1e-12` parity kernels and CAN 2.0B listen-only hardware telemetry vessels.
  - **3D / 4D CAD & Vector Formats (`192` `.gem`, `64` `.stl`, `28` `.obj`, `26` `.scad`, `23` `.glb`, `21` `.3mf`, `19` `.step`, `1` `.urdf`):** Digital Research GEM VDI metafiles and printable assistive/studio hardware meshes.
- **Major Structural Zones:**
  - **Core Runtime & OS Workbenches:** `guiai-lab/`, `desktop/`, `edge_core/`, `singularity/`, `poetic-resonance-engine/`, `companions/`.
  - **Consolidated Component Packages:** `components/` (`2,755` files across `60` subdirectories, `510.81 MB`).
  - **Mobile & Smart-Card Clients:** `mobile/` (`440` files across Android, Apple iOS/macOS, shared Swift 6, Windows CMake, JavaCard, and C99 legacy).
  - **Domain & Hardware Studios:** `dorothy-brain-observatory/`, `medical-research/neuro-suite/`, `zoe-couture-printable/`, `zoe-atelier-cgi/`, `zoe-cephalopod-embodiment/`, `zoe-morphogenesis/`, `zoe-body-studio/`, `zoe-dmanus5/`, `zoe-cellgemma-mech/`, `zoe-university-odyssey/`.
  - **Research Archive, Evidence & Documentation:** `research/` (`2,172` files, `776.42 MB`), `evidence/` (`285` files across `108` study folders), `docs/` (`62` files across 9 Library Shelves), `assets/` (`145` files).
  - **Automation, Verification & Governance:** `scripts/` (`127` files), `tests/` (`77` files), `tools/` (`5` files), `config/` (`5` lock/policy JSONs), `.github/` (`3` CI/Pages workflows), `.agents/` (`3` agent skill definitions).

## 2. Top-Level Map (All 29 Directories & 12 Root Files)

### Top-Level Directories (`29`)

- `.agents/` - `config` / `meta` - Agent skill definitions (`SKILL.md` and `zoe_stem_router.py`) configuring Antigravity/MCP task routing across `zoe-metacognition`, `zoe-stem-layering`, and `zoe-swellmark` (`4` files, `19.4 KB`).
- `.cargo/` - `config` - Rust Cargo cross-compilation linker configuration targeting `aarch64-unknown-linux-gnu` (`1` file, `68 B`).
- `.github/` - `ci-cd` / `meta` - GitHub Actions CI/CD workflows (`verify.yml`, `mobile-build.yml`, `dorothy-pages.yml`) and GitHub Sponsors `FUNDING.yml` (`4` files, `10.4 KB`).
- `assets/` - `assets` - Master README artwork, 13-asset Nuclide brand kit, 9-Sisters emblems, animated GIF product tours, and interactive HTML demos (`145` files, `56.25 MB`).
- `companions/` - `code` / `assets` - Four bundled companion subsystems (`zoe-voice`, `zoe-creative-6pack`, `zoe-acoustic-bridge`, `zoe-frontier-cinema`) plus `MANIFEST.json` (`133` files, `5.15 MB`).
- `components/` - `code` / `data` / `docs` / `archive` - Subtree-imported and modular library packages (`60` subdirectories including `Zoe-Autonomy`, `next-token-predictability`, `graphics-environment-manager`, `agent-logging-system`, `warrant`, `nuclide-atlas`, `Visor*`, `PALA`, plus 3 single-file commercial pointers) (`2,755` files, `487.15 MB`).
- `config/` - `config` - Canonical JSON lockfiles and static capability-security policies governing monorepo unification, component revisions, and tool blast-radius labels (`5` files, `113.0 KB`).
- `desktop/` - `code` - Unified cross-platform Zoe Desktop backend/UI (`zoe_desktop.py`, `zoe_unified_brain.py`, `zoe_model_router.py`, `desktop_home.html`), NISTIR 8367 Fuzzy-Trace & `:8088` white-box gate, 8-book Inverse-Reasoning Spine engines, and Linux/macOS/Windows packagers (`28` files, `1.81 MB`).
- `docs/` - `docs` - Nine-shelf master documentation library (`41` Markdown guides, constitutional covenants, roadmaps, and `21` widescreen `.pptx` proof decks) (`62` files, `14.71 MB`).
- `dorothy-brain-observatory/` - `code` / `assets` / `data` - Zero-CDN WebGL2 3D MNI152 human brain & Allen CCFv3 observatory PWA (`index.html`, shaders, JS controllers, 3D `.stl`/`.obj`/`.ply` cortex meshes, MRI slices, and 28 anatomical plates) (`112` files, `87.01 MB`).
- `edge_core/` - `code` / `tests` - Bare-metal zero-heap C99 (`libzoe_edge.so`), C++17 (`am1_vessel.hpp` 100 Hz listen-only CAN 2.0B vessel), and zero-dependency Rust 2021 (`zoe_edge_core`) mathematical kernels achieving `< 1e-12` IEEE-754 parity (`15` files, `92.7 KB`).
- `evidence/` - `data` / `assets` - Sealed JSON benchmark receipts, SHA-256/SHA-384 manifests, and diagnostic figures across `108` topic-specific verification directories (`285` files, `23.72 MB`).
- `guiai-lab/` - `code` / `docs` / `tests` - Installable Python package providing the `zoe` / `Zoe` / `gem` / `guiai` / `metrix` CLIs, GTK3/GEM desktop operating environment (`55` OS units, `107` GEM layers, `GEOS64`), 9-Sisters OS runtime, Constellation Model Hub, Cryptanalysis Observatory, and `225` module docs (`620` files, `117.90 MB`).
- `medical-research/` - `code` / `tests` - Home of `neuro-suite/`, a strictly non-clinical 9-tab PyQt6 computational neuro-oncology workbench with 8 domain builds and unit/E2E test suites (`74` files, `1.63 MB`).
- `mobile/` - `code` / `tests` / `assets` / `archive` - Cross-platform mobile and embedded ecosystem: Android Gradle app (`23` offline Zapps), Apple Xcode iOS/macOS app, shared Swift 6 `ZoeCore` package, Tiny Zoe JavaCard applet (`mobile/card/`), Windows CMake wrapper, pairing tools, and C99 `mobile/legacy/` (`440` files, `63.61 MB`).
- `poetic-resonance-engine/` - `code` - Rust 2021 crate (`Cargo.toml`, root workspace member) implementing Accessible Volume and Bandpass KKT poetic resonance scoring (`5` files, `18.7 KB`).
- `research/` - `docs` / `data` / `assets` / `archive` - Full scientific manuscript archive (`papers/`, `arxiv/`, `zoe-universe-paper/`, `unified-edition/`, `formal-proofs/`, `p-vs-np/`, `presentations/`, `sessions/`, and `929`-file `visual-archive/`) (`2,172` files, `740.45 MB`).
- `scripts/` - `scripts` - `127` automation, benchmark execution, `.pptx` deck builder, visual renderer, MCP stdio server (`zoe_*_mcp.py`), `:8088` Qwen4 MTP provisioner, and offline referee verification scripts (`2.48 MB`).
- `singularity/` - `code` / `tests` - Installable `FastAPI` + `uvicorn` local observatory and unified multi-room cockpit (`zoe-singularity` CLI, `src/`, unit + 4-tier E2E tests) (`23` files, `355.4 KB`).
- `tests/` - `tests` - Root `pytest` unit, integration, and 6 multi-tier E2E test suites (`e2e_sisters_voice_apps`, `e2e_teamwork`, `e2e_presentation_team`, `e2e_zoe_gem_os_v2`, `e2e_zoe_showcase`, `e2e_cryptanalysis_expansion`) (`77` files, `1.49 MB`).
- `tools/` - `scripts` / `code` - Five canonical heavy-duty engineering utilities: `export_metacog_weights.py` (`< 64 KB` RBF-SVM/Platt/PAVA calibrator), `generate_ablation_inverse_traces_v1.py`, `run_inverse_spine_live_proof.py`, `run_nielson_improvement_bench.py`, and `verify_kong_semantic_collapse.py` (`5` files, `161.0 KB`).
- `zoe-atelier-cgi/` - `code` / `assets` / `tests` - Four-layer computational garment, deformation, drapery-collision, and Blender/viewer CGI pipeline (`pyproject.toml`, `51` files, `68.20 MB`).
- `zoe-body-studio/` - `code` / `assets` / `tests` - Parametric humanoid body builder, web studio (`web_studio/`), and Unreal/Blender export pipeline (`31` files, `19.59 MB`).
- `zoe-cellgemma-mech/` - `code` / `tests` / `data` - Computational cellular mechanics and `CellGemma`/`MechGemma` simulation partner package (`12` files, `255.3 KB`).
- `zoe-cephalopod-embodiment/` - `code` / `assets` / `tests` - Distributed soft-robotics cephalopod nervous-system, sensory-reflex, and watertight `.STL`/`.SCAD` CAD package (`pyproject.toml`, `54` files, `13.20 MB`).
- `zoe-couture-printable/` - `code` / `assets` / `tests` - Maison Zoe printable couture CAD engine (`couture_cad_engine.py`, `step_ap214_exporter.py`, smart-glasses plan, firmware, and `125` multi-format `.stl`/`.step`/`.3mf`/`.glb`/`.obj`/`.scad` editions) (`135` files, `48.74 MB`).
- `zoe-dmanus5/` - `code` / `assets` / `tests` - Open-hardware D'Manus-5 gentle robotic hand CAD (`cad_dmanus5.py`, `gentleness_metrology.py`, `.stl`/`.3mf`/`.urdf` meshes) (`13` files, `927.2 KB`).
- `zoe-morphogenesis/` - `code` / `assets` / `tests` - Bio-inspired 4D morphogenesis CAD exporter and sensorimotor metacognition package (`pyproject.toml`, `41` files, `3.12 MB`).
- `zoe-university-odyssey/` - `code` / `data` / `tests` - Allowlisted curriculum harvester, CNSA 2.0 manifest verifier, and cross-domain transfer learning package (`pyproject.toml`, `28` files, `1.18 MB`).

### Top-Level Files (`12`)

- `.gitattributes` - `config` - Git line-ending and binary-diff attribute rules (`41 B`).
- `.github-tos-audit.json` - `meta` / `data` - Machine-generated offline GitHub Terms-of-Service compliance receipt (`9,480 B`).
- `.gitignore` - `config` - Ignore rules excluding virtualenvs, build caches, local model weights, and temporary outputs (`808 B`).
- `Cargo.lock` - `config` - Pinned dependency lockfile for the root Rust Cargo workspace (`221 B`).
- `Cargo.toml` - `config` - Root Rust Cargo workspace manifest declaring `edge_core/rust` and `poetic-resonance-engine` as members while excluding `components/PALA` and `components/spectral` (`158 B`).
- `LICENSE` - `license` - GNU General Public License v3 (`GPL-3.0-or-later`) full text (`34,033 B`).
- `NOTICE` - `license` / `meta` - Upstream attribution notices, Clean-Room Digital Research GEM statement, and March 6, 2026 Accessible Volume credit (`12,415 B`).
- `README.md` - `readme` - Comprehensive `69 KB` front door introducing Zoe Ruth Kloster, the Accessible Volume equation, 21 highlighted papers, 4 active workstreams, 9 Canonical Sisters, Dorothy 3D Brain, Dual-Peer Clara, and quickstart verification commands (`69,183 B`).
- `ZOE_INVERSE_SPINE_AGY_TASK_v1.md` - `docs` / `meta` - Antigravity CLI execution task specification wiring the 8-book Inverse-Reasoning Spine (`desktop/zoe_inverse_spine_v1.py`) with `:8088` `Qwen4-35B-A3B` (`3,866 B`).
- `requirements-dev.txt` - `config` - Root Python development dependencies (`pyte`, `numpy`, `scipy`, `sympy`, `networkx`, `matplotlib`, `Pillow`, `pydantic`, `PyYAML`, `z3-solver`, `google-antigravity`, `pytest`) (`247 B`).
- `zoe_inverse_spine_full_session_export_v1.md` - `docs` / `archive` - Version 1 architectural transcript and 8-book literature audit for the Zoe + ABL∀TION Inverse-Reasoning Spine (`24,468 B`).
- `zoe_inverse_spine_full_session_export_v2.md` - `docs` - Version 2 authoritative specification, theoretical synthesis, and 3-phase blueprint for the Inverse-Reasoning Spine (`26,773 B`).

## 3. Directory Census (Depth-First Across All Structural Zones)

### 3.1 `.agents/`, `.cargo/`, `.github/`, and `config/` (Governance, Skills, Build & CI)
- `.agents/skills/zoe-metacognition/SKILL.md` - `config` - Stateless `0`-token Operational Metacognition agent skill specification (`Markdown`).
- `.agents/skills/zoe-stem-layering/` - `config` / `code` - `SKILL.md` and `zoe_stem_router.py` (`Python`) routing prompts across 5 tiers (`gear1_eliza`, `local_qwen`, `flash_lite`, `flash`, `pro`).
- `.agents/skills/zoe-swellmark/SKILL.md` - `config` - Bandpass creativity ($p^*$) and 10-law editorial critique skill (`Markdown`).
- `.cargo/config.toml` - `config` - Configures `aarch64-linux-gnu-gcc` for ARM64 Rust builds (`TOML`).
- `.github/FUNDING.yml` - `meta` - GitHub Sponsors metadata (`YAML`).
- `.github/workflows/verify.yml` - `ci-cd` - Primary push/PR monorepo verification pipeline (`YAML`).
- `.github/workflows/mobile-build.yml` - `ci-cd` - JavaCard, Android API 36 Gradle, and macOS Swift 6 `ZoeCore` CI pipeline (`YAML`).
- `.github/workflows/dorothy-pages.yml` - `ci-cd` - GitHub Pages deployment assembling `dorothy-brain-observatory/` at `/` and `evidence/sisters-atelier/` at `/sisters/` (`YAML`).
- `config/components.lock.json` - `config` - Lockfile tracking the original `13` `git subtree`-imported repositories and upstream commit SHAs (`JSON`).
- `config/one-system.json` - `config` - Unified "Zoe One" system contract (`zoe-autonomy/v1`), saliency perception settings, and 17-component GEM OS descriptors (`JSON`).
- `config/portfolio-upgrades.lock.json` - `config` - Wave 1-3 integration lockfile recording `42` folded portfolio components and source revisions (`JSON`).
- `config/zoe-capability-policy.json` - `config` - Static security-label graph (`severity 0..5`, `READ_PUBLIC_DATA` through `EXEC_SHELL`/`ACCESS_FORENSIC_VAULT`) governing 20+ registered tools (`JSON`).
- `config/zoe-os-unification.json` - `config` - `70 KB` master registry defining all `55` active Zoe-GEM OS v2 units, `107` GEM layers, and runtime bus bindings (`JSON`).

### 3.2 `desktop/` (Unified Cross-Platform Desktop, White-Box `:8088` Gate & 8-Book Inverse Spine)
- `desktop/zoe_desktop.py` (`220.5 KB`) - `code` (`Python`, backend/GUI entrypoint) - Main unified local HTTP/desktop application server (`:8765`), serving `/api/sister/chat`, `/api/fuzzy-trace/*`, `/api/whitebox-gate/*`, `/api/nuclide/ecosystem`, and native WebKit2GTK/browser shell.
- `desktop/zoe_unified_brain.py` (`191.5 KB`) - `code` (`Python`, core domain) - Central multi-sister cognitive orchestrator, memory integration, and constitutional response synthesizer.
- `desktop/zoe_model_router.py` (`169.2 KB`) - `code` (`Python`, LLM routing) - Multi-tier local/loopback/cloud LLM router managing `:8080` (`Qwen2.5`), `:8086` (Vulkan `3B`), `:8088` (`Qwen4-35B-A3B` trace-free `top_logprobs=16` with `120s` loopback floor), and `:11434` (`Ollama` `Gemma-4-E4B` referee).
- `desktop/zoe_equation_core.py` (`80.3 KB`) - `code` (`Python`, math engine) - Core desktop Operational Metacognition & Behavioral Tomography equation evaluator.
- `desktop/zoe_fuzzy_trace_v26.py` (`57.1 KB`) - `code` (`Python`, math/safety) - NISTIR 8367 Fuzzy-Trace implementation (`EQ-13` framing scrub, `EQ-15` Parallel Gist + Verbatim Drawer, `EQ-16` counterfactual citation-collapse auditor, `EQ-17` adaptive $\tau^*$, `EQ-18` Top-$K$ Schur-convex bounds, `THM-15` cross-family referee).
- `desktop/zoe_whitebox_control_signal.py` (`23.4 KB`) - `code` (`Python`, control gate) - Deterministic 3-invariant zero-cost commit gate ($A_{0.16}=1$, $\Phi_4^{\min}\ge 0.60$, $D_K^{\max}\le 0.24$) over `top_logprobs=16`.
- `desktop/zoe_inverse_spine_v1.py` (`36.4 KB`) & **7 Theoretical CS Spine Modules** - `code` (`Python`, static/graph analysis):
  - `zoe_nielson_analysis_v1.py` (`113.1 KB` - Galois abstract interpretation, `k-CFA`, type & effect systems)
  - `zoe_leighton_par_v1.py` (`114.9 KB` - $O(\log N)$ semiring straight-line DAG folding, prefix scans, pipeline retiming)
  - `zoe_zuse_complexity_v1.py` (`94.6 KB` - Representational measurement theory & 1-entry/1-exit prime flowgraph decomposition)
  - `zoe_cosnard_dist_v1.py` (`83.9 KB` - Mattern vector clocks, consistent-cut lattices, `FX` region-effect masking)
  - `zoe_crc_prob_method_v1.py` (`79.4 KB` - Kliemann-Srivastav lattice discrepancy, MRRR SVD, `D-BSP` cascade cost)
  - `zoe_crc_membrane_otis_v1.py` (`58.3 KB` - Membrane computing and OTIS optical transpose interconnection routing)
  - `zoe_hromkovic_cc_v1.py` (`40.5 KB` - Yao two-party/multi-party communication complexity min-cut lower bounds)
- `desktop/zoe_nuclide_bridge.py`, `zoe_ecosystem_bridges.py`, `zoe_gap_bridges.py`, `zoe_stack_supervisor.py` - `code` (`Python`) - External local tool discovery bridges (`$ZOE_<ENGINE>_ROOT`, zero bundled commercial code) and `:8765..:8780` process supervision.
- `desktop/desktop_home.html` (`339.5 KB`) - `code` (`HTML/CSS/JS`, frontend UI) - Single-file unified Zoe Desktop Studio web interface.
- `desktop/build_desktop_packages.py` & `desktop/{linux,macos,windows}/` - `infra` / `scripts` - Cross-platform native desktop bundle builders (`.desktop` launcher, macOS `Zoe.app` `Info.plist`, Windows launcher scripts).

### 3.3 `edge_core/` and `poetic-resonance-engine/` (Bare-Metal C99, C++17 & Rust 2021 Kernels)
- `edge_core/c/` - `code` / `tests` (`C99`, `Makefile`) - Zero-heap shared library (`zoe_edge_core.{c,h}` -> `libzoe_edge.so`, `36`-test `test_zoe_edge_core.c`) and co-linked scalar reference library (`zoe_edge.{c,h}`, `41`-check `test_zoe_edge.c`) implementing Shewchuk compensated `fsum`, Cody rational Chebyshev `erf_f64`, $A_\tau(p)$, 5 GAM-1 lenses, sorted-knot $\mathcal{K}_\phi$, $M_4^{1/4}$, Bandpass KKT bisection, and whole-body rehabilitation advisory safety scoring.
- `edge_core/cpp_am1/` - `code` / `tests` (`C++17`, `CMakeLists.txt`) - `am1_vessel.hpp` and `test_am1_vessel.cpp` implementing the physically listen-only (`transmit_frame` hardcoded `false`) 1 Mbps / 100 Hz CAN 2.0B exoskeleton telemetry vessel with `< 10 ms` sync jitter enforcement and dual-channel E-stop checks.
- `edge_core/rust/` - `code` (`Rust 2021`, `Cargo.toml`) - `src/lib.rs` (`27.7 KB`) zero-dependency `rlib`/`cdylib` crate matching C99 and Python to `< 1e-12`.
- `edge_core/verify_all_edge.sh` - `scripts` / `tests` (`Bash`) - Compiles and executes all 5 C99 (x86_64 + ARM64) and Rust parity suites inside `/tmp` (safe on `noexec` `fuseblk` mounts).
- `poetic-resonance-engine/` - `code` (`Rust 2021`, `Cargo.toml`) - Workspace member crate (`src/`) for Accessible Volume and Bandpass KKT poetic cadence/resonance evaluation.

### 3.4 `guiai-lab/` (Zoe-GEM Operating Environment, Unified CLI & 190+ Domain Modules)
- `guiai-lab/pyproject.toml` - `config` - Declares console entrypoints `Zoe`, `zoe`, `zoe-fieldglass`, `gem`, `guiai`, and `metrix`.
- `guiai-lab/guiai/` (`290` files, `Python`) - `code`:
  - Top-level shell & GTK UI: `app.py`, `gtk_app.py`, `cli.py`, `layout.py`, `map_view.py`, `rings_view.py`, `macos_launcher.py`, `preferences.py`, `icons/` (`17` PNG/SVG icons).
  - `guiai-lab/guiai/gem/` (`260+` files):
    - **CLI & OS Bus:** `unified_cli.py`, `cli.py`, `operating_environment.py`, `zoe_os.py`, `zoe_gem_os/` (`15` files including `geos64.py`, `os_runtime_bus.py`, `zoe_gem_fb.c`, `zoe_uma.py`), `zoe_gem_aes_vdi_core.py`, `zoe_atari_gem_rsc.py`, `seasip_gem.py`, `presentation/` (`11` files: clean-room WordChart, Graph, Draw Plus `.GEM` VDI & offline Slide Show Player).
    - **9 Sisters, Clara & Teamwork:** `zoe_sisters.py`, `zoe_sisters_os.py`, `zoe_sisters_studio.py`, `zoe_sisters_showcase.py`, `clara_view.py`, `zoe_teamwork_roundtable.py`, `zoe_hex_mesh.py`, `zoe_eddms.py`, `zoe_rome_fusion.py`.
    - **Metacognition, L3-L5 & Behavioral Tomography:** `behavioral_tomography_7eq.py`, `tomography_xray_ui.py`, `spectral_filtration.py`, `volume.py`, `kloster_master_unification.py`, `kloster_info_geometry.py`, `kloster_riemannian_manifold.py`, `kloster_optimal_transport.py`, `kloster_majorization_mixing.py`, `kloster_quantum_duality.py`, `kloster_thermodynamics.py`, `kloster_coding_mdl.py`, `kloster_stopping_law.py`, `kloster_multi_agent_consensus.py`, `kloster_proof_packet.py`, `l3_research.py`, `l4_evolution.py`, `l4_multimodule.py`, `l5_core.py`, `l5_phase2.py`..`l5_phase8.py`.
    - **Unified Cryptanalysis Observatory:** `kloster_unified_observatory.py`, `kloster_impossibility_bounds.py`, `kloster_solvers_classical_stream.py`, `kloster_solvers_block_pk_pq.py`, `kloster_cnsa2_mldsa_gcm_hash.py`, `kloster_nsa_ring3_lattice_klepto.py`, `kloster_nsa_ring3_skipjack_venona.py`, `kloster_nsa_ring4_arx_des.py`, `kloster_nsa_ring4_sha1_clipper.py`, `kloster_experimental_cipher.py`, `kloster_sha512_observatory.py`, `cicada.py`.
    - **Constellation, Biomedical, CERN, Audio & Artline:** `zoe_model_hub.py`, `medgemma_ergo_bridge.py`, `ergo_byo_provider.py`, `flora_bioclip_lens.py`, `dorothy*.py`, `kloster_botanical_neuro_oncology.py`, `cern_*.py` / `felix*.py`, `zoe_fieldglass.py`, `zoe_braille_studio.py`, `zoe_artline_*.py`, `zoe_cymatics.py`, `zoe_phonetics.py`, `zoe_choral_composer.py`, `groove_forensics.py`, `sima_facetime_*.py`, `workspace_bridge.py`.
- `guiai-lab/metrix/` (`13` files) - `code` (`Python`, `HTML/CSS/JS`) - Code metrics CLI and local HTML visualizer.
- `guiai-lab/docs/` (`225` files) - `docs` / `assets` - Detailed subsystem Markdown manuals (`UNIFIED.md`, `GEM-OS.md`, `AUTONOMY.md`, `CHAT.md`, `ARTLINE.md`, `PROTOCOL.md`, `EVIDENCE.md`, etc.) and embedded figures.
- `guiai-lab/tests/` (`33` files) & `guiai-lab/stress/` (`33` files) - `tests` - `pytest` unit, E2E (`e2e_gem_sisters`), and stress/fuzz harnesses.
- `guiai-lab/packaging/` (`10` files) & `guiai-lab/licenses/` (`4` files) - `infra` / `license` - Desktop packaging descriptors and LGPL/GPL upstream notices.

### 3.5 `components/` (All 60 Imported & Modular Packages  -  `2,755` Files, `487.15 MB`)
*Note: `components/` acts as an internal multi-language package warehouse (`Python`, `Go`, `Rust`, `TypeScript`, `C`, `Rego`) originally assembled via `git subtree` (`docs/MONOREPO.md`) and Wave 1-3 portfolio merges (`config/portfolio-upgrades.lock.json`). Three commercial tools (`ablation`, `cerotto`, `kevlar`) have had their source trees detached and replaced by single-file commercial license pointers.*

- `components/ALIGNMENT-UNDER-PRESSURE/` - `research, data, archive` - Empirical evaluation artifacts, plots, and manuscripts studying language-model alignment behavior under adversarial pressure. (`32` files, `1.56 MB`, top types: `.png` (10), `.txt` (9), `.docx` (4), `.md` (3), `(no-ext)` (2)).
- `components/AvailGate/` - `code, tests, docs` - Python availability and threshold gating package with standalone unit/research tests (`pyproject.toml`). (`31` files, `215.9 KB`, top types: `.py` (13), `.md` (12), `.json` (2), `.yml` (1), `(no-ext)` (1)).
- `components/Chalkboard/` - `docs, archive` - Scratchpad collection of reusable prompt templates (`software-capabilities-audit.md`) and README templates (`3` Markdown files; commercial copies detached). (`3` files, `20.5 KB`, top types: `.md` (3)).
- `components/Claude-4.7/` - `docs, research` - Prompt-template extraction notes and structured discovery documentation (`CLAUDE.md`, `README.md`, `LICENSE`). (`3` files, `8.1 KB`, top types: `.md` (2), `(no-ext)` (1)).
- `components/Claude-Savant/` - `docs, assets` - Specification and PDF/Markdown documentation for persistent, user-owned external memory structures (`claude-savant.pdf`). (`6` files, `284.4 KB`, top types: `.md` (3), `(no-ext)` (1), `.pdf` (1), `.png` (1)).
- `components/PALA/` - `code, tests, docs, ci-cd` - Recovered Rust + Python read-only forensic/artifact carving engine imported with full Git history (`Cargo.toml`, `tests/test_pala.py`). (`17` files, `432.6 KB`, top types: `.md` (6), `(no-ext)` (3), `.yml` (2), `.rs` (2), `.lock` (1)).
- `components/RXVM/` - `code, docs, research` - Reverse-engineering analysis scripts and technical papers on client-side behavioral virtual-machine bot detection. (`19` files, `913.5 KB`, top types: `.py` (5), `.md` (4), `.pdf` (3), `.txt` (3), `(no-ext)` (1)).
- `components/VisorAgent/` - `code, docs` - Go (`go.mod`) host/agent telemetry collector module in the Visor observability suite. (`22` files, `64.3 KB`, top types: `.go` (14), `(no-ext)` (2), `.md` (2), `.mod` (1), `.txt` (1)).
- `components/VisorCAS/` - `code, tests, docs` - Go (`go.mod`) content-addressable storage, fast deduplication, FUSE mount, ledger, and screening engine (`SPEC.md`, unit tests across 9 packages). (`29` files, `187.4 KB`, top types: `.go` (21), `.md` (4), `(no-ext)` (2), `.mod` (1), `.sum` (1)).
- `components/VisorCorpus/` - `code, data, docs` - Go (`go.mod`) corpus management and JSON dataset indexing tool in the Visor suite. (`29` files, `283.7 KB`, top types: `.go` (20), `.md` (3), `.json` (3), `(no-ext)` (2), `.mod` (1)).
- `components/VisorLog/` - `code, tests, docs` - Go (`go.mod`) canonical log ingestion and structured event pipeline. (`22` files, `85.6 KB`, top types: `.go` (15), `(no-ext)` (2), `.md` (2), `.mod` (1), `.sum` (1)).
- `components/VisorScuba/` - `code, tests, config` - Go (`go.mod`) and Open Policy Agent (`15` `.rego` policy files) configuration/compliance scanner. (`31` files, `338.1 KB`, top types: `.rego` (15), `.go` (9), `.md` (3), `(no-ext)` (2), `.mod` (1)).
- `components/Zoe-Autonomy/` - `code, tests, docs, research` - Core self-governing measurement-to-action Python package (`zoe_autonomy`, `kloster_calculus.py`, `stem_layering.py`, C native `zoe-landscape`, and `110` test files). (`371` files, `53.10 MB`, top types: `.py` (232), `.png` (40), `.json` (38), `.tex` (14), `.md` (12)).
- `components/ablation/` - `docs, meta` - 1-file commercial license pointer (`README.md`) directing users to `nuclide-research.com/ablation/` after commercial source separation. (`1` files, `651 B`, top types: `.md` (1)).
- `components/agent-logging-system/` - `code, tests, data, docs` - Editable Python package implementing hash-chained agent session logging, Dorothy Neurogarden adapters, and `134` JSON log/evidence records. (`262` files, `155.02 MB`, top types: `.json` (134), `.png` (68), `.py` (43), `.md` (7), `(no-ext)` (2)).
- `components/bio-bert/` - `code, tests` - Python preclinical biomedical encoder screening pipeline (`pyproject.toml`, Jaccard and pipeline unit tests). (`13` files, `45.0 KB`, top types: `.py` (10), `(no-ext)` (1), `.md` (1), `.toml` (1)).
- `components/brain-gem/` - `code, tests, docs` - Standalone Python Bayesian field notebook with deterministic/stochastic chambers and hash-chained memory. (`31` files, `338.9 KB`, top types: `.py` (21), `.txt` (4), `(no-ext)` (3), `.md` (1), `.gz` (1)).
- `components/capo/` - `code, config, examples` - Config-time Python capability-policy security linter (`capo.py`, `gamut.py`) verifying AI tool-wiring blast radius against JSON policies. (`5` files, `35.6 KB`, top types: `.py` (2), `.json` (2), `.md` (1)).
- `components/cerotto/` - `docs, meta` - 1-file commercial license pointer (`README.md`) for the external `CEROTTO + GEM` digital forensics workbench. (`1` files, `620 B`, top types: `.md` (1)).
- `components/chainsaw-cli/` - `code, scripts` - Lightweight Python CLI helper utility (`4` files). (`4` files, `17.0 KB`, top types: `.py` (2), `(no-ext)` (1), `.md` (1)).
- `components/constraint-is-freedom/` - `research, docs, code` - Manuscripts, PDFs, JSX interactive views, and empirical test scripts for the *Constraint Is Freedom* alignment study. (`30` files, `1.40 MB`, top types: `.txt` (9), `.md` (5), `.pdf` (5), `.jsx` (3), `(no-ext)` (2)).
- `components/cortex-framework/` - `docs, assets` - Architecture markdown specifications and SVG/PNG diagrams for modular cognitive cortex routing. (`27` files, `315.2 KB`, top types: `.md` (19), `.svg` (3), `(no-ext)` (2), `.png` (2), `.py` (1)).
- `components/dBA/` - `code, tests, infra, ci-cd` - Python `defenseBridge for ASR` audio/speech security service with `Dockerfile`, `.env.example`, and endpoint/policy `pytest` suite. (`18` files, `88.5 KB`, top types: `.md` (5), `.py` (4), `(no-ext)` (3), `.yml` (2), `.txt` (2)).
- `components/domain-research/` - `code, docs` - Python domain-verification helpers and research documentation (`7` files). (`7` files, `50.8 KB`, top types: `.md` (4), `.py` (2), `(no-ext)` (1)).
- `components/farg-analogy-cognition/` - `code, tests, docs` - Python implementation of Hofstadter/FARG Slipnet analogy workspace and coherence-to-temperature control loop. (`18` files, `243.8 KB`, top types: `.md` (9), `.py` (6), `.json` (2), `(no-ext)` (1)).
- `components/fieldwork/` - `code, tests, docs` - Python CLI package (`pyproject.toml`) for structured local fieldwork capture and verification. (`12` files, `36.6 KB`, top types: `.md` (4), `.py` (4), `.yml` (1), `(no-ext)` (1), `.json` (1)).
- `components/gem-helen/` - `code, tests, assets` - Native Python geometry and HELEN onset forecast laboratory (`pyproject.toml`). (`17` files, `216.3 KB`, top types: `.py` (10), `.md` (2), `.png` (2), `(no-ext)` (1), `.gz` (1)).
- `components/gemseal/` - `code, tests, docs` - Cryptographic envelope, tripwire, and tamper-evident sealing prototype (`v0.3.0`, `pyproject.toml`). (`14` files, `107.7 KB`, top types: `.py` (6), `.md` (5), `(no-ext)` (1), `.in` (1), `.toml` (1)).
- `components/github-tos-audit/` - `code, assets, config` - Offline GitHub Terms-of-Service compliance scanner (`pyproject.toml`, `.desktop` launcher) backing root `.github-tos-audit.json`. (`21` files, `242.1 KB`, top types: `.py` (7), `.txt` (4), `.json` (2), `(no-ext)` (2), `.png` (2)).
- `components/glance/` - `code, docs` - Schema-only sensitivity analyzer (`3` files) for inspecting sealed corpora without exposing raw records. (`3` files, `54.6 KB`, top types: `.py` (2), `.md` (1)).
- `components/graphics-environment-manager/` - `code, tests, assets, docs` - Modernized clean-room Digital Research GEM/VDI/GTK graphical environment toolkit (`115` Python files, `37` SVGs, desktop packaging). (`253` files, `21.41 MB`, top types: `.py` (115), `.svg` (37), `.png` (34), `.json` (15), `.gem` (14)).
- `components/hpux-tools/` - `code, tests` - Pure-Python PA-RISC / HP-UX binary and archive inspection utilities with unit tests. (`5` files, `17.7 KB`, top types: `.py` (4), `.md` (1)).
- `components/injection-gate/` - `code, tests` - Stdlib Python deterministic `proposal -> gate -> execute` prompt-injection firewall (`pyproject.toml`). (`21` files, `227.5 KB`, top types: `.py` (17), `(no-ext)` (2), `.md` (1), `.toml` (1)).
- `components/kevlar/` - `docs, meta` - 1-file commercial license pointer (`README.md`) for the external `KEVLAR` MCP Content Disarm & Reconstruction proxy firewall. (`1` files, `712 B`, top types: `.md` (1)).
- `components/mcp-security/` - `code, docs` - Python Model Context Protocol security auditing helpers and patch artifacts (`15` files). (`15` files, `115.8 KB`, top types: `.py` (13), `.patch` (1), `.md` (1)).
- `components/metrix/` - `code, assets` - Python code-complexity and structural metrics analyzer (`pyproject.toml`, HTML dashboard templates). (`16` files, `115.8 KB`, top types: `.py` (9), `.html` (2), `(no-ext)` (1), `.md` (1), `.js` (1)).
- `components/next-token-predictability/` - `code, data, research, assets` - Pre-selection LLM logit geometry suite containing `141` `.npz` full-vocabulary tensor snapshots, `172` JSON summaries across 19 public transformers, and `33` Python operators. (`503` files, `223.33 MB`, top types: `.json` (172), `.npz` (141), `.png` (62), `.py` (33), `.svg` (21)).
- `components/nina/` - `code, tests, assets` - Python + JS audio FX and signal processing module (`test_audio_fx.py`, `27` files). (`27` files, `217.9 KB`, top types: `.py` (6), `.png` (5), `.js` (4), `.svg` (2), `.txt` (2)).
- `components/nuclide-asset-schema/` - `config, code, tests` - JSON Schema definitions and Python validator (`test_schema.py`) for Nuclide asset manifests. (`7` files, `21.5 KB`, top types: `.json` (3), `(no-ext)` (2), `.md` (1), `.py` (1)).
- `components/nuclide-atlas/` - `code, infra, config, ci-cd` - Full-stack Python backend + TypeScript/React frontend (`package.json`, `tsconfig.json`) for graphing and probing LLM stacks, complete with `docker-compose.yml` and `deploy/k8s/` manifests. (`63` files, `1022.2 KB`, top types: `.py` (20), `.tsx` (9), `(no-ext)` (8), `.yaml` (6), `.ts` (6)).
- `components/nuclide-color-framework-v2/` - `code, research, docs` - Centered Lyapunov perceptual color geometry engine (`model_spectrometer.py`) and 5 compiled PDFs. (`16` files, `873.1 KB`, top types: `.pdf` (5), `.py` (3), `.md` (1), `.html` (1), `.jsx` (1)).
- `components/nuclide-method/` - `docs, scripts, ci-cd` - Operational methodology handbook (`31` Markdown docs), `Makefile`, shell scripts, and boundary-audit GitHub workflows. (`48` files, `316.6 KB`, top types: `.md` (31), `.yml` (5), `.sh` (4), `(no-ext)` (3), `.txt` (3)).
- `components/operator-doctrine/` - `docs` - 2-file Markdown doctrine defining human-operator authority and safety invariants. (`2` files, `7.6 KB`, top types: `.md` (2)).
- `components/pcse/` - `code, data, docs` - Python structural/corpus fingerprinting utility (`13` files). (`13` files, `113.2 KB`, top types: `.py` (5), `(no-ext)` (3), `.json` (3), `.md` (2)).
- `components/pdf-signature-toolkit/` - `code, docs` - Python toolkit (`pyproject.toml`) for reproducible LaTeX source integrity records and detached PKCS#7 PDF signatures. (`9` files, `38.0 KB`, top types: `.py` (6), `(no-ext)` (1), `.md` (1), `.toml` (1)).
- `components/prompt-architect/` - `docs, code, tests` - Structured prompt engineering library containing `161` Markdown templates/guides, JSON schemas, and Python validator tests. (`176` files, `8.20 MB`, top types: `.md` (161), `.json` (7), `.py` (6), `(no-ext)` (2)).
- `components/rag-pipeline-demo/` - `examples, assets, docs` - Self-contained HTML/Markdown visual demonstration of retrieval-augmented generation pipeline stages (`5` files). (`5` files, `176.3 KB`, top types: `.md` (2), `.html` (2), `.png` (1)).
- `components/rhythm-lab/` - `code, data, assets` - Python + HTML rhythm onset and musical timing laboratory (`8` files). (`8` files, `202.5 KB`, top types: `.py` (3), `.png` (2), `.json` (2), `.html` (1)).
- `components/safety-stream/` - `code, tests, assets` - Go server (`cmd/server`) plus Go and Python client SDKs for real-time safety-event streaming. (`31` files, `948.9 KB`, top types: `.png` (11), `.go` (7), `.md` (3), `(no-ext)` (2), `.js` (2)).
- `components/spectral/` - `config, code, docs` - Rust crate (`Cargo.toml`, excluded from root workspace) and `33` YAML signature rulesets detecting AI agents, gateways, IDE tools, and security risks. (`46` files, `222.7 KB`, top types: `.yaml` (33), `.md` (8), `(no-ext)` (1), `.lock` (1), `.toml` (1)).
- `components/ti-bd-gh/` - `assets, scripts, examples` - Zero-JS interactive Texas-Instruments-style SVG block diagrams engineered for GitHub README rendering, with `.mjs` CDP test probes. (`20` files, `134.7 KB`, top types: `.mjs` (9), `.svg` (4), `.html` (4), `.md` (1), `.py` (1)).
- `components/wardrobe/` - `code, data, docs` - Python aesthetic/palette configuration utility (`6` files). (`6` files, `833.5 KB`, top types: `(no-ext)` (2), `.py` (2), `.md` (1), `.json` (1)).
- `components/warrant/` - `code, tests, docs, config` - Multi-package Python book-grounded coding agent (`agent/`, `librarian/`, `loop/` subpackages, `81` `.py` files, `43` test files, `Makefile`). (`128` files, `694.5 KB`, top types: `.py` (81), `.json` (22), `.md` (16), `(no-ext)` (5), `.toml` (3)).
- `components/white-bronco/` - `docs, archive, assets` - Coordinated Vulnerability Disclosure (CVD) researcher scaffolding paired with `61` reference LaTeX/typesetting PDFs and `107` PNG/SVG diagrams. (`177` files, `11.31 MB`, top types: `.pdf` (61), `.png` (57), `.svg` (50), `.md` (7), `(no-ext)` (1)).
- `components/winnow/` - `code, docs` - False-positive Insight Registry screening filter (`4` files). (`4` files, `22.9 KB`, top types: `(no-ext)` (2), `.md` (1), `.py` (1)).
- `components/zoe-guided-vision/` - `code, tests` - Python + C++ header (`pyproject.toml`) multimodal guided-vision framing lock (`64 -> 256` token zoom) with acceptance/challenger tests. (`8` files, `126.0 KB`, top types: `.py` (5), `.md` (1), `.toml` (1), `.hpp` (1)).
- `components/zoe-metacognition/` - `code, tests, data` - Standalone stateless `0`-token Operational Metacognition CLI/library package (`pyproject.toml`, `15` files). (`15` files, `253.7 KB`, top types: `.py` (10), `.json` (2), `.md` (1), `.svg` (1), `.toml` (1)).
- `components/zoe-os-crypto/` - `code, tests` - Python + C header SHA-512 and OS cryptographic primitive verification package (`pyproject.toml`). (`5` files, `25.9 KB`, top types: `.md` (1), `.toml` (1), `.py` (1), `.h` (1), `.c` (1)).
- `components/zoe-sima-facetime/` - `code, tests, assets` - Three-gear Mindful FaceTime & SIMA-Genie 4 loopback studio (`pyproject.toml`, JS UI, `4` test files). (`17` files, `564.1 KB`, top types: `.py` (7), `.jpg` (2), `.js` (2), `.md` (1), `.mjs` (1)).
- `components/zoe-swellmark/` - `code, tests, docs` - Mesoscopic Bandpass creativity optimizer ($A_\tau$, $\mathcal{K}_\phi$, Capped-Tsallis $p^*$) and measured-confidence linter (`pyproject.toml`). (`11` files, `166.5 KB`, top types: `.py` (9), `.md` (1), `.toml` (1)).

### 3.6 `mobile/` (Android, Apple iOS/macOS, Swift 6 Core, JavaCard, Windows & Legacy C99)
- `mobile/android/` (`235` files) - `code` / `tests` (`Java`, `XML`, `Gradle` API 36) - Native Android application (`research.zoetic.zoe`), housing `SisterRegistry.java`, 23 offline Zapps, Dorothy 3D Brain WebView, and `46` JUnit/AndroidTest files (`215` unit tests).
- `mobile/apple/` (`118` files) - `code` / `assets` (`Swift`, `Xcode` `Zoe.xcodeproj`) - Native iOS/iPadOS/macOS SwiftUI client (`Info.plist`, app views, offline bundles).
- `mobile/shared/` (`25` files) - `code` / `tests` (`Swift 6`, `Package.swift`) - Cross-Apple `ZoeCore` library (`ZoeSisters.swift`, `OperationalMetacognition`) and `Tests/ZoeCoreTests/` (`30` tests).
- `mobile/card/` (`9` files) - `code` / `tests` (`JavaCard`, `Python`, `Bash`) - Tiny Zoe JavaCard applet (`ZoeCard.java`), `jCardSim` APDU verifier (`14` card + `12` host tests), and `zoe_cell.py` host codec.
- `mobile/windows/` (`14` files) - `code` / `config` (`C/C++`, `CMakeLists.txt`) - Native Windows companion wrapper.
- `mobile/tools/` (`11` files) & `mobile/conformance/` (`2` files) - `scripts` / `tests` (`Python`) - Workstation pairing (`zoe_pair`), `zoe_trinity` cross-device bridge, `zoe_author`, and conformance specs.
- `mobile/legacy/` (`7` files) - `archive` / `code` (`C99`, `Makefile`) - **[Special Area: Legacy / Compatibility Prototype]** Bounded zero-dependency C99 offline Accessible Volume & Tiny `Q0.15` fixed-point witness informed by *Windows 98 Unleashed* (`zoe_legacy.{c,h}`, `test_zoe_legacy.c`).
- `mobile/dist/` (`6` files), `mobile/docs/` (`5` files), and root `mobile/*.md` (`README.md`, `ZAPPS.md`, `SAFECONVERT.md`, `PAIRING.md`, `TRINITY.md`, `SECURITY.md`, `STORE_COMPLIANCE.md`) - `docs` / `assets`.

### 3.7 Domain Workbenches, 3D Observatories & Open-Hardware CAD Studios
- `dorothy-brain-observatory/` (`112` files, `87.01 MB`) - `code` / `assets` / `data` (`HTML/JS/WebGL2`, `.stl`/`.obj`/`.ply`) - **[Interactive Scientific App]** Standalone PWA (`index.html`, `sw.js`, `manifest.webmanifest`, `launch.sh`) rendering the MNI152/ICBM152 3D human cortex, 52 Brodmann areas, MRI clipping planes (`mri_slices/`), printable brain `.STL`s (`3d_models/`), 28 anatomical plates (`plates/`), and tour GIFs (`previews/`).
- `medical-research/neuro-suite/` (`74` files, `1.63 MB`) - `code` / `tests` (`Python`, `PyQt6`, `pyproject.toml`) - Strictly non-clinical 9-tab desktop neuro-oncology research workbench (`neuro_suite/builds/`, including `neurology_m1_cycle2.py` 3D MRI diff + CYP450 clash + BBB MPO modeling, `16` unit test files + `9` E2E test files = `386` tests).
- `singularity/` (`23` files, `355.4 KB`) - `code` / `tests` (`Python`, `FastAPI`/`uvicorn`, `pyproject.toml`) - `zoe-singularity` unified observatory and local cockpit across all 9 Sisters and 6 Honeycomb rooms (`src/`, `tests/`, `tests_e2e/`).
- `companions/` (`133` files, `5.15 MB`) - `code` / `assets` / `tests` - Bundled companion repositories tracked by `companions/MANIFEST.json`:
  - `companions/zoe-voice/` (`68` files, `pyproject.toml`) - Local 24/7 voice runtime, Kokoro TTS bridge, MIDI 5-mood synth, and `20` unit/E2E test files.
  - `companions/zoe-creative-6pack/` (`44` files) - **[Playground / Studio Pack]** Creative Frontier 8-Pack (Living Music Box, HyperCard Adventure, Haeckel Studio, Time Machine Skins, Pocket Zine, Biomimetics, Dreamwork; `14` unit/browser E2E files).
  - `companions/zoe-acoustic-bridge/` (`15` files) - 24-band tonotopic waveguide and cross-modal voice/ASL studio (`.py`, `.scad`, `.stl`, ear-canal unit test).
  - `companions/zoe-frontier-cinema/` (`5` files) - Showcase manifest and film metadata pointers.
- `zoe-couture-printable/` (`135` files, `48.74 MB`) - `code` / `assets` / `tests` (`Python`, `OpenSCAD`, `STEP AP214`, `STL`, `3MF`, `GLB`, `OBJ`) - Maison Zoe printable assistive/couture CAD engine (`couture_cad_engine.py`, `step_ap214_exporter.py`, `carbon_v5_assemblies.py`, `firmware/`, and `125` multi-format geometry files in `printable_editions/`).
- `zoe-atelier-cgi/` (`51` files, `68.20 MB`) - `code` / `assets` / `tests` (`Python`, `JS`, `STL`) - 4-layer body/garment deformation & drapery collision CGI engine (`src/`, `viewer/`, `artifacts/`, `7` test files).
- `zoe-cephalopod-embodiment/` (`54` files, `13.20 MB`) - `code` / `assets` / `tests` (`Python`, `STL`, `SCAD`) - Soft-robotic cephalopod arm kinematics, distributed reflex modeling, `21` `.STL`s, and `SHA256SUMS.cephalopod`.
- `zoe-morphogenesis/` (`41` files, `3.12 MB`) - `code` / `assets` / `tests` (`Python`, `STL`, `3MF`) - Morphogenetic 4D growth CAD and sensorimotor metacognition suite.
- `zoe-body-studio/` (`31` files, `19.59 MB`) - `code` / `assets` / `tests` (`Python`, `HTML`, `GLB`) - Parametric humanoid body & 44-segment vocal-anatomy builder (`zoe_humanoid_body_builder.py`, `web_studio/`, `unreal_blender_pipeline/`).
- `zoe-dmanus5/` (`13` files, `927.2 KB`) - `code` / `assets` / `tests` (`Python`, `STL`, `3MF`, `URDF`) - Gentle robotic hand CAD and force-cap metrology (`gentleness_metrology.py`).
- `zoe-cellgemma-mech/` (`12` files, `255.3 KB`) - `code` / `tests` / `data` (`Python`) - Cellular mechanics partner library and verification suite.
- `zoe-university-odyssey/` (`28` files, `1.18 MB`) - `code` / `data` / `tests` (`Python`, `pyproject.toml`) - Allowlisted open-courseware harvester, CNSA 2.0 manifest verifier, and cross-domain transfer suite.

### 3.8 `docs/`, `research/`, `evidence/`, `assets/`, `scripts/`, `tools/`, and `tests/`
- `docs/` (`62` files, `14.71 MB`) - `docs` / `assets` - `31` root Markdown shelf guides, `21` widescreen `.pptx` proof presentations, and `docs/research-drafts/` (`10` draft manuscripts).
- `research/` (`2,172` files, `740.45 MB`) - `docs` / `data` / `assets` / `archive` - **[Scientific Manuscript & Media Warehouse]**:
  - `research/visual-archive/` (`929` files) - Indexed 456+ scientific plates, diagrams, and provenance metadata.
  - `research/papers/` (`807` files) - Compiled PDFs (`papers/`), LaTeX sources (`sources/`), `archives/*.tar.gz`, `galleries/`, and `zoe-research/` (`L5 Phases 1-6`, `16-Theorem` SymPy paper, `dorothy/`, and **[Archive]** `zoe-research/modules/` frozen snapshots).
  - `research/presentations/` (`292` files) - Sealed presentation decks and slide renders (Vol. I-VI Anthology).
  - `research/arxiv/` (`95` files) - Ready-to-compile arXiv submission bundles (`01-original-autonomy/`, `03-zoe-autonomy/`, `kloster-spectral-filtration-2026/` Papers `#19`-`#21`).
  - `research/sessions/` (`16` files) - Recorded engineering session chronicles.
  - `research/` (*Zoe: The Research Universe*, `12` files, `23 pp.`) and legacy prospectus TeX/PDF archive.
  - `research/p-vs-np/` (`12` files) - **[Experimental Sandbox]** SAT phase-boundary empirical study and `pytest` suite (`tests/test_p_vs_np.py`).
  - `research/` (Unified research edition, `8` files) & `research/formal-proofs/` (`1` file) - Unified research edition and formal proof index.
- `evidence/` (`285` files across `106` subdirectories + `2` root JSON files, `23.72 MB`) - `data` / `assets` / `archive` - **[Pattern Summary]**: Highly regular verification ledger where each `evidence/<topic>/` directory stores deterministic JSON benchmark outputs, SHA-256/SHA-384 manifests (`SHA256SUMS.orbit`, `external-auditor-packet.json`), and diagnostic PNG/SVG plots (e.g., `qwen4-partition-benchmark/`, `whitebox-control-gate-v31/`, `behavioral-tomography-7eq/`, `kong-semantic-collapse-proof/`, `inverse-spine-live-proof/`, `kloster-theorem13..16/`, `kloster-cryptanalysis-expansion/`, `l3-research/`, `l4-*`, `l5-core/`, `l5-phase2..8/`, `neurology-m1/`, `dorothy-*`, `geos64-release/`, `sisters-atelier/`, `ablation-session104..128/`, plus **[Legacy Area]** `evidence/legacy/`).
- `assets/` (`145` files, `56.25 MB`) - `assets` / `examples` - `assets/readme/` (`55` SVGs/PNGs), `assets/branding/nuclide/` (`53` brand kit plates), `assets/brain-dialogue/` (`20`), `assets/demos/` (`8` **[Demo Area]**), `assets/showcase/` (`6`), `assets/music/` (`1`), and `assets/master-gem-interactive.html`.
- `scripts/` (`127` files, `2.48 MB`) - `scripts` - Patterned into 5 families:
  1. `scripts/metacog_gate/` (`6` files: `benchmark_shannon_vs_spectral_100.py`, `local_to_cloud_router.py`, `zoe_two_gear_gate.py`, `zoe_zero_quota_gate.py`, JSON summary).
  2. `scripts/verify_*.py` (`65+` standalone offline verification harnesses).
  3. `scripts/build_*_deck.py` (`18` PowerPoint `.pptx` generator scripts) & `scripts/render_*.py` (`11` figure renderers).
  4. `scripts/zoe_*_mcp.py` (`4` MCP servers: `zoe_metacognition_mcp.py`, `zoe_shared_reasoning_mcp.py`, `zoe_stem_mcp.py`, `zoe_workspace_mcp.py`) + doctor utilities (`zoe_ecosystem_doctor.py`, `zoe_workstation_doctor.py`, `zoe_code_quality_audit.py`).
  5. Live LLM runners & provisioners (`provision_qwen4_35b_mtp.py`, `export_metacog_weights.py`, `run_live_neural_metacognition.py`, `run_live_qwen_hallucination_benchmark.py`, `run_multitoken_math_trajectory.py`, `run_progressive_math_7eq_eval.py`, `eval_external_benchmarks.py`).
- `tools/` (`5` files, `161.0 KB`) - `scripts` / `code` - Canonical calibration weight exporter (`export_metacog_weights.py`) and Inverse-Spine / Nielson / Kong semantic-collapse benchmark runners.
- `tests/` (`77` files, `1.49 MB`) - `tests` - `29` root `test_*.py` suites covering white-box control, Qwen4 MTP routing, Fuzzy-Trace v26, 7-equation tomography, Kong bandpass, and all 8 Inverse-Spine modules, plus `6` tiered E2E directories (`48` files).

## 4. Categorized Structural Breakdown

### 4.1 Documentation Files (`1,102` `.md` Files Repo-Wide  -  Key Canonical Docs)
- `README.md` - `readme` (end-users, developers, researchers) - Master 10-stop overview of Zoe Ruth Kloster, Accessible Volume $A_\tau(p)$, 4 workstreams, 9 Sisters, Dorothy 3D Brain, Dual-Peer Clara, L0-L7 status, and CLI verification commands.
- `docs/INDEX.md` - `readme` / `architecture` (all audiences) - Nine-shelf master library catalog mapping every documentation file across root `docs/`, `guiai-lab/docs/`, `mobile/`, `components/`, and `research/`.
- `docs/CONSTITUTION.md` & `docs/DECLARATION.md` - `architecture` / `process` (all audiences) - Ten-article design covenant (`measurement != evidence != belief update != action`, human agency, no deception, non-clinical & non-sentience invariants) authored November 6, 2026.
- `docs/KLOSTER-EQUATION-EXPLAINED.md` & `docs/METACOGNITION.md` - `architecture` / `design` (researchers, developers) - Plain-English and mathematical primer on $A_\tau(p)$, $\mathcal{K}_\phi(p)$, Shannon tail-dust failure, and paper index.
- `docs/BEHAVIORAL-TOMOGRAPHY-7EQ-PROOF.md` - `architecture` / `how-to` (researchers, operators) - Walkthrough of the 7-equation Live AI X-Ray Brain Scanner (`:8080/xray`), backward word perturbation, `0.00 CUT` attention masking, and multi-model proofs.
- `docs/RESEARCH-CHRONICLE.md` & `docs/CAPABILITY-ATLAS.md` - `architecture` / `notes` (auditors, researchers) - Chronological Eras 1-5 (Stops 1-10) master ledger and 25-section claim-to-code/test/JSON audit map.
- `docs/NINE-SISTERS.md` & `docs/ZOE-AND-CLARA.md` - `design` / `how-to` (end-users, developers) - Profiles, $(\tau_s, \gamma_s)$ lenses, and independent OS partitions for all 9 Sisters plus Dual-Peer Clara (`:8768`).
- `docs/ZOE-GEM-OS.md`, `docs/PORTFOLIO-UPGRADES.md`, & `docs/MONOREPO.md` - `architecture` (developers) - UEFI framebuffer GEM OS v2, `GEOS64`, 13-repo `git subtree` provenance, and 42-component Wave 1-3 integration map.
- `docs/AGI-ROADMAP.md` & `docs/BACKTRACK-LEDGER.md` - `process` / `design` (researchers, contributors) - Falsification-gated `L0`-`L7` roadmap (`l5_agi_qualified=False`) and completed/queued engineering ledger.
- `docs/UNIFIED-CRYPTANALYSIS-TAXONOMY.md` & `docs/KLOSTER-EXPERIMENTAL-CIPHER-SPEC.md` - `design` / `api-doc` (security researchers) - 38-family cipher router, Theorem 13 impossibility cliffs, and `KLOSTER-ARX-SPN-128` testbed spec.
- `docs/SHARED_REASONING_ARCHITECTURES.md`, `docs/TEAMWORK-IMPROVEMENTS.md`, `docs/SIMA-FACETIME.md`, `docs/WORKSPACE-BRIDGE.md`, `docs/LOGGING_AND_PUBLICATION_PIPELINE.md`, `docs/PROOF-PACKET.md`, `docs/ZOE-COOKBOOK.md`, `docs/ACCESSIBILITY.md`, `docs/SPONSORS.md` - `how-to` / `ops-runbook` (developers, operators).
- `zoe_inverse_spine_full_session_export_v2.md` & `ZOE_INVERSE_SPINE_AGY_TASK_v1.md` - `architecture` / `ops-runbook` (developers, CLI agents) - Complete 8-book CS Inverse-Reasoning Spine blueprint and `:8088` white-box integration contract.
- `desktop/README.md`, `edge_core/README.md`, `mobile/README.md`, `mobile/ZAPPS.md`, `dorothy-brain-observatory/README.md`, `medical-research/neuro-suite/README.md`, `singularity/README.md`, `guiai-lab/docs/*.md` (`225` files) - `how-to` / `api-doc` (developers, end-users) - Per-subsystem manuals.
- **Documentation Coverage Summary:** Architecture, mathematical proofs, offline verification runbooks, ethical/scope boundaries, mobile Zapps, and historical provenance are extensively documented. Conventional external-contributor onboarding files at the root (`CONTRIBUTING.md`, `SECURITY.md`, unified OpenAPI/Swagger file for `:8765` HTTP routes) are absent at root (though `CONTRIBUTING.md` exists inside `components/dBA/` and HTTP endpoints are documented inline across `desktop/README.md` and `zoe_desktop.py`).

### 4.2 Configuration & Tooling Files
- `Cargo.toml` & `Cargo.lock` - `build-config` - Root Rust workspace (`edge_core/rust`, `poetic-resonance-engine`; excludes `components/PALA`, `components/spectral`).
- `.cargo/config.toml` - `build-config` - ARM64 GNU GCC linker setting for cross-compiled Rust targets.
- `requirements-dev.txt` - `build-config` - Root Python scientific, solver (`sympy`, `z3-solver`), UI, and `pytest` dependencies.
- `config/components.lock.json`, `config/one-system.json`, `config/portfolio-upgrades.lock.json`, `config/zoe-os-unification.json` - `runtime-config` / `meta` - Declarative JSON manifests locking component revisions, autonomous perception parameters, and all 55 Zoe-GEM OS units.
- `config/zoe-capability-policy.json` - `runtime-config` - Static capability-security policy enforced across registered tools.
- `.agents/skills/*/SKILL.md` (`3` files) - `tooling-config` - Antigravity / MCP agent skill routing manifests.
- `guiai-lab/pyproject.toml` & `singularity/pyproject.toml` - `build-config` - Primary Python package and CLI entrypoint definitions (`zoe`, `Zoe`, `gem`, `guiai`, `metrix`, `zoe-singularity`).
- `medical-research/neuro-suite/pyproject.toml`, `companions/zoe-voice/pyproject.toml`, `zoe-atelier-cgi/pyproject.toml`, `zoe-cephalopod-embodiment/pyproject.toml`, `zoe-morphogenesis/pyproject.toml`, `zoe-university-odyssey/pyproject.toml`, plus `19` `components/*/pyproject.toml` files - `build-config` - Per-package Python build definitions.
- `edge_core/c/Makefile`, `edge_core/cpp_am1/CMakeLists.txt`, `edge_core/rust/Cargo.toml` - `build-config` - Native C99 shared library, C++17 CAN 2.0B vessel, and Rust 2021 crate builds.
- `mobile/android/{build.gradle,settings.gradle,gradle.properties}` & `mobile/android/app/build.gradle` - `build-config` - Android API 36 Gradle configuration.
- `mobile/shared/Package.swift` & `mobile/apple/Zoe.xcodeproj/project.pbxproj` - `build-config` - Swift 6 `ZoeCore` package and Xcode project configuration.
- `mobile/windows/CMakeLists.txt` & `mobile/legacy/Makefile` - `build-config` - Windows native build and C99 legacy witness Makefile.
- `components/Visor*/go.mod` (`5` modules) & `components/safety-stream/go.mod` - `build-config` - Go module manifests.
- `components/nuclide-atlas/frontend/{package.json,tsconfig.json}` - `build-config` - TypeScript frontend bundler config for `nuclide-atlas`.
- `tests/e2e_*/pytest.ini` (`6` files), `medical-research/neuro-suite/tests_e2e/pytest.ini`, `components/agent-logging-system/pytest.ini`, `components/dBA/pytest.ini` - `test-config` - Isolated `pytest` runner configurations (using `/tmp` cache dirs for read-only/`fuseblk` mount compatibility).

### 4.3 CI/CD & Automation
- `.github/workflows/verify.yml` - `ci-cd` - Triggers on `push` and `pull_request` to `main`; sets up Python 3.12, installs `requirements-dev.txt` + editable `guiai-lab` and `agent-logging-system`, caches Allen Mouse CCFv3 meshes, and runs `verify-one-system.py`, `zoe_groove_forensics.py --verify`, `verify_l3_research.py`, `verify_l4_*`, `verify_zoe_voice.py`, `verify_l5_*`, Eliza-GEM, and spectral theorem suites.
- `.github/workflows/mobile-build.yml` - `ci-cd` - Triggers on `push`/`pull_request` touching `mobile/**` or `edge_core/**` + `workflow_dispatch`; runs 3 jobs: `tiny-zoe-card` (Java 17 + Python 3.12, `14` jCardSim APDU + `12` host tests + `test_zoe_trinity.py`), `android-gradle` (Android API 36 `./gradlew testDebugUnitTest`), and `apple-swift-core` (`macos-latest` `swift test` on `mobile/shared`).
- `.github/workflows/dorothy-pages.yml` - `ci-cd` - Triggers on `push` touching `dorothy-brain-observatory/**` or `evidence/sisters-atelier/**` + `workflow_dispatch`; sparse-checks out both trees, stages `_site/` and `_site/sisters/`, and deploys to GitHub Pages.
- `components/*/.github/workflows/*.yml` (`8` nested workflow files in `AvailGate`, `PALA`, `agent-logging-system`, `dBA`, `fieldwork`, `nuclide-atlas`, `nuclide-method`, `safety-stream`) - `ci-cd` (archival/component-local) - Retained from upstream `git subtree` imports.
- `edge_core/verify_all_edge.sh` - `test` / `build` - One-command C99 (x86_64 + ARM64) and Rust `< 1e-12` parity builder/verifier.
- `scripts/provision_qwen4_35b_mtp.py` - `deploy` / `dev-helper` - Auto-detects `/proc/meminfo` RAM and launches self-healing 3-tier `llama-server` (`Qwen4-35B-A3B` + MTP drafter + NVMe `--lazy-mode auto`) on `:8088`.
- `tools/export_metacog_weights.py` & `scripts/export_metacog_weights.py` - `data-task` / `build` - Fits and exports `< 64 KB` SHA-256 `zoe-metacog-calibration/v1` weights (`RBF-SVM` + Platt + PAVA isotonic knots).
- `scripts/zoe_*_mcp.py` (`4` files) - `dev-helper` - Model Context Protocol servers exposing Operational Metacognition, Shared Reasoning, Stem-Layering, and Workspace Bridge tools.
- `scripts/verify_*.py` (`65+` scripts) & `scripts/metacog_gate/*.py` - `test` / `data-task` - Deterministic offline verification and live LLM routing benchmarks.
- `scripts/build_*_deck.py` (`18` scripts) & `scripts/render_*.py` (`11` scripts) - `build` - Automated `.pptx` presentation and publication figure generators.

### 4.4 Deployment & Infrastructure
- `.github/workflows/dorothy-pages.yml` + `dorothy-brain-observatory/{manifest.webmanifest,sw.js}` - `paas-config` (`prod`) - Static GitHub Pages + offline Service Worker PWA deployment for Dorothy 3D Brain Observatory (`/`) and 9-Sisters Atelier (`/sisters/`).
- `desktop/build_desktop_packages.py` + `desktop/{linux,macos,windows}/` - `other` (native desktop packaging, `prod`/`dev`) - Packages Zoe Desktop into Linux `.desktop`/tarball bundles, macOS `Zoe.app` (`Info.plist`), and Windows launchers.
- `mobile/android/app/build.gradle`, `mobile/apple/Zoe.xcodeproj`, `mobile/card/build_cap.sh` - `other` (mobile/applet packaging) - Builds Android `.apk`, iOS/macOS bundles, and JavaCard `.cap` applets.
- `components/nuclide-atlas/docker-compose.yml`, `components/nuclide-atlas/{backend,frontend}/Dockerfile`, & `components/nuclide-atlas/deploy/k8s/{namespace,configmap,backend,frontend,kustomization}.yaml` - `docker` / `docker-compose` / `k8s` (`generic`/`prod`) - Container and Kubernetes Kustomize deployment manifests specifically for the `nuclide-atlas` LLM-stack graph component.
- `components/dBA/Dockerfile` - `docker` (`generic`) - Container build for the `dBA` speech-defense component.

### 4.5 Code & Feature Areas (Role-Based Architecture Map)
- **Backend & Local HTTP Daemons:**
  - `desktop/zoe_desktop.py` - `backend-entry` (`Python`) - Primary Zoe Desktop loopback HTTP server (`:8765`) and native shell host (`/api/sister/chat`, `/api/fuzzy-trace/*`, `/api/whitebox-gate/*`, `/api/nuclide/ecosystem`).
  - `singularity/src/` (`zoe-singularity`) - `backend-entry` (`Python`, `FastAPI`/`uvicorn`) - Unified multi-room observatory server.
  - `guiai-lab/guiai/gem/zoe_public_web_gateway.py` & `tomography_xray_ui.py` - `backend-entry` (`Python`) - Local web gateway, `:8768` Dual-Peer Clara server, and `:8080/xray` Behavioral Tomography scanner UI.
  - `components/safety-stream/cmd/server/` - `backend-entry` (`Go`) - Safety-event streaming daemon.
- **Primary Frontend & GUI Bootstraps:**
  - `desktop/desktop_home.html` - `frontend-entry` (`HTML/JS/CSS`) - Unified Zoe Desktop browser/WebKit2GTK studio.
  - `dorothy-brain-observatory/index.html` - `frontend-entry` (`HTML/JS/WebGL2`) - 3D human brain & MRI observatory.
  - `guiai-lab/guiai/gtk_app.py` & `app.py` - `frontend-entry` (`Python/GTK3`) - Native GEM graphical desktop workbench.
  - `medical-research/neuro-suite/` - `frontend-entry` (`Python/PyQt6`) - 9-tab neuro-oncology desktop GUI.
  - `zoe-body-studio/web_studio/` & `zoe-atelier-cgi/viewer/` - `frontend-entry` (`HTML/JS`) - 3D body and garment CGI web viewers.
- **CLI Entrypoints & MCP Workers:**
  - `guiai-lab/guiai/gem/unified_cli.py` (`zoe` / `Zoe`), `guiai/gem/cli.py` (`gem`), `guiai/gem/zoe_fieldglass.py` (`zoe-fieldglass`), `guiai/cli.py` (`guiai`), `metrix/cli.py` (`metrix`) - `cli-entry` (`Python`).
  - `.agents/skills/zoe-stem-layering/zoe_stem_router.py` & `scripts/zoe_atelier_cli.py` - `cli-entry` (`Python`).
  - `scripts/zoe_{metacognition,shared_reasoning,stem,workspace}_mcp.py` - `worker-entry` (`Python`) - Stdio MCP tool servers.
  - `desktop/zoe_stack_supervisor.py` - `scheduler` / `worker-entry` (`Python`) - Headless `:8765..:8780` daemon supervisor.
- **Core Domain & Mathematical Logic:**
  - `components/Zoe-Autonomy/src/zoe_autonomy/` (`kloster_calculus.py`, `stem_layering.py`), `desktop/zoe_equation_core.py`, `desktop/zoe_fuzzy_trace_v26.py`, `desktop/zoe_whitebox_control_signal.py`, `desktop/zoe_inverse_spine_v1.py` (+ 7 CS spine modules), `edge_core/{c,cpp_am1,rust}/`, `poetic-resonance-engine/`, `components/zoe-metacognition/`, and `components/zoe-swellmark/`.
- **LLM Routing, Pre-Selection Geometry & Calibration:**
  - `desktop/zoe_model_router.py`, `desktop/zoe_unified_brain.py`, `guiai-lab/guiai/gem/zoe_model_hub.py`, `guiai-lab/guiai/gem/medgemma_ergo_bridge.py`, `scripts/provision_qwen4_35b_mtp.py`, `tools/export_metacog_weights.py`, `scripts/metacog_gate/`, and `components/next-token-predictability/`.
- **Security, Cryptanalysis & Policy Enforcement:**
  - `guiai-lab/guiai/gem/kloster_unified_observatory.py` (+ 15 `kloster_*` solver modules), `config/zoe-capability-policy.json`, `components/capo/`, `components/injection-gate/`, `components/gemseal/`, `components/spectral/`, `components/Visor*`, `components/PALA/`, `components/mcp-security/`.

### 4.6 Tests & QA Artifacts (`430+` Test Files Across 7 Languages/Frameworks)
- `tests/test_*.py` (`29` files) - `unit` / `integration` (`pytest`) - Tests Fuzzy-Trace v26, `:8088` white-box control gate v31, Qwen4-35B MTP router, 7-equation Behavioral Tomography, Kong cluster-bandpass, all 8 Inverse-Spine CS engines, One Zoe desktop integration, 9-Sisters voice, and ecosystem/workstation doctors.
- `tests/e2e_*/` (`6` directories, `48` files) - `e2e` / `adversarial` (`pytest`, custom `pytest.ini` per suite) - Tier 0-5 E2E tests for `e2e_sisters_voice_apps`, `e2e_teamwork`, `e2e_presentation_team`, `e2e_zoe_gem_os_v2`, `e2e_zoe_showcase`, and `e2e_cryptanalysis_expansion`.
- `components/Zoe-Autonomy/tests/` (`110` files) - `unit` / `e2e` (`pytest` + C `test_zoe_landscape.c`) - Comprehensive autonomy, Kloster calculus, spectral filtration, and GEM OS tests.
- `guiai-lab/tests/` (`33` files) & `guiai-lab/stress/` (`33` files) - `unit` / `e2e` / `stress` (`pytest`) - GEM AES/VDI, `GEOS64` 6502 verifier, Constellation Hub, MedGemma-Ergo bridge, Hex Mesh, EDDBMS, and SeaSIP GEM stress suites.
- `mobile/android/app/src/{test,androidTest}/` (`46` files) - `unit` / `component` (`JUnit` / Android Instrumented Tests, `215` tests) - Tests Android Zapp activities, `SisterRegistry`, and local offline guards.
- `mobile/shared/Tests/ZoeCoreTests/` (`2` files, `30` tests) & `mobile/card/` (`26` jCardSim/host checks) - `unit` (`XCTest` / `swift test` & `jCardSim` + Python `unittest`).
- `edge_core/c/test_zoe_edge*.c` (`2` files, `77` C99 checks with ASan/UBSan), `edge_core/cpp_am1/test_am1_vessel.cpp` (`4` CTest checks), & `cargo test --workspace` (`19` Rust tests) - `unit` / `parity`.
- `medical-research/neuro-suite/{tests,tests_e2e}/` (`25` files, `386` tests), `singularity/{tests,tests_e2e}/` (`9` files, `184` tests), `companions/zoe-voice/tests*` (`20` files), `companions/zoe-creative-6pack/tests*` (`14` files including `.mjs` browser E2E), `zoe-{atelier-cgi,cephalopod-embodiment,morphogenesis,university-odyssey,body-studio,couture-printable,dmanus5,cellgemma-mech}/tests*` (`37` files), `components/warrant/*/tests/` (`43` files), and Go `*_test.go` suites across `components/VisorCAS` (`10` files), `VisorScuba`, `VisorLog`, and `safety-stream`.
- **QA Fixtures & Cryptographic Integrity Ledgers:** `evidence/renaissance-orbit/SHA256SUMS.orbit` (`47/47` sealed hashes), `zoe-cephalopod-embodiment/SHA256SUMS.cephalopod`, `research/papers/SHA256SUMS`, `.github-tos-audit.json`, `medical-research/neuro-suite/tests_e2e/fixtures/timeline_demo_e2e.json`, and `components/warrant/librarian/tests/fixtures/`.

### 4.7 Assets, Sample Data, Examples & Archives
- **Static Visual & Brand Assets:** `assets/readme/` (`55` SVGs/PNGs), `assets/branding/nuclide/` (`53` brand assets), `assets/brain-dialogue/` (`20`), `dorothy-brain-observatory/{3d_models,mri_slices,plates,previews}/` (`95` 3D/MRI/plate files), `guiai-lab/guiai/icons/` (`17` icons), `research/visual-archive/` (`929` science plates & provenance docs).
- **Saved Scientific Datasets & CAD Geometries:** `components/next-token-predictability/` (`141` `.npz` full-vocabulary probability distributions + `172` `.json` records across 19 transformers), `evidence/*` (`178` `.json` benchmark outputs across `108` folders), `zoe-couture-printable/printable_editions/` (`125` `.stl`/`.step`/`.3mf`/`.glb`/`.obj`/`.scad` meshes), `zoe-cephalopod-embodiment/artifacts/` (`30` CAD files), `zoe-morphogenesis/artifacts/` (`16` CAD files).
- **Interactive Demos, Playgrounds & Sandboxes:** `assets/demos/` (`8` files) & `assets/master-gem-interactive.html`, `companions/zoe-creative-6pack/`, `components/rag-pipeline-demo/`, `components/ti-bd-gh/`, `research/p-vs-np/`.
- **Archives & Legacy Snapshots:** `mobile/legacy/` (C99 `Q0.15` offline compatibility prototype), `evidence/legacy/`, `research/papers/archive/`, `research/papers/archives/*.tar.gz`, `research/papers/zoe-research/modules/` (frozen module snapshots), `zoe_inverse_spine_full_session_export_v1.md` (superseded by `v2`), `components/Chalkboard/` (3-file prompt/template scratchpad), and `components/{ablation,cerotto,kevlar}/README.md` (1-file commercial detachment stubs).

## 5. Navigation Hints ("If You Want X, Go Here")

- **Main backend / desktop HTTP server entrypoint(s):** `desktop/zoe_desktop.py` (primary `:8765` server & desktop shell), `singularity/src/` (`zoe-singularity` FastAPI cockpit), and `guiai-lab/guiai/gem/zoe_public_web_gateway.py` (includes `:8768` Dual-Peer Clara and `:8080/xray` Tomography UI).
- **Primary frontend / GUI bootstrap(s):** `desktop/desktop_home.html` (Zoe Desktop web UI), `dorothy-brain-observatory/index.html` (WebGL2 3D Brain PWA), `guiai-lab/guiai/gtk_app.py` (native GTK3 GEM workbench), and `medical-research/neuro-suite/` (9-tab PyQt6 workbench).
- **Main CLI entrypoints & MCP servers:** `guiai-lab/pyproject.toml` -> `guiai-lab/guiai/gem/unified_cli.py` (`zoe` / `Zoe`), `.agents/skills/zoe-stem-layering/zoe_stem_router.py`, and `scripts/zoe_{metacognition,shared_reasoning,stem,workspace}_mcp.py`.
- **API routes & request handlers live at:** `desktop/zoe_desktop.py` (`/api/sister/chat`, `/api/fuzzy-trace/*`, `/api/whitebox-gate/*`, `/api/nuclide/ecosystem`) and `singularity/src/`.
- **Core mathematical & Operational Metacognition logic is at:** `components/Zoe-Autonomy/src/zoe_autonomy/kloster_calculus.py`, `desktop/zoe_equation_core.py`, `desktop/zoe_fuzzy_trace_v26.py`, `desktop/zoe_whitebox_control_signal.py`, `guiai-lab/guiai/gem/behavioral_tomography_7eq.py`, and bare-metal `edge_core/{c,cpp_am1,rust}/`.
- **8-Book Computer Science Inverse-Reasoning Spine is at:** `desktop/zoe_inverse_spine_v1.py` plus `desktop/zoe_{nielson_analysis,zuse_complexity,hromkovic_cc,cosnard_dist,leighton_par,crc_prob_method,crc_membrane_otis}_v1.py` (documented in `zoe_inverse_spine_full_session_export_v2.md`).
- **LLM routing, `:8088` Qwen4 MTP provisioning & weight calibration are at:** `desktop/zoe_model_router.py`, `scripts/provision_qwen4_35b_mtp.py`, `tools/export_metacog_weights.py`, `scripts/metacog_gate/`, `guiai-lab/guiai/gem/zoe_model_hub.py`, and `components/next-token-predictability/`.
- **The 9 Canonical Sisters & Zoe-GEM OS v2 live at:** `docs/NINE-SISTERS.md`, `guiai-lab/guiai/gem/zoe_sisters_os.py`, `guiai-lab/guiai/gem/zoe_gem_os/`, and `config/zoe-os-unification.json`.
- **Data / saved benchmark distributions & cryptographic evidence are at:** `evidence/` (`108` topic directories) and `components/next-token-predictability/` (`141` `.npz` logit tensors).
- **Tests by subsystem are at:** `tests/` (root unit + 6 E2E suites), `guiai-lab/tests/`, `components/Zoe-Autonomy/tests/`, `edge_core/verify_all_edge.sh`, `mobile/android/app/src/`, `mobile/shared/Tests/`, and `scripts/verify_*.py`.
- **CI workflows are at:** `.github/workflows/verify.yml`, `.github/workflows/mobile-build.yml`, and `.github/workflows/dorothy-pages.yml`.
- **Infra, native desktop/mobile packaging & K8s/Docker configs are at:** `desktop/build_desktop_packages.py`, `mobile/android/`, `mobile/apple/Zoe.xcodeproj`, and `components/nuclide-atlas/{docker-compose.yml,deploy/k8s/}`.
- **Getting started, constitutional governance & full doc index are at:** `README.md`, `docs/INDEX.md` (9 Library Shelves), `docs/CONSTITUTION.md`, and `docs/KLOSTER-EQUATION-EXPLAINED.md`.

## 6. Census Gaps & Structural Ambiguities

1. **Detached Commercial Pointer Directories vs. `config/components.lock.json` Metadata:** `config/components.lock.json` and `docs/MONOREPO.md` describe `components/ablation/`, `components/cerotto/`, and `components/kevlar/` as full `git subtree` imports, whereas in the current `main` tree each of those three paths contains only a single `1`-file commercial pointer `README.md` (the commercial source trees were intentionally detached and are discovered externally via `desktop/zoe_nuclide_bridge.py`).
2. **Three Different Component Tallies (`13` vs. `42` vs. `60` Directories in `components/`):** `config/components.lock.json` tracks `13` initial subtree imports, `config/portfolio-upgrades.lock.json` tracks `42` Wave 1-3 integrated repositories, while `components/` physically contains `60` subdirectories (the remaining `18` directories include newer native Zoe packages like `zoe-guided-vision`, `zoe-metacognition`, `zoe-os-crypto`, `zoe-sima-facetime`, `zoe-swellmark`, and reference notes like `Claude-4.7` and `Claude-Savant`).
3. **Multiple Co-Existing Implementations of Core Metacognition Math:** Implementations of Accessible Volume $A_\tau(p)$, sorted-knot $\mathcal{K}_\phi(p)$, and Bandpass KKT $p^*(x)$ exist in parallel across `components/Zoe-Autonomy/src/zoe_autonomy/kloster_calculus.py`, `desktop/zoe_equation_core.py`, `desktop/zoe_fuzzy_trace_v26.py`, `components/zoe-metacognition/`, `components/zoe-swellmark/`, `guiai-lab/guiai/gem/`, `poetic-resonance-engine/`, and `edge_core/{c,rust}/` (synchronized via cross-runtime `< 1e-12` parity tests rather than a single shared runtime import).
4. **Overlapping Local Workbench Entrypoints (`desktop/` vs. `guiai-lab/` vs. `singularity/`):** Three top-level zones provide local server or GUI shells - `desktop/zoe_desktop.py` ("One Zoe" unified desktop on `:8765`), `guiai-lab/` (`zoe` CLI + GTK3/GEM desktop & web views), and `singularity/` (`zoe-singularity` FastAPI cockpit) - reflecting successive evolutionary waves preserved side-by-side.
5. **Inactive Nested GitHub Actions Workflows & Excluded Cargo/Go Subtrees Inside `components/`:** Eight imported packages under `components/` (`AvailGate`, `PALA`, `agent-logging-system`, `dBA`, `fieldwork`, `nuclide-atlas`, `nuclide-method`, `safety-stream`) retain their upstream `.github/workflows/*.yml` files inside subdirectories (which GitHub Actions does not trigger unless moved to root `.github/workflows/`), and root `Cargo.toml` explicitly excludes `components/PALA` and `components/spectral` from workspace builds.
6. **Historical Organization URLs in Older Shelf Docs:** Several documents under `docs/` and `config/` still reference legacy `github.com/Ablation-Tool/*` or `github.com/nuclide-research/*` URLs alongside canonical `github.com/Nicholas-Michael-Kloster/*` paths.
7. **Mixed Source Code and Large Binary/Reference Artifacts:** Directories such as `research/` (`740.45 MB`), `components/next-token-predictability/` (`141` `.npz` tensors), `zoe-couture-printable/` (`125` 3D meshes), and `components/white-bronco/docs/` (which bundles standard TeX Live manual PDFs like `amsmath.pdf` and `beameruserguide.pdf` alongside CVD templates) store large binary/reference artifacts directly alongside source code in Git.

---

## 7. Constitutional & Public-Boundary Governance

- **Canonical Local Census Copy:** `/home/cowboy/research/zoe_repository_exhaustive_census_v1.md`
- **Epistemic Firewall:** `measurement != evidence != belief update != action`
- **Constitutional Invariants:** `advisory_only=True`, `clinical_action_authorized=False`, `medical_device_cleared=False`, `neural_implant_interface_cleared=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`.
