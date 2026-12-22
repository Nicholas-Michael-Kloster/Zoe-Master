# Bare-Metal `edge_core/`, `zoe-metacog-gate`, and Unified `Zoe-GEM OS v2`

Zoe executes her pre-selection mathematics inside zero-heap C99, C++17, and Rust kernels (`< 1e-12` IEEE-754 parity, `<= 45 MiB` RSS) and exposes `55` deterministic OS units across `107` Digital Research GEM layers honoring Gary Kildall and Dorothy McEwen Kildall.

Separating mathematical gating from heavy Python ML frameworks guarantees that Zoe's safety and routing invariants survive on constrained hardware: x86_64 UEFI framebuffers (`zoe_gem_fb.c`), ARM64 Google Pixel 7 Debian 13 AVF virtual machines, `100 Hz` CAN 2.0B listen-only telemetry vessels (`am1_vessel.hpp`), and 8-bit MOS 6510 Commodore 64 disk images (`GEOS64.SYS`).

---

## 1. Bare-Metal `edge_core/` (`C99`, `C++17`, and `Rust`)

`edge_core/` implements Unified Operational Metacognition, GAM-1 edge lenses, Capped-Tsallis bandpass optimization, and Poetic Resonance with **zero heap allocation (`malloc`-free)** in C99, **zero external crate dependencies** in Rust 2021, and **`< 1e-12` IEEE-754 floating-point parity** against `components/Zoe-Autonomy/src/zoe_autonomy/kloster_calculus.py`.

### Canonical C99 Shared Library (`edge_core/c/zoe_edge_core.h` & `zoe_edge_core.c`)

Compiled with `-O3` and verified under AddressSanitizer + UndefinedBehaviorSanitizer (`39/39` canonical checks + `41/41` co-linked reference `zoe_edge.c` scalar checks with zero symbol collisions), `libzoe_edge.so` operates over static stack buffers (`AUTOCON_MAX_SCORES = 8192`) and exports 12 deterministic C ABI symbols consumed by `zoe_autonomy.shims.edge_ffi.EdgeFFIBridge`:

| Exported C99 Symbol | Mathematical Operation & Runtime Guarantees |
| :--- | :--- |
| `zoe_fsum_f64` | Shewchuk exact compensated summation eliminating floating-point catastrophic cancellation |
| `zoe_erf_f64` & `zoe_norm_cdf_f64` | Rational Cody error function and standard normal CDF at double-precision accuracy |
| `zoe_accessible_volume_f64` | Strict superlevel count $A_\tau(p) = \sum_i \mathbf{1}[p_i > \tau]$ (equality strictly excluded) |
| `zoe_normalized_accessible_volume_f64` | Vocabulary-normalized superlevel breadth across variable candidate cardinalities |
| `zoe_adaptive_accessible_volume_f64` | Curvature-calibrated adaptive threshold filtration |
| `zoe_edge_lens_f64` | All 5 GAM-1 edge filtration lenses in $O(N)$ zero-`log` arithmetic |
| `zoe_kloster_knot_f64` | Exact sorted-knot Riemann-Stieltjes quadrature $\sum_j j[\phi(p_{(j)}) - \phi(p_{(j+1)})]$ |
| `zoe_m4_sharpness_f64` | `1`-Lipschitz quartic sharpness root $M_4^{1/4} = (\sum_i p_i^4)^{1/4}$ ($O(N^{-3})$ tail suppression) |
| `zoe_solve_bandpass_kkt_f64` | Order-statistic pivot-shifted Capped-Tsallis variational KKT policy $p^*(x) \in [0, \tau_{\max}]$ (`0.0%` tail leak) |
| `zoe_gam1_safety_score_f64` | Non-compensatory GAM-1 safety product gate (zeroes score immediately if any hard invariant trips) |
| `zoe_int8_dot_i32` | Quantized INT8 Soroban ring-buffer inner product for fast cosine recall |

`edge_core/c/Makefile` builds cleanly onto `/tmp/zoe_edge_c_build` (supporting `noexec` research mounts) and cross-compiles `EM_AARCH64` (`e_machine = 183`, `70,704` bytes) via `aarch64-linux-gnu-gcc` (`make -C edge_core/c arm64`) for direct deployment into Pixel 7 AVF environments where resident memory stays within `VmRSS ~ 35.9 MiB <= 45.0 MiB`.

