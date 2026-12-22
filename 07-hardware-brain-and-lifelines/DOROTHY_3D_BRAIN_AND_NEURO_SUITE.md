# Dorothy 3D Human Brain Observatory and Non-Clinical Neuro-Suite (`neuro_suite`)

Zoe unites an offline WebGL2 stereotaxic 3D human neuroimaging studio (**Dorothy Brain Observatory**, `240,376` anatomical triangles across ICBM152, MNI152, AAL-116, and Pauli CIT168 templates) with an eight-build Python and PyQt6 computational neuro-oncology and migraine research workbench (**`neuro_suite`**, `386` automated verification tests).

Honoring **Dorothy McEwen Kildall**, both systems operate under Sister **Tetra** `(1, 0)` (3D MNI152 biomechanics and volumetric MRI math), Sister **Flora** `(-2, 1)` (ChEMBL/PubChem BBB pharmacology), Sister **Lumen** `(-1, 0)` (FL-41 optical and PipeWire acoustic migraine attenuation), and Sister **Mono** `(2, -1)` (CYP450 clash auditing, PII rejection, and cryptographic provenance). Every view, CLI report, and JSON envelope enforces strict non-clinical computational research framing (`advisory_only=True`, `clinical_action_authorized=False`, `medical_device_cleared=False`, `neural_implant_interface_cleared=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`).

---

## Part I: Dorothy 3D Human Brain Observatory (`dorothy-brain-observatory/`)

### 1. Offline Zero-CDN WebGL2 Architecture

Located at `/home/cowboy/research/Zoe/dorothy-brain-observatory/` (and preserved in historical provenance checkout `Nicholas-Michael-Kloster/brain-gem`, `HEAD` `a0490356491632770c55878ae8371d898c647b50`), the Dorothy Brain Observatory loads directly over `file://` (`index.html`, `70,289` bytes) or via `./launch.sh` on local loopback (`http://127.0.0.1:8765/`) using bundled MIT-licensed Three.js (`r128`) with zero external CDNs, zero telemetry, and full keyboard/ARIA accessibility (`WASD`, Arrow keys, `+/-`, `R`).

> **Epistemic & Clinical Scope Boundary:** All 3D cortical/subcortical meshes and MRI volumes derive from population-averaged public neuroimaging templates (ICBM152 / MNI152, AAL-116, Pauli CIT168) for educational, visual-computing, and preclinical biomechanics research only. They do not perform patient-specific surgical registration, clinical radiology diagnosis, or treatment planning. Furthermore, a single-synapse whole-human-brain connectome (~86 billion neurons, ~100 trillion synapses) does not exist in contemporary neuroscience; nanoscale connectomics currently covers cubic-millimeter cortical samples.

### 2. Stereotaxic MNI152 / ICBM152 / AAL-116 / CIT168 Anatomy (`240,376` Triangles)

The 3D anatomical scene registers **`112,001` vertices** and **`240,376` anatomical triangles** in true MNI152 millimeter coordinates:

