# 26-Repository Provenance Crosswalk (`Nicholas-Michael-Kloster` Public Zoe & Research Ecosystem)

Every theorem, runtime engine, assistive CAD assembly, and empirical dataset in `Zoe-Master` traces deterministically to `26` resolved public GitHub repositories (`12` active + `14` archived historical provenance repositories) under `https://github.com/Nicholas-Michael-Kloster`, encompassing `13,311` Git-tracked files (`7,469` tracked blobs across `882` directories in `Zoe` `main`) and `709` test and verification scripts.

Generated directly from [`zoe_universe_harvest_v37.json`](zoe_universe_harvest_v37.json) (`contract: zoe-universe-harvest/v37`), this crosswalk records each repository's exact 40-character `HEAD` commit SHA, commit timestamp, file and language breakdown, test/verifier count, and current monorepo or companion folding destination while strictly excluding all six private/commercial product trees.

---

## 1. Ecosystem Aggregate Totals (`26/26` Resolved Public Repositories)

| Metric | Active Repositories (`12`) | Archived Provenance Repositories (`14`) | Combined 26-Repository Total |
| :--- | ---: | ---: | ---: |
| **Resolved Repositories** | `12` | `14` | **`26 / 26`** |
| **Total Tracked Files** | `9,725` | `3,586` | **`13,311`** |
| **Python Source Files (`.py`)** | `2,016` | `421` | **`2,437`** |
| **Rust Source Files (`.rs`)** | `7` | `11` | **`18`** |
| **C / C++ Source & Header Files** | `35` | `70` | **`105`** |
| **Markdown Documentation (`.md`)** | `1,224` | `448` | **`1,672`** |
| **Test & Verifier Scripts (`test_*` / `verify_*`)** | `549` | `160` | **`709`** |

---

## 2. Complete 26-Repository Master Provenance Table