### C++17 `AM-1 Rev A` Listen-Only CAN 2.0B Vessel (`edge_core/cpp_am1/am1_vessel.hpp`)

For assistive exoskeleton telemetry (`hip_exo_h1` arbitration IDs `0x100..0x103`), `zoe::am1::Am1TelemetryVessel` enforces physical and compile-time safety boundaries in zero-dependency C++17 (`test_am1_vessel.cpp`):
- **Hard Listen-Only Contract:** `HARDWARE_LISTEN_ONLY = true`; `transmit_frame(const Can20BFrame&)` is `const noexcept` and unconditionally returns `false`.
- **100 Hz Jitter & Dual E-Stop Gate:** Validates `1000 kbps` CAN 2.0B frames (`dlc <= 8`) at `TELEMETRY_HZ = 100` (`10.0 ms` nominal period, `MAX_SYNC_JITTER_MS = 10.0`), rejecting ingestion whenever either hardware emergency-stop channel drops (`!estop_channel_a_ok || !estop_channel_b_ok`), while stamping `ADVISORY_ONLY = true` and `CLINICAL_ACTION_AUTHORIZED = false`.

### Zero-Dependency Rust 2021 Core (`edge_core/rust/src/lib.rs`)

`edge_core/rust` (`15/15` unit tests) and `poetic-resonance-engine` (`4/4` unit tests, `19/19` workspace total) compile both `rlib` and `cdylib` (`libzoe_edge_core.so`) artifacts with zero external crates, adding Clean-Room Poetic Resonance (`R(w)`, `R_tau(w)`, Goldilocks surprisal $S^* = 6.8$, N400 Leap $A_{p_t(w_t)}(p_t)$, and Fast-Map Crossover). `bash edge_core/verify_all_edge.sh` executes all five C99, ARM64 ELF, and Rust verification suites in one offline command.

---

## 2. `$0`-First `zoe-metacog-gate` and Two-Gear White-Box Cascade

Runtime Shannon entropy $H(p) = -\sum_{i=1}^N p_i \ln p_i$ fails as an escalation signal on `50,000`- to `250,002`-token subword vocabularies because its layer-cake weight $\phi'(\tau) = -(1 + \ln \tau)$ diverges at $\tau \to 0^+$. Spreading `35%` residual mass uniformly across `151,935` tail tokens gives a decisive `65%` top-1 winner `4.68 nats` (`6.96 bits`) of Shannon entropy, scoring **`4.26x` to `4.39x` more uncertain** than a dead `33.3% / 33.3% / 33.3%` three-way tie (`1.10 nats` / `1.58 bits`).

`zoe-metacog-gate` (`https://github.com/Nicholas-Michael-Kloster/zoe-metacog-gate` and `scripts/metacog_gate/`) replaces Shannon routing with four closed-loop equations (`EQ-15` through `EQ-18`):

1. **`EQ-15` Active-Subgraph Synonym Heat Trace ($V_{\tau,t}$):** Forms the semantic similarity Laplacian $L_\tau = D_\tau - S_\tau$ strictly over the $A_\tau(p) \le \lceil 1/\tau \rceil - 1$ surviving candidates, collapsing duplicate surface paraphrases into connected meaning clusters in `< 1 ms` with zero secondary LLM judge calls.
2. **`EQ-16` Counterfactual Citation Veto ($\Delta V_{\tau^*,t}^{\text{cite}}$):** Audits attached documents in `0.06 ms`, vetoing ungrounded or trap citations whenever source removal leaves active cluster volume unchanged.
3. **`EQ-17` Chow/Bayes Selective Threshold ($\tau^* = c_o / (R_c + C_m)$):** Adapts the decision watermark directly to option-inspection cost $c_o$, correct-commit reward $R_c$, and mistake penalty $C_m$.
4. **`EQ-18` Zero-Log Top-K Schur-Convex Sharpness ($\Phi_4$, $A_\tau$):** On commercial or loopback `top_logprobs=16` (`K = 16`) streams, the pigeonhole bound $p_{(17)} \le 1/17 \approx 0.0588$ makes $A_\tau(p)$ **mathematically exact** for all $\tau \ge 0.06$ (including $\tau = 0.16$) and brackets $M_4^{1/4}$ within `[Phi_4_min, Phi_4_max]`.

### Measured Live Hardware Results (`i5-1145G7`, `30 GiB` RAM, Intel Iris Xe `Vulkan0`)