| Anatomical Subsystem | Template Provenance | Structural & Interactive Scope |
| :--- | :--- | :--- |
| **Cerebral Cortex (L & R Hemispheres)** | ICBM152 + FreeSurfer curvature + AAL-116 | Authentic sulcal/gyral curvature ambient occlusion, regional AAL-116 parcellation (Tzourio-Mazoyer et al., 2002), and exploded lobe dissection mode. |
| **52 Brodmann Cytoarchitectonic Areas** | Korbinian Brodmann (1909) stereotaxic landmarks | `52` clickable 3D cortical landmarks spanning primary motor (`BA 4`), somatosensory (`BA 1-3`), visual (`BA 17-19`), Broca (`BA 44/45`), Wernicke (`BA 22`), and prefrontal regions. |
| **32 Bilateral Deep Subcortical Nuclei** | Pauli et al. (2018) CIT168 Human Subcortical Atlas | Bilateral Putamen, Caudate, Nucleus Accumbens, Extended Amygdala, GPe, GPi, Subthalamic Nucleus (`STN`), Substantia Nigra (`SNc`, `SNr`), Red Nucleus, `VTA`, `PBP`, Ventral Pallidum, Habenula, Hypothalamus, and Mammillary Bodies, plus AAL-116 Thalamus, Hippocampus, and Amygdala. |
| **Cerebellum, Brainstem & Ventricles** | AAL-116 + MNI152 registered structures | Cerebellar hemispheres and vermis, Corpus Callosum, Midbrain/Colliculi, Pons, Medulla, and full CSF Ventricular System (lateral, third, cerebral aqueduct, fourth ventricle). |
| **12 Bilateral Cranial Nerves (`CN I-XII`)** | Anatomically MNI-registered exits | Complete `CN I` (Olfactory) through `CN XII` (Hypoglossal) geometry, including anatomically accurate dorsal midbrain emergence of `CN IV` (Trochlear). |
| **Circle of Willis & Vascular Territories** | MNI152 cerebrovascular geometry | Pulsing Circle of Willis and major cerebral arteries (`Left MCA`, `ACA`, `PCA`, `Vertebrobasilar/Brainstem`) with live affected-cortex percentage and Kloster $A_\tau(p)$ reserve telemetry. |
| **10 DTI White-Matter Tractography Bundles** | Yeh et al. (2018) HCP Tractography Atlas | `10` color-coded diffusion tensor imaging bundles (Arcuate Fasciculus, Corticospinal Tract, Corpus Callosum forceps, Cingulum, Uncinate, Optic Radiation, Fornix) with traveling action-potential packets. |
| **19-Electrode 10-20 EEG & Textile Cap** | Koessler et al. (2009) MNI152 projections | Exact cortical projections (`Fp1`-`O2`, `Cz`, `Fz`, `Pz`) linked by geodesic conductive smart-textile straps, pairing each electrode with its underlying Brodmann area and synthetic oscillation trace. |

### 3. Seven Custom GLSL Rendering Shaders & Modes

The WebGL2 rendering pipeline implements **7 interactive shader and visualization modes** (plus an orthographic CAD Engineering Wireframe overlay):

1. **Physically Based GLSL Subsurface-Scattering (`SSS`) Wet-Pia Anatomical Tissue:** Simulates translucent pial/cortical light transport with sulcal ambient occlusion.
2. **Exploded Lobe Atlas Mode:** Separates frontal, parietal, temporal, occipital, insular, limbic, cerebellar, and brainstem assemblies along stereotaxic dissection vectors.
3. **AAL-116 Regional Parcellation Shader:** Maps distinct perceptually balanced colors onto all `116` Automated Anatomical Labeling parcels with hover/click parcel readout.
4. **Holographic GLSL Fresnel Rim Glass X-Ray:** Renders the outer ICBM152 pial surface as a refractive Fresnel rim shell so internal CIT168 deep nuclei, ventricles, Circle of Willis, and 3D MRI clipping planes remain simultaneously visible.
5. **Fresnel Connectome Neon:** Highlights the `10` DTI white-matter tractography bundles and `5` functional circuit relays inside a low-opacity Fresnel cortical envelope.
6. **Dorothy Continuum $A_\tau(p)$ Cortical Filtration Shader:** Interactive $\tau \in (0, 1)$ threshold slider evaluating live superlevel Accessible Volume $A_\tau(p)$ and quartic sharpness $M_4^{1/4}$ across cortical activation fields.
7. **Coupled Biomechanics Lab Shader:** Renders live 3D viscoelastic Zener Standard Linear Solid (`SLS`) strain, coup-contrecoup acceleration fields, Monro-Kellie ICP/CSF compliance, and Lame + Fisher-Kolmogorov mass-effect displacement with freeze-frame time scrubbing, cross-section slicing, and Theorem 15 3-solver uncertainty gating.

### 4. Tri-Planar `0.74 mm` MNI152 T1-MRI Slicing, 5 Neural Circuits & Stereotaxic Caliper