| # | Repository (`Nicholas-Michael-Kloster/<name>`) | Status | Exact 40-Character `HEAD` Commit SHA | Commit Date (ISO-8601) | Files | `.py` / `.rs` / `.c+.cpp` / `.md` | Tests & Verifiers | Canonical Monorepo / Ecosystem Mapping |
|---:|:---|:---:|:---|:---|---:|:---:|---:|:---|
| 1 | [`Zoe`](https://github.com/Nicholas-Michael-Kloster/Zoe) | **ACTIVE** | `1be5eccb3bf0e85b6e794137a0a1d97b505bfd68` | `2026-12-21` | `7,469` | `1613` / `8` / `33` / `1102` | `466` | Canonical unified monorepo (`7,469` Git blobs across `882` directories, `29` top-level dirs, `60` `components/` subdirs incl. `3` single-file commercial pointers, `18` runtime equations, `9` Sisters, `108` evidence entries, `230` GEM modules, `19` desktop modules, `edge_core`, `mobile`). |
| 2 | [`next-token-predictability`](https://github.com/Nicholas-Michael-Kloster/next-token-predictability) | **ACTIVE** | `fcbd3b2eda70888817b74403e9c90346349c1808` | `2026-12-21` | `497` | `37` / `0` / `0` / `11` | `1` | Active standalone empirical benchmark repo; mirrored in `Zoe/components/next-token-predictability/` and `Zoe/evidence/verification/`, `rhythm-midi/`, `qualia/`. |
| 3 | [`zoe-metacog-gate`](https://github.com/Nicholas-Michael-Kloster/zoe-metacog-gate) | **ACTIVE** | `cacc7f266042e3e87e723ffd02be4aa4ed0a5222` | `2026-12-14` | `52` | `22` / `0` / `0` / `5` | `3` | Active standalone 4-tier zero-`log()` local router & MCP server (`zoe-gate`); integrated with `Zoe/scripts/metacog_gate/` and `Zoe/desktop/zoe_model_router.py`. |
| 4 | [`zoe-aza`](https://github.com/Nicholas-Michael-Kloster/zoe-aza) | **ACTIVE** | `4dde1fd2a85d97a26aa996b6c07120747b1d304e` | `2026-12-14` | `109` | `43` / `0` / `2` / `6` | `12` | Active standalone `Zoe AZA v2.5.0` WebSocket/PTY terminal, C/NEON SIMD studio, and Android APK; bridged via `Zoe/scripts/sync_aza_bundle.sh` and `Zoe/mobile/`. |
| 5 | [`zoe-frontier-os`](https://github.com/Nicholas-Michael-Kloster/zoe-frontier-os) | **ACTIVE** | `28e6a2fa9b69c3843f3b73f7068b6ef6a22833b1` | `2026-12-14` | `134` | `86` / `0` / `0` / `2` | `21` | Active standalone isolated security/research workstation with `4 MB` UMA shared-memory airlock (`:8780`); supervised by `Zoe/desktop/zoe_stack_supervisor.py`. |
| 6 | [`research-papers`](https://github.com/Nicholas-Michael-Kloster/research-papers) | **ACTIVE** | `bc67e490894d8e182bdd09bc06e82dc2c6c80bac` | `2026-12-21` | `259` | `1` / `0` / `0` / `58` | `0` | Active canonical LaTeX/PDF publication archive (`41` project directories `#01-#41` sealed by `.github/SHA256SUMS`). |
| 7 | [`papers-nuclide-research`](https://github.com/Nicholas-Michael-Kloster/papers-nuclide-research) | **ACTIVE** | `f801bcc4fe09edfdcda4d2049cd59cc8d9d1a661` | `2026-12-22` | `38` | `3` / `0` / `0` / `1` | `1` | Active Highwire Press / Google Scholar static reader generator powering `https://papers.nuclide-research.com`. |
| 8 | [`multi-llm-semantic-collapse`](https://github.com/Nicholas-Michael-Kloster/multi-llm-semantic-collapse) | **ACTIVE** | `38b5876b19158d0d7d121badc1c93a30f4e77559` | `2026-12-21` | `18` | `5` / `0` / `0` / `1` | `1` | Active standalone proof packet for `Paper #40` (`research-papers/resolving_multi_llm_semantic_collapse/` & `Zoe/evidence/kong-semantic-collapse-proof/`). |
| 9 | [`scyther-protocol-verification`](https://github.com/Nicholas-Michael-Kloster/scyther-protocol-verification) | **ACTIVE** | `d39ad871a918a31aafd4dcdc342ebf1aaa7112f2` | `2026-12-21` | `17` | `4` / `0` / `0` / `1` | `1` | Active standalone proof packet for `Paper #41` (`research-papers/scyther_protocol_verification/`). |
| 10 | [`maison-zoe-hardware`](https://github.com/Nicholas-Michael-Kloster/maison-zoe-hardware) | **ACTIVE** | `7159974af66ec25e408bcd763fe40f95726062d6` | `2026-12-14` | `278` | `86` / `0` / `0` / `12` | `25` | Active consolidated assistive CAD hardware monorepo (`109/109` tests across `5` packages); paired with `Zoe/zoe-couture-printable/` and `Zoe/zoe-dmanus5/`. |
| 11 | [`graphics-environment-manager`](https://github.com/Nicholas-Michael-Kloster/graphics-environment-manager) | **ACTIVE** | `9b0ae07b99a545d42c52686b33fd1b5261c966e8` | `2026-12-14` | `257` | `115` / `0` / `0` / `14` | `17` | Active modernized GEM Spatial IR & signed little-endian VDI metafile SDK; embedded in `Zoe/components/graphics-environment-manager/` and `Zoe/guiai-lab/`. |
| 12 | [`SafeConvert`](https://github.com/Nicholas-Michael-Kloster/SafeConvert) | **ACTIVE** | `a82dd6c723c0a9121502c244da52c5f30138a191` | `2026-12-14` | `597` | `1` / `0` / `0` / `3` | `1` | Active standalone zero-internet personal safety app (`v1.0.0` Web, Android APK, Apple Swift 6); registered in `Zoe/config/zoe-os-unification.json`. |
| 13 | [`Zoe-Autonomy`](https://github.com/Nicholas-Michael-Kloster/Zoe-Autonomy) | ARCHIVED | `3c87d41fbc6ad1d9bd604075de18cda4fa4c4360` | `2026-12-12` | `152` | `36` / `0` / `0` / `10` | `11` | Archived -> Folded with complete history into `Zoe/components/Zoe-Autonomy/` (`kloster_calculus.py`, `multimodal_safety.py`, `P_{tau,delta}` firewall). |
| 14 | [`zoe-visual-archive`](https://github.com/Nicholas-Michael-Kloster/zoe-visual-archive) | ARCHIVED | `2dbfca3d68b6303cec04a3efba53d66be3b8763b` | `2026-12-13` | `735` | `1` / `0` / `0` / `371` | `0` | Archived -> Folded into `Zoe/research/visual-archive/` (`456` byte-distinct figures from `843` occurrences) and `Zoe/research/papers/galleries/`. |
| 15 | [`Zoe-Swellmark-Suite`](https://github.com/Nicholas-Michael-Kloster/Zoe-Swellmark-Suite) | ARCHIVED | `7d5da1d6b7857c71b77569a2db1f090e27928ba3` | `2026-12-13` | `2,101` | `187` / `11` / `69` / `52` | `94` | Archived -> Folded into `Zoe/components/zoe-swellmark/` and `Zoe/poetic-resonance-engine/` (`K_band`, Capped-Tsallis `p*(x)`, Poetic Resonance `R(w)`). |
| 16 | [`brain-gem`](https://github.com/Nicholas-Michael-Kloster/brain-gem) | ARCHIVED | `a0490356491632770c55878ae8371d898c647b50` | `2026-12-13` | `31` | `21` / `0` / `0` / `1` | `2` | Archived -> Folded into `Zoe/dorothy-brain-observatory/` and `Zoe/components/brain-gem/` (`240,376`-triangle WebGL2 ICBM152/MNI152/CIT168 brain studio). |
| 17 | [`gem-helen`](https://github.com/Nicholas-Michael-Kloster/gem-helen) | ARCHIVED | `c7b736f7eef07ab2d8be6a22d0c85f070cbf72e1` | `2026-12-13` | `17` | `10` / `0` / `0` / `2` | `1` | Archived -> Folded into `Zoe/components/gem-helen/` and `Zoe/evidence/kloster-theorem15/` (`1,920` HELEN multi-agent Theorem 15 & optical MTF observations). |
| 18 | [`zoe-creative-6pack`](https://github.com/Nicholas-Michael-Kloster/zoe-creative-6pack) | ARCHIVED | `8204c0409c7009b6501c500dba8336df53f3a503` | `2026-12-01` | `43` | `21` / `0` / `0` / `0` | `9` | Archived -> Folded into `Zoe/guiai-lab/guiai/gem/` and `Zoe/zoe-atelier-cgi/` (six deterministic vector, acoustic, and geometry studio instruments). |
| 19 | [`zoe-frontier-cinema`](https://github.com/Nicholas-Michael-Kloster/zoe-frontier-cinema) | ARCHIVED | `2bb0fda2a9dad7fe804b08b9d52c4c9a73570137` | `2026-11-28` | `8` | `0` / `0` / `0` / `0` | `0` | Archived -> Folded into `Zoe/zoe-atelier-cgi/` and `Zoe/guiai-lab/` (deterministic vector storyboard, acoustic pacing, and cinema rendering pipeline). |
| 20 | [`zoe-acoustic-bridge`](https://github.com/Nicholas-Michael-Kloster/zoe-acoustic-bridge) | ARCHIVED | `f6e6de1beae776bf4f2b0bc511d0c41eb7a03339` | `2026-12-15` | `19` | `6` / `0` / `0` / `2` | `1` | Archived -> Folded into `Zoe/companions/zoe-acoustic-bridge/` (`72 mm` horn CAD, 24-band tonotopic DSP, ASL hand-eye-mouth -> 32-ch benchtop encoder). |
| 21 | [`zoe-voice`](https://github.com/Nicholas-Michael-Kloster/zoe-voice) | ARCHIVED | `f1fddd83a7d0eae7604b140d37788ce58583236a` | `2026-12-15` | `234` | `53` / `0` / `1` / `10` | `17` | Archived -> Folded into `Zoe/evidence/voice/`, `Zoe/evidence/voice-choral/`, and local `:8766` Kokoro / 44-segment vocal-tract / Chladni cymatics runtime. |
| 22 | [`zoe-smart-textiles`](https://github.com/Nicholas-Michael-Kloster/zoe-smart-textiles) | ARCHIVED | `b9d52b7a9bba0078c46a2b21552bbe6b30935d64` | `2026-11-28` | `12` | `3` / `0` / `0` / `0` | `1` | Archived -> Folded into `maison-zoe-hardware/packages/zoe-smart-textiles/` (`3/3` tests: `P = T/R` Laplace pressure & 3-tier SIM snap-in sockets). |
| 23 | [`zoe-jewelry-case`](https://github.com/Nicholas-Michael-Kloster/zoe-jewelry-case) | ARCHIVED | `5620ff68097cb612901b90877975c1155a00ce59` | `2026-12-01` | `65` | `36` / `0` / `0` / `0` | `8` | Archived -> Folded into `maison-zoe-hardware/packages/zoe-jewelry-case/` (`43/43` tests: `ZJC-BAY-72-3L` 6-piece capsule & 7-port Torso Hub). |
| 24 | [`zoe-binocular-eye`](https://github.com/Nicholas-Michael-Kloster/zoe-binocular-eye) | ARCHIVED | `5d69f4ec15062e180644b22349642fbcde1418d9` | `2026-11-28` | `10` | `3` / `0` / `0` / `0` | `1` | Archived -> Folded into `maison-zoe-hardware/packages/zoe-binocular-eye/` (`4/4` tests: `54 mm` IPD binocular co-learning gimbal, `99.84%` RMSE cut). |
| 25 | [`zoe-gentle-stride`](https://github.com/Nicholas-Michael-Kloster/zoe-gentle-stride) | ARCHIVED | `b3c628bc8f645554f3890f24f045e93ecb2dcfb9` | `2026-12-01` | `101` | `25` / `0` / `0` / `0` | `6` | Archived -> Folded into `maison-zoe-hardware/packages/zoe-gentle-stride/` (`20/20` tests: 4-stage pediatric KAFO spinal CPG + `36` watertight `.STL`s). |
| 26 | [`zoe-gentle-arm`](https://github.com/Nicholas-Michael-Kloster/zoe-gentle-arm) | ARCHIVED | `b160c9ad270a45fa4a5c85dad3fae237b8620d9c` | `2026-12-01` | `58` | `19` / `0` / `0` / `0` | `9` | Archived -> Folded into `maison-zoe-hardware/packages/zoe-gentle-arm/` (`39/39` tests: gentle-touch upper-limb exoskeleton with `1.5-3.0 N` force cap). |

---

## 3. Consolidation Lineage (How the 14 Archived Repositories Fold Into the 12 Active Pillars)

Zero engineering history or empirical evidence was discarded when consolidating earlier single-topic repositories. Every archived repository maps cleanly into an active canonical destination:

1. **Mathematical, Metacognitive & Creative Core -> `Zoe` (`1be5eccb3bf0...`):**
   - `Zoe-Autonomy` (`3c87d41fbc6a...`, `152` files, `11` test suites) -> `Zoe/components/Zoe-Autonomy/` (`kloster_calculus.py`, `multimodal_safety.py`, `HospitalLifelinesCascade`, `GAM-1`).
   - `Zoe-Swellmark-Suite` (`7d5da1d6b785...`, `2,101` files, `11` Rust + `69` C/C++ + `94` test suites) -> `Zoe/components/zoe-swellmark/`, `Zoe/poetic-resonance-engine/`, and `Zoe/edge_core/`.
   - `gem-helen` (`c7b736f7eef0...`, `17` files) -> `Zoe/components/gem-helen/` and `Zoe/evidence/kloster-theorem15/` (`1,920` HELEN Theorem 15 consensus observations).
   - `zoe-visual-archive` (`2dbfca3d68b6...`, `735` files) -> `Zoe/research/visual-archive/` (`456` byte-distinct visuals across `843` source occurrences).
   - `zoe-creative-6pack` (`8204c0409c70...`, `43` files) & `zoe-frontier-cinema` (`2bb0fda2a9da...`, `8` files) -> `Zoe/guiai-lab/guiai/gem/` and `Zoe/zoe-atelier-cgi/`.
2. **3D Neuroimaging, Voice & Cross-Modal Transducers -> `Zoe` (`1be5eccb3bf0...`):**
   - `brain-gem` (`a04903564916...`, `31` files) -> `Zoe/dorothy-brain-observatory/` and `Zoe/components/brain-gem/`.
   - `zoe-voice` (`f1fddd83a7d0...`, `234` files, `17` test suites) -> `Zoe/evidence/voice/`, `Zoe/evidence/voice-choral/`, and local `:8766` Kokoro / 44-segment vocal tract runtime.
   - `zoe-acoustic-bridge` (`f6e6de1beae7...`, `19` files) -> `Zoe/companions/zoe-acoustic-bridge/`.
3. **Five Assistive Exoskeleton, Optical, Capsule & E-Textile Kits -> `maison-zoe-hardware` (`7159974af66e...`):**
   - `zoe-gentle-arm` (`b160c9ad270a...`) -> `maison-zoe-hardware/packages/zoe-gentle-arm/` (`39/39` tests).
   - `zoe-gentle-stride` (`b3c628bc8f64...`) -> `maison-zoe-hardware/packages/zoe-gentle-stride/` (`20/20` tests).
   - `zoe-binocular-eye` (`5d69f4ec1506...`) -> `maison-zoe-hardware/packages/zoe-binocular-eye/` (`4/4` tests).
   - `zoe-jewelry-case` (`5620ff68097c...`) -> `maison-zoe-hardware/packages/zoe-jewelry-case/` (`43/43` tests).
   - `zoe-smart-textiles` (`b9d52b7a9bba...`) -> `maison-zoe-hardware/packages/zoe-smart-textiles/` (`3/3` tests; combined **`109/109` passing checks**).

---

## 4. Strict Commercial Exclusion & Account Guardrails

Per `scripts/harvest_zoe_universe_v37.py` (`FORBIDDEN_COMMERCIAL`) and `08-verification-and-crosswalk/verify_zoe_master.py`, the following **`6` commercial or standalone non-Zoe repositories** are excluded from source harvesting and never copied into `Zoe-Master`:

| Excluded Commercial / Standalone Product | Boundary Enforcement in `Zoe-Master` |
| :--- | :--- |
| `Chalkboard` | Excluded (`0` source files copied; referenced only as a non-Zoe standalone boundary entry in `commercial_excluded`). |
| `ablation` | Excluded (`0` commercial decompiler source files copied; only public peer-reviewed `Paper #26` min-cut equations and pseudonymized SHA-384 benchmark summaries appear). |
| `cerotto` | Excluded (`0` source files copied; enforced by `FORBIDDEN_COMMERCIAL` in harvester and master verifier). |
| `fieldglass` | Excluded (`0` commercial source files copied; isolated cleanly per `AGI-ROADMAP.md` priority #8). |
| `kevlar` | Excluded (`0` commercial source files copied; cited strictly as the external MCP content-disarm firewall companion in `Paper #40`). |
| `nuclide-cryptogate` | Excluded (`0` source files copied; Zoe's 38-family Cryptanalysis Observatory uses only self-generated offline educational test vectors in `guiai.gem`). |

- **GitHub Account Invariant:** All `26/26` repository URLs point exclusively to `https://github.com/Nicholas-Michael-Kloster/<repo>`. Zero links to the legacy `Nicholas-Kloster` account exist.
- **Constitutional Invariants:** `measurement != evidence != belief update != action`, `advisory_only=True`, `clinical_action_authorized=False`, `medical_device_cleared=False`, `neural_implant_interface_cleared=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`.