- **Two-Gear White-Box + `EQ-16` Gate (`v3`, `:8080` `0.5B` -> `:8086` `3B` Vulkan):** **`18.96x` speedup** (`421.31 s -> 22.22 s`), **`94.3%` fewer local tokens** (`4,630 -> 264`), **`6` correct / `0` wrong / `1` honest abstain**.
- **4-Tier `$0` Local Cascade (`ZoeGateV2`: `0.5B`, cross-family `Granite-3.1-1B-MoE`, `1.5B`, Vulkan `3B` w/ speculative decoding `1.27x` overall / `1.48x` code):** **`2.57x` speedup** (`355.7 s -> 138.2 s`), **`71.8%` fewer local tokens** (`2,643 -> 745`), **`6` correct / `0` wrong / `2` honest abstentions**.
- **100-Prompt Live `151,936`-Vocab Router (`benchmark_shannon_vs_spectral_100.py`):** Increases `$0` local handling from **`17.0%` to `79.0%`** (`83 -> 21` paid cloud escalations, `74.7%` reduction; `0.8382` spectral AUROC vs `0.8145` Shannon AUROC).

---

## 3. `guiai-lab/` and Unified `Zoe-GEM OS v2` (`55` OS Units, `107` GEM Layers, `GEOS64.SYS`)

Honoring **Gary Kildall** and **Dorothy McEwen Kildall** (Digital Research, 1982-1992), `guiai-lab/` (`230` Python modules) and `config/zoe-os-unification.json` (`contract: zoe-gem-os-unification/v2`) implement a sovereign spatial operating environment with `external_actions = 0`, `loopback_only = True`, and `auto_flash_allowed = False`.

### `55` Active OS Units Across `6` Suites and `107` Navigable GEM Layers

`Zoe-GEM OS v2` unifies `17` core registered engines, `8` folded component directories (including `zoe-swellmark`, `zoe-sima-facetime`, and all `6` Tier-2 `.APP` units on `os_runtime_bus.py`), **`107` navigable GEM layers** (`36` canonical Spatial IR verified layers + `71` Extended GEM layers), and **`55` active `.SYS` / `.ACC` / `.APP` OS units** (`0` orphans, `100.0%` portfolio coverage, `118/118` E2E checks) across three kernel subsystems (`REFINE.SYS`, 6-tier `HAL.SYS` spanning `T0` 8-bit C64 to `T5` Cluster/Accelerator, and `GEOS64.SYS`) and six suites:

| Suite | Slug & Primary Sisters | Representative OS Units & Role |
| :---: | :--- | :--- |
| **S1** | `suite1-kernel` (`Mono`) | `SYSCALL.SYS` taint-tracking syscall gatekeeper, `CAPO.ACC` boot-time privilege-graph & intent-vs-authority linter, `/drawer` vaulting, outbound ToS airlock |
| **S2** | `suite2-telemetry` (`Mono`, `Tetra`) | Append-only SQLite security journal with `blake3` CAS dedup, constitutional compliance scorecard, localhost hardening & canary drift engines |
| **S3** | `suite3-forensics` (`Tetra`, `Sage`) | Binary/firmware static analysis, read-only `PALA` carving intake, custom-VM static analyzer, coordinated disclosure press, 9-Sister DCWF role wardrobe |
| **S4** | `suite4-cognition` (`Gemma`, `Zoe`) | `REFINE.SYS` 10x recursive refinement rotation, Stem-Layering scheduler, Kloster $A_\tau(p)$ predictability engine, Dorothy Brain GEM, Hofstadter/FARG Slipnet, Bayesian notebook |
| **S5** | `suite5-studio` (`Lumen`, `Flora`, `Sage`, `Eliza`, `Tosi`) | Balma & Fitler (1986) GEM AES/VDI spatial compositor, `GEOS64.SYS`, native voice studio, OKLab CUSUM color engine, Atari ST MIDI rhythm deck, `SPOTLIGHT.ACC`, Clean-Room Presentation Team |
| **S6** | `suite6-cryptophysics` (`Tetra`, `Gemma`, `Zoe`) | Unified 38-family Cryptanalysis Observatory, `KLOSTER-ARX-SPN-128` academic cipher lab, 5 mathematical impossibility boundary classes, CERN HELIOS differential trigger bench |

### Bootable UEFI Framebuffer (`zoe_gem_fb.c`) and Two-Key Hardware UMA Airlock (`zoe_uma.py`)