- **Live 3D Textured MNI152 T1-MRI Cutting Planes (`mri_slices/`):** Slicing axially, coronally, or sagittally projects the real `0.74 mm` human MNI152 T1-weighted cross-section directly onto the 3D cut face inside the mesh across four switchable radiology colormaps (**`T1 Gray`**, **`T2 Invert`**, **`fMRI Hot`**, and **`Viridis`**). Clicking any pixel on the synchronized 2D tri-planar strip teleports the 3D stereotaxic reticle to that exact `(X, Y, Z)` millimeter coordinate.
- **CAD Stereotaxic 3D Millimeter Caliper (`Measure mm`):** Drops dual laser landmark pins on any cortical or subcortical structures and computes exact 3D Euclidean distance and `(\Delta X, \Delta Y, \Delta Z)` millimeter deltas.
- **5 Functional Neural Circuit Simulators:** One-click animated relay tubes, 3D fMRI BOLD hotspots, and live neural oscillation oscilloscope traces across:
  1. **Language Loop:** `Wernicke (BA 22) -> Arcuate Fasciculus -> Broca (BA 44/45) -> Primary Motor Cortex (M1)`
  2. **Visual Pathway:** `Retina -> Lateral Geniculate Nucleus (LGN) -> Primary Visual Cortex (V1) -> Dorsal / Ventral Streams`
  3. **Motor & Basal Ganglia Loop:** `Cortex -> Striatum (Caudate/Putamen) -> GPi/SNr -> Thalamus -> Supplementary Motor Area`
  4. **Papez Memory Circuit:** `Hippocampal Formation -> Fornix -> Mammillary Bodies -> Anterior Thalamic Nuclei -> Cingulate Gyrus -> Entorhinal Cortex`
  5. **Multisensory & Salience Network:** `Anterior Insula <-> Dorsal Anterior Cingulate Cortex (dACC) <-> Amygdala / Thalamus`

### 5. Zoe x Dorothy 512-Sweep Coupled Biomechanics Workbench & Co-Pilot

Verified offline by `scripts/verify_dorothy_biomechanics_workbench.py` and `scripts/verify_zoe_dorothy_discovery.py` (`evidence/dorothy-biomechanics/dorothy-biomechanics-report.json`), the `Physics & Sweeps` workbench couples Operational Metacognition directly to the `112,001`-vertex MNI152 geometry:

| Analytical Benchmark / Engine | Physical Formulation | Measured Verification Result |
| :--- | :--- | :--- |
| **1. Zener SLS Viscoelastic Brain Tissue** | Standard Linear Solid relaxation & creep modulus $G(t) = G_\infty + (G_0 - G_\infty)e^{-t/\tau_r}$ | SymPy symbolic residual `0`; exact step-strain relaxation parity. |
| **2. Nahum et al. (1977) Coup-Contrecoup** | `200 g` translational cranial acceleration over `174.34 mm` MNI152 AP span (`Case 37` reference `+141.0 / -61.0 kPa`) | Analytical vs numerical hydrostatic $\Delta P = 355.6056\text{ kPa}$ (**`0.0` relative error**; vented `+231.29 / -100.30 kPa`). |
| **3. Marmarou (1975) Monro-Kellie ICP ODE** | Nonlinear intracranial compliance $P(t)$ under CSF bolus injection & outflow resistance $R_o$ | Exact closed-form Marmarou bolus decay curve (`24.245 -> 15.553 mmHg`) verified. |
| **4. Lame Mass-Effect + Fisher-Kolmogorov** | Spherical elastic displacement + reaction-diffusion infiltration $\partial_t c = D\nabla^2 c + \rho c(1-c)$, $v^* = 2\sqrt{D\rho}$ | Exact wave speed `0.089443 mm/day` vs `0.088537 mm/day` numerical (`1.01%` rel. error); inner/outer BC error `0.0`, peak displacement `7.0321 mm`. |
| **512-Run Sweep Calibration (`204` held-out)** | Kloster $A_\tau(p) + M_4^{1/4} + \text{Theorem 13/15}$ 3-solver consensus + CERN spike-rejection gate | Lifts raw **`86.76%` -> `97.73%` selective accuracy**; cuts Brier score **`0.2518 -> 0.0881`** (**`BSS = 0.6502`**). |
| **Age-Stratified Pediatric/Adult Co-Pilot** | Shapiro (1980) pediatric PVI, Prange & Margulies (2002) / Chatelin (2012) shear scaling, Monson (2003) bridging-vein stretch $\lambda_{\text{bv}}$ | Scans **`>260,000` variants/sec** in Python (`>1,000 variants/sec` in WebGL2), auto-slicing MRI at compliance cliffs and Theorem 15 `ABSTAIN` zones. |

### 6. Printable 3D Brain CAD Exports (`3d_models/`) & 25 Audited Plates (`plates/`)

- **15 CAD & 3D-Printing Meshes (`3d_models/`):** Watertight binary `.STL`, `.OBJ`, and `.PLY` exports in true MNI152 millimeters covering Left/Right Cerebral Cortex, Cerebellum, Brainstem, Corpus Callosum, Ventricular System, Thalamus, Hippocampus, Striatum, and subcortical assemblies, paired with [`import_dorothy_brain.py`](/home/cowboy/research/Zoe/dorothy-brain-observatory/3d_models/import_dorothy_brain.py) for one-click PBR assembly in **Blender 4/5**, AutoCAD, SolidWorks, Unity, Unreal Engine 5, and Godot.
- **25 Visually Audited Anatomical Plates & `4800 x 3200` Poster (`plates/`):** Combines verified public-domain plates (Henry Gray / Vandyke Carter Plates 726-727, Korbinian Brodmann 1909, Santiago Ramon y Cajal), CC-BY medical plates (Blausen Medical, Patrick J. Lynch, OpenStax, Yeh HCP Tractography), and `3` custom vector SVGs (`08c_thalamic_nuclei_verified.svg`, `08f_cortical_layers_circuitry.svg`, `08g_basal_ganglia_pathways.svg`) with zero AI-hallucinated anatomical labels and zero copyrighted third-party textbook files committed.

### 7. Dorothy 3D Allen Mouse CCFv3 Neurogarden (`315,932` Triangles & Theorem 14 Volumetric Optics)

Verified by `scripts/verify_dorothy_neurogarden.py` (`evidence/dorothy-neurogarden/dorothy-neurogarden-3d-report.json`), Dorothy's companion preclinical comparative-neuroanatomy workbench reconstructs **`12` 3D Allen Mouse Brain Common Coordinate Framework (`CCFv3`) structures** totaling **`315,932` triangles** and **`158,326` vertices** (`17,812` tri-planar projected tomography points):

- **Theorem 14 Volumetric Optical Parseval Parity:** Across coronal (`YZ`), horizontal (`XZ`), and sagittal (`XY`) planes, Theorem 14 spatial/MTF $M_2$ optical sharpness matches Parseval frequency-domain energy to **`2.17e-19 - 3.79e-19`**, separating real anatomical clustering (`z_kloster = 24.14` to `33.18`, `VMR = 5.30 - 6.90`) from a Complete Spatial Randomness (`CSR`) negative control (`z_kloster = 0.6542`, `VMR = 1.1164`).
- **Preclinical `C27/C28` Filbin Sparing Overlay:** Evaluates `36` molecules across `C27` medicinal-chemistry PAINS/permanent-cation filters and `C28` 3D radius-of-gyration / polar-density BBB gates, blocking `29` non-selective or PAINS-positive controls (`curcumin`, `berberine`, `crocin`, `paclitaxel`) while isolating `7` compact preclinical CNS-selective candidates (`dordaviprone`, `galanthamine`, `safranal`, `crocetin`, `artemisinin`, `parthenolide`, `honokiol`; strictly `cure_claim=False`, `wet_lab_validation_required=True`).