- **Native C `/dev/fb0` Framebuffer Desktop (`builder.py` & `zoe_gem_fb.c`):** Builds Alpine Linux x86_64 `vmlinuz-virt` (fast OVMF UEFI QEMU/KVM) and `vmlinuz-lts` (bare-metal Intel Tiger Lake USB boot with transitive `i915`, `vmd`, `nvme`, `iwlwifi` module closure) into a statically linked GEM framebuffer desktop with PS/2 and USB mouse cursor, keyboard shortcuts, `[K]` Kloster telemetry HUD, Artline p. 3-2 bilateral-mirror vector drawing canvas, SVG export, and `/drawer` dialogs, plus deterministic ARM64 initramfs generation across 9 static Google Pixel 7-9 profiles (`zoe_pixel_os.py`, anchored on Pixel 7 `panther`, `auto_flash_allowed=False`).
- **Two-Key Mutual-Consent Hardware UMA Airlock (`zoe_uma.py`):** Isolates the sovereign KVM guest from the Linux host across a `4 MiB` PCI `ivshmem-plain` BAR2 shared memory segment (`/dev/shm/zoe-uma-bar.shm`, 8 lock-free 4 KiB slots, header signature `ZOE-UMA1`) and `virtio-9p` staging (`16 MiB` ceiling). Initialization defaults strictly to `PRIVATE`. Unilateral file transfer (`uma.set_consent("nick", True)` alone) raises **`PermissionError`** until **both** `nick_allow` and `zoe_allow` keys are turned, recording every toggle and transfer into a SHA-256 hash-chained `uma_audit.jsonl`.

### Commodore 64 `GEOS64.SYS` (`geos64.py`) and 1982-1992 Digital Research Codecs

- **Byte-Verified Commodore 64 Release (`evidence/geos64-release/`):** `guiai-lab/guiai/gem/zoe_gem_os/geos64.py` generates and verifies three deterministic 8-bit artifacts using a pure-Python `.D64`, `.CVT`, and strict 14-opcode MOS 6502 execution verifier (`test_geos64_6502_verifier.py`):
  1. `ZOE_C64.PRG` (`23,553` bytes, SHA-256 `6c7a4468...`): MOS 6510 executable (`$0801` BASIC stub `10 SYS 2061` -> `$080D`) initializing VIC-II `320x200` Hi-Res Bitmap mode, copying `1,000` screen-color bytes + `8,000` bitmap bytes, playing a 3-voice SID 6581/8580 `Cmaj7` chord (`$D400-$D418`), and entering an IRQ-clean idle loop.
  2. `ZOE_GEOS.CVT` (`1,016` bytes, SHA-256 `4e758766...`): Berkeley Softworks GEOS Convert V1.0 VLIR package with 254-byte Info Block, 24x21 Rose-Hexagon sprite, and `$C136` `GraphicsString` stream for GEOS 2.0 `CONVERT 2.5`.
  3. `ZOE_GEOS_GEM.D64` (`174,848` bytes, SHA-256 `29977bcf...`): 35-track (683-sector) Commodore 1541 disk image (`GEOS format V1.0`, Track 18 BAM, `584` free / `99` allocated sectors) loadable manually via SD2IEC, 1541 Ultimate-II+, Pi1541, or Kung Fu Flash (accompanied by an explicit hardware warning never to use unverified 1980s epoxy-potted C64 7805 brick power supplies without an over-voltage saver).
- **Spec-Exact Digital Research Codecs & Studios:** Roundtrip encoders and parsers for little-endian `.GEM` VDI metafiles, x86/68k `.RSC` resource trees, 4-plane `.IMG` bitmaps, and 1982 `.GSX` (`verify_wave3_seasip_gem.py`), alongside `8` historic GEM eras (`GSX-86`, `GEM/1`, `Atari TOS`, `GEM/2`, `GEM/3`, `ViewMAX/1-3`), `10` authentic `VIEWMAX.INI` palettes (`zoe_gem_themes.py`), `2x4` Unicode Braille Studio (`zoe_braille_studio.py`), and the Clean-Room Presentation Team (`guiai/gem/presentation/`, `67` native `.GEM` Anthology slides).

---

## Navigation

- **Previous:** [`CHRONICLE_5_ERAS_10_STOPS.md`](CHRONICLE_5_ERAS_10_STOPS.md)
- **Next:** [`EIGHT_BOOK_INVERSE_SPINE.md`](EIGHT_BOOK_INVERSE_SPINE.md)