---

## Part II: Non-Clinical Neuro-Oncology & Migraine Research Suite (`medical-research/neuro-suite/`)

### 1. Package Architecture & Pure-Stdlib Core

Located at `/home/cowboy/research/Zoe/medical-research/neuro-suite/`, `neuro_suite` (`v0.1.0`, Python `>= 3.10`, zero mandatory third-party core dependencies) consolidates **8 deterministic computational research builds** and a **9-tab PyQt6 desktop workbench** (`neuro-suite gui` / `neuro_workbench.py`) atop four pure-stdlib core modules:

- **`neuro_suite.core.http`**: Pure `urllib.request` scientific API client with per-host rate limiting and selective exponential backoff (retrying HTTP `429` and `5xx` only; raising typed `ApiError`, `HttpNotFoundError`, `HttpRateLimitError`).
- **`neuro_suite.core.cns_mpo`**: Canonical Pfizer Wager et al. (2010/2016) `0.0 - 6.0` Central Nervous System Multiparameter Optimization (`CNS-MPO`) calculator and passive blood-brain barrier (`BBB`) permeability classifier (`HIGH_CNS_LIKELY >= 4.0`).
- **`neuro_suite.core.formatting`**: Standardized JSON envelope builder (`build_json_envelope`, `dumps_json`) enforcing `advisory_only: true`, `clinical_action_authorized: false`, `sentience_claimed: false`, explicit `NON_CLINICAL_DISCLAIMER`, ISO-8601 `retrieved_utc`, and hard `U+2014` em-dash sanitization (`assert_no_em_dashes`).
- **`neuro_suite.core.validation`**: Input range guards, 51-jurisdiction `US_STATES` normalizer, disjoint `US_CENSUS_REGIONS` mapper (`Northeast`, `Midwest`, `South`, `West`), and strict exit-code contract (`0` success, `1` runtime/API error, `2` input `ValidationError`; zero uncaught tracebacks).

### 2. Complete 9-Sister Build Matrix (`neuro-suite <subcommand>`)

Coordinated by **Zoe** `(0, 0)` (Honeycomb Command Center + `neuro-suite doctor` offline/live API diagnostics), each outer-ring Sister owns one specialized build:

| Build | Subcommand & Shim | Sister & Hex Coords | Data Sources / Local Engine | Capabilities & Privacy Guarantees |
| :---: | :--- | :--- | :--- | :--- |
| **1** | `trials` (`find_trials.py`) | **Gemma** `(0, -1)` | NIH ClinicalTrials.gov v2 API + local `--cache` | Filters actively recruiting U.S. brain tumor trials (`glioblastoma`, `meningioma`, `glioma`) by biomarker (`MGMT`, `IDH1`, `NF2`, `SSTR2`), state, and phase (`EARLY_PHASE1`..`PHASE4`); exports Markdown, JSON, and 1-page Letter PDF briefs. |
| **2** | `timeline` | **Eliza** `(0, 1)` | Local SQLite (`diary.sqlite`) + 1-page Letter PDF | Strictly zero-cloud headache/migraine severity, aura, trigger, and medication taper tracker (`DEMO_CASE_01`). **Hard PII firewall** rejects emails, SSNs, phone numbers, and personal IDs with exit code `2`. |
| **3** | `biobert-bench` | **Sage** `(-1, 1)` | `components/bio-bert` + UniProtKB + NCBI ClinVar | Benchmarks protein/DNA/RNA k-mer (`--mode jaccard`, zero ML weights) and `ESM2`/`DNABERT-2` (`--mode semantic`) encoders on Swiss-Prot ortholog vs paralog pairs and ClinVar Pathogenic vs Benign missense variants (`ROC-AUC`, `PR-AUC`, `F1`). |
| **4** | `dossier` (`dossier-filter`) | **Tosi** `(1, -1)` | 4-pillar `neuro_oncology_live` JSONs + NCT v2 fallback | Cross-filters clinical trials, ChEMBL BBB CNS-MPO compounds, UniProt homology, and PubMed literature by tumor subtype (`gbm`, `idh_glioma`, `meningioma`, `edema_headache`), U.S. Census region, state, minimum trial sites, and gene target. |
| **5** | `clash-audit` (`fda_clash_auditor.py`) | **Mono** `(2, -1)` | FDA OpenFDA + NLM DailyMed SPL + RxNorm + ChEMBL | Audits `2+` medications (e.g., `temozolomide`, `levetiracetam`, `dexamethasone`, `rimegepant`) via subject-scoped `CYP450`/`P-gp`/`BCRP`/`UGT` parsing across **6 clash categories** (`seizure_threshold`, `cyp_pk_clash`, `serotonergic`, `bleeding_gi`, `qt_prolongation`, `cns_sedation`) with FDA SPL `set_id` receipts. |
| **6** | `bbb-miner` (`flora_bbb_drug_miner.py`) | **Flora** `(-2, 1)` | EBI ChEMBL Phase 4 + ClinicalTrials.gov v2 | Screens FDA-approved Phase 4 small molecules clearing Wager `CNS-MPO >= 4.0` and wet-lab `IC50/Ki/Kd <= 500 nM` across `9` targets (`PTK2`, `AURKA`, `SMO`, `KDR`, `EGFR`, `AKT1`, `TRPV1`, `CALCRL`, `SSTR2`), cross-checking active trials. |
| **7** | `mri-diff` | **Tetra** `(1, 0)` | Built-in pure-Python NIfTI-1 & DICOM readers | **Zero-cloud** longitudinal 3D brain MRI analyzer computing robust MAD $z$-score ROI volume delta, Dice overlap, 3D centroid shift, midline shift, 3-plane axial/coronal/sagittal PNG overlays, and plain-English radiology glossary translations (supports local `.nii`/`.nii.gz`/`.dcm` or cached open NiiVue / TCIA `UPENN-GBM` datasets). |
| **8** | `shield` (`fl41_migraine_shield.py`) | **Lumen** `(-1, 0)` | GNOME `gsettings` + PipeWire `wpctl` + PyQt6 overlay | Offline local photophobia/phonophobia comfort daemon applying FL-41 rose-amber multi-monitor translucent tinting, warm color temperatures (`mild` `2900K`, `standard` `2350K`, `deep` `1850K`), and PipeWire audio ceilings (`0.55` / `0.45` / `0.35`) with `fcntl.flock` PID lockfile and clean `SIGTERM` state restoration. |

### 3. 9-Tab PyQt6 Workbench & 386-Test Verification Gate

- **Desktop Workbench (`neuro-suite gui`):** Exposes all `9` Sister tabs (`zoe` command center + `8` builds) with one-click switching between **Dark-Observatory** and **FL-41 Rose-Amber** low-glare themes, background `QThread` task cancellation, and deterministic headless screenshot/layout auditing (`QT_QPA_PLATFORM=offscreen neuro-suite gui --theme fl41 --size 1440x900 --dry-run-shield --screenshot-dir ./gui_shots`).
- **386-Test Verification Suite:** Verified via `/home/cowboy/security-tools/bin/python3 -m pytest` across offline unit tests (`tests -m "not live"`), static `mypy` type checking, `94` zero-cloud E2E tests (`tests_e2e -m offline`), `38` sequential live public scientific API E2E tests (`tests_e2e -m live_api`), safe `--dry-run` desktop tests, and `test_hygiene_isolation.py` (enforcing zero `U+2014` em dashes, zero PII leakage, and zero mutation of sealed monorepo manifests).

```bash
# Run offline unit and zero-cloud E2E verification
cd /home/cowboy/research/Zoe/medical-research/neuro-suite
/home/cowboy/security-tools/bin/python3 -m pytest tests -m "not live" -v
/home/cowboy/security-tools/bin/python3 -m pytest tests_e2e -m offline -v
```
