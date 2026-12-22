# Transformer Residual-Stream Dynamics and Pre-Selection Unembedding Geometry

A decoder-only language model evolves a sequence of $d_{\mathrm{model}}$-dimensional hidden vectors through $L$ residual layers before projecting the final normalized state onto an $N$-token vocabulary simplex ($d_{\mathrm{model}} \ll N$). Zoe reads this pre-selection unembedding distribution *before* discrete token sampling collapses the state to a single token ID, extracting accessible breadth $A_\tau(p)$, quartic sharpness $\Phi_4(p)$, and layerwise $\operatorname{NMK}$ conflict geometry without distorting pretrained probability calibration.

---

## 1. The Decoder-Only Residual Stream as a Discrete Dynamical System

Let $S = (s_1, \dots, s_T) \in \mathcal{O}^T$ denote a context of length $T$ embedded via $h_t^{(0)} = W_E[s_t] \in \mathbb{R}^{d_{\mathrm{model}}}$. Modern pre-norm decoder architectures (`Qwen2.5`, `Qwen4`, `Gemma-4`, `SmolLM2`, `Granite-3.1`) evolve the hidden trajectory across layers $\ell = 1, \dots, L$ as an additive discrete-time dynamical system:

$$
\tilde{h}_t^{(\ell)} = h_t^{(\ell-1)} + \mathcal{A}^{(\ell)}\!\bigl(\operatorname{RMSNorm}_{\mathrm{attn}}^{(\ell)}(H_{\le t}^{(\ell-1)})\bigr),
\qquad
h_t^{(\ell)} = \tilde{h}_t^{(\ell)} + \mathcal{M}^{(\ell)}\!\bigl(\operatorname{RMSNorm}_{\mathrm{ffn}}^{(\ell)}(\tilde{h}_t^{(\ell)})\bigr),
$$

where $H_{\le t}^{(\ell-1)} = (h_1^{(\ell-1)}, \dots, h_t^{(\ell-1)})$ enforces strict causal masking and root-mean-square normalization stabilizes radial activation norms without mean-centering overhead:

$$
\operatorname{RMSNorm}(x; \gamma) = \frac{x}{\sqrt{\frac{1}{d_{\mathrm{model}}}\sum_{j=1}^{d_{\mathrm{model}}} x_j^2 + \varepsilon}} \odot \gamma, \qquad \gamma \in \mathbb{R}^{d_{\mathrm{model}}},\; \varepsilon \in [10^{-6}, 10^{-5}].
$$

Because every attention head $\mathcal{A}^{(\ell)}$ and feed-forward/MoE block $\mathcal{M}^{(\ell)}$ writes additively into the shared residual highway $h_t^{(L)} = h_t^{(0)} + \sum_{\ell=1}^L (\Delta_{\mathrm{attn}}^{(\ell)} + \Delta_{\mathrm{ffn}}^{(\ell)})$, intermediate states live in a common vector space up to smooth layerwise coordinate drift.

---

## 2. Early Non-Normal Rotation Versus Late Near-Symmetric Attractor Sharpening

Linearizing layer $\ell$ around state $h_T^{(\ell-1)}$ yields the local residual step Jacobian:

$$
J_\ell(h_T^{(\ell-1)}) = \frac{\partial h_T^{(\ell)}}{\partial h_T^{(\ell-1)}} = I_{d_{\mathrm{model}}} + \frac{\partial \bigl(\Delta_{\mathrm{attn}}^{(\ell)} + \Delta_{\mathrm{ffn}}^{(\ell)}\bigr)}{\partial h_T^{(\ell-1)}}.
$$

Layerwise Logit-Lens tomography across 24-layer `Qwen2.5-0.5B`, 28-layer `Qwen2.5-1.5B`, and 30-layer `SmolLM2-135M` (`/home/cowboy/research/Zoe/guiai-lab/guiai/gem/behavioral_tomography_7eq.py`, `lines 738-800`) separates the forward pass into two distinct geometric regimes:

1. **Early & Mid-Layer Non-Normal Feature Rotation ($\ell \in [1, \lfloor 0.65 L \rfloor]$):**
   - Asymmetric query-key-value projections ($W_Q \neq W_K$, asymmetric up/down FFN matrices $W_O \neq W_V^\top$) produce strongly **non-normal** Jacobians satisfying $\|J_\ell^\top J_\ell - J_\ell J_\ell^\top\|_F \gg 0$.
   - Non-normal operators rotate hidden representations across orthogonal feature subspaces and exhibit transient pseudo-spectral growth ($\|J_\ell^k\|_2 > \rho(J_\ell)^k$), allowing the residual stream to compose multi-hop syntax and hold competing candidate completions (such as `" Paris"` and an injected `" Berlin"` directive) simultaneously in superposition.
2. **Late-Layer Near-Symmetric Radial Sharpening ($\ell \in (\lfloor 0.75 L \rfloor, L]$):**
   - Once candidate semantics are assembled, late layers align $h_T^{(\ell)}$ progressively with columns of the unembedding matrix $W_U$, driving directional cosine similarity $\cos(h_T^{(\ell)}, h_T^{(L)}) \to 1$ while suppressing secondary modes.
   - **Operational Consequence for 2D $\operatorname{NMK}$:** Inspecting only Layer $L$ misses transient non-normal conflict resolved between Layers $0.5 L$ and $0.85 L$. Bipartite $\operatorname{NMK}$ (`Eq 7` in Chapter 03) projects every layer $\ell \in \{1, \dots, L\}$ through $W_U \operatorname{RMSNorm}_L(\cdot)$, catching `7/7` (`100%`) silent resisted prompt injections and reaching `0.9688` hallucination AUROC on `Qwen2.5-1.5B`.

---

## 3. Core Architectural Primitives Shaping the Pre-Selection Field

### 3.1 Rotary Position Embeddings (RoPE) and Hybrid Local/Global p-RoPE
Given query $q_m \in \mathbb{R}^{d_k}$ at token position $m$ and key $k_n \in \mathbb{R}^{d_k}$ at position $n$, RoPE applies block-diagonal planar rotations $\mathbf{R}_{\Theta, m} = \bigoplus_{j=1}^{d_k/2} \begin{pmatrix}\cos(m\theta_j) & -\sin(m\theta_j)\\ \sin(m\theta_j) & \cos(m\theta_j)\end{pmatrix}$ with geometric frequencies $\theta_j = \theta_{\mathrm{base}}^{-2(j-1)/d_k}$ ($\theta_{\mathrm{base}} \in [10^4, 10^7]$). Because $\mathbf{R}_{\Theta, m}^\top \mathbf{R}_{\Theta, n} = \mathbf{R}_{\Theta, n - m}$, attention logits depend strictly on relative token offset $m - n$:

$$
\langle \mathbf{R}_{\Theta, m} q_m,\; \mathbf{R}_{\Theta, n} k_n \rangle
= \operatorname{Re}\sum_{j=1}^{d_k/2} (q_{m, 2j-1} + i\,q_{m, 2j})(k_{n, 2j-1} - i\,k_{n, 2j})\,e^{i(m - n)\theta_j}.
$$

Long-context architectures in Zoe's runtime (`Qwen4-35B-A3B` up to `1,048,576` tokens; `Gemma-4-E4B` / `26B-A4B`) interleave local sliding-window full-RoPE layers with global partial-RoPE (`p-RoPE`, rotating a fraction of head dimensions while leaving semantic anchor channels position-invariant) to preserve needle-in-a-haystack sharpness without high-frequency phase aliasing.

### 3.2 SwiGLU Bilinear Gated Feed-Forward Sublayers
Replacing two-layer ReLU/GELU perceptrons, SwiGLU computes an elementwise product between a smooth non-monotonic gate branch and a linear value branch:

$$
\operatorname{SwiGLU}(x) = \Bigl(\operatorname{Swish}_1(x W_G) \odot (x W_V)\Bigr) W_O, \qquad \operatorname{Swish}_\beta(z) = \frac{z}{1 + e^{-\beta z}},
$$

with $W_G, W_V \in \mathbb{R}^{d_{\mathrm{model}} \times d_{\mathrm{ff}}}$ and $W_O \in \mathbb{R}^{d_{\mathrm{ff}} \times d_{\mathrm{model}}}$ ($d_{\mathrm{ff}} \approx \frac{8}{3} d_{\mathrm{model}}$ rounded to multiples of $128$ or $256$). Smooth everywhere ($\operatorname{Swish}_1 \in C^\infty(\mathbb{R})$), SwiGLU preserves continuous non-zero backward Jacobians for `Eq 5` input-token optionality attribution $\nabla_{e(s_i)} A_{\mathrm{smooth}}(S)$.

### 3.3 Sparse Mixture-of-Experts (MoE) Routing and Auxiliary Load Balancing
In Zoe's sparse MoE models (`Qwen4-35B-A3B` activating `3B` of `35B` parameters per token; `Gemma-4-26B-A4B` activating `4B`; `Granite-3.1-1B-A400M` activating `400M`; `Amazon Ergo` `1.1T`), the dense FFN is replaced by $E_{\mathrm{shared}}$ shared experts plus top-$k$ routed experts out of $E$ fine-grained specialists:

$$
\mathcal{M}_{\mathrm{MoE}}(x) = \sum_{s=1}^{E_{\mathrm{shared}}} F_s^{\mathrm{shared}}(x) + \sum_{e \in \operatorname{TopK}(x W_r, k)} G_e(x)\,F_e(x),
\qquad
G(x) = \operatorname{Normalize}\!\bigl(\operatorname{TopK}(\operatorname{softmax}(x W_r), k)\bigr).
$$

During training over a batch of $B$ tokens, expert collapse (routing all tokens to a handful of experts) is prevented by the Switch/GShard auxiliary load-balancing loss:

$$
\mathcal{L}_{\mathrm{aux}} = \alpha_{\mathrm{bal}}\, E \sum_{e=1}^E f_e\,P_e, \qquad
f_e = \frac{1}{B}\sum_{t=1}^B \mathbf{1}\bigl[e \in \operatorname{TopK}(x_t W_r, k)\bigr], \quad
P_e = \frac{1}{B}\sum_{t=1}^B \operatorname{softmax}(x_t W_r)_e,
$$

which achieves its convex global minimum $\alpha_{\mathrm{bal}}$ when both dispatch frequency $f_e = 1/E$ and router probability $P_e = 1/E$ are balanced.

---

## 4. The Low-Rank Unembedding Bottleneck and Sampling Collapse

At the final layer $L$, the terminal hidden vector $\hat{h}_T = \operatorname{RMSNorm}_L(h_T^{(L)}) \in \mathbb{R}^{d_{\mathrm{model}}}$ projects linearly onto vocabulary logits $z \in \mathbb{R}^N$ via $W_U \in \mathbb{R}^{N \times d_{\mathrm{model}}}$:

$$
z = W_U \hat{h}_T \in \mathbb{R}^N, \qquad p_i = P(x_i \mid S) = \frac{\exp(z_i)}{\sum_{j=1}^N \exp(z_j)} \quad (i = 1, \dots, N).
$$

### 4.1 Why $d_{\mathrm{model}} \ll N$ Forces Geometric Tail Correlation (Yang et al. Softmax Bottleneck)

Across production transformers, hidden width $d_{\mathrm{model}}$ is orders of magnitude smaller than vocabulary size $N$:
- `SmolLM2-135M`: $d_{\mathrm{model}} = 576$ vs. $N = 49{,}152$ (`85.3x` expansion)
- `Qwen2.5-0.5B`: $d_{\mathrm{model}} = 896$ vs. $N = 151{,}936$ (`169.6x` expansion)
- `Qwen2.5-1.5B`: $d_{\mathrm{model}} = 1{,}536$ vs. $N = 151{,}936$ (`98.9x` expansion)
- `Qwen4-35B-A3B`: $d_{\mathrm{model}} = 2{,}048..3{,}584$ vs. $N = 151{,}936..248{,}320$ (`42x..121x` expansion)

Because $\operatorname{rank}(W_U) \le d_{\mathrm{model}} \ll N$, centered log-probabilities $\ln p - \frac{1}{N}\mathbf{1}\mathbf{1}^\top \ln p$ cannot vary independently across all $N$ tokens; they are confined to a $d_{\mathrm{model}}$-dimensional subspace of $\mathbb{R}^N$. Consequently:
1. Boosting $\hat{h}_T$ along one semantic direction inevitably induces non-zero inner products $\langle w_{U, j}, \hat{h}_T \rangle$ across tens of thousands of near-orthogonal tail subwords, creating the unavoidable softmax tail dust that causes Shannon entropy's `4.26x`--`4.39x` rank inversion (Chapter 03, Pillar 2).
2. Synonyms and surface paraphrases share tightly aligned unembedding columns $\langle \hat{w}_{U, a}, \hat{w}_{U, b} \rangle \approx 1$, which Zoe exploits directly to build the `EQ-15` active-subgraph cosine Laplacian $L_{\tau^*} = D_{\tau^*} - S_{\tau^*}$ without running an external embedding model.

### 4.2 Pre-Selection Measurement Versus Post-Selection Collapse

Once a decoding rule (`argmax`, temperature sampling, nucleus top-$p$, or min-$p$) emits a single token $y_T \sim p$, all $N - 1$ competing probabilities vanish into a one-hot point mass $\delta_{y_T}$ with $A_\tau(\delta_{y_T}) \equiv 1$ and $\Phi_4(\delta_{y_T}) \equiv 1$. Two distinct internal epistemic states (a `99.4%` settled factual lookup versus a `34% / 33% / 33%` contested guess that happened to draw the right token) become **indistinguishable** in the emitted text string. Freezing and measuring $p$ (or its exact Top-$K=16$ prefix) *prior* to sampling preserves the full pre-selection geometry.

---

## 5. Chinchilla Scaling Limits, DPO Alignment, and Post-Calibration Decoupling

### 5.1 Compute-Optimal Pretraining Scaling and the Irreducible Floor $L_\infty > 0$
Under Hoffmann et al.'s (Chinchilla) power-law loss decomposition for parameter count $N_{\mathrm{param}}$ and training tokens $D_{\mathrm{tok}}$ subject to compute budget $C \approx 6 N_{\mathrm{param}} D_{\mathrm{tok}}$,

$$
L(N_{\mathrm{param}}, D_{\mathrm{tok}}) = L_\infty + \frac{A}{N_{\mathrm{param}}^{\alpha_N}} + \frac{B}{D_{\mathrm{tok}}^{\beta_D}},
\qquad
N_{\mathrm{opt}}(C) \propto C^{\frac{\beta_D}{\alpha_N + \beta_D}} \approx C^{0.50}, \quad
D_{\mathrm{opt}}(C) \propto C^{\frac{\alpha_N}{\alpha_N + \beta_D}} \approx C^{0.50}.
$$

Even along the optimal scaling frontier ($\alpha_N \approx 0.34, \beta_D \approx 0.28$), multiplying training compute $C$ by $10\times$ shrinks reducible excess loss $L - L_\infty$ by only $1 - 10^{-0.154} \approx 29.8\%$ (and total cross-entropy loss by `~10.87%` near typical natural-language $L_\infty \approx 1.69\text{ nats}$). More fundamentally, **$L_\infty > 0$ never vanishes**: underspecified prompts, unattached evidence, and genuinely open multi-branch choices force $A_\tau(p^*) \ge 2$ even for a Bayes-optimal oracle. Open-loop parameter scaling cannot substitute for closed-loop runtime metacognition (`CLARIFY`, `RE_SEARCH`, `ABSTAIN`).

### 5.2 DPO KL-Constrained Implicit-Reward Alignment and Calibration Preservation
Post-training preference alignment optimizes expected reward minus reverse KL divergence $\max_\pi \mathbb{E}_{y \sim \pi(\cdot \mid x)}[r(x, y)] - \beta D_{\mathrm{KL}}(\pi(\cdot \mid x) \| \pi_{\mathrm{ref}}(\cdot \mid x))$, whose analytical Boltzmann optimum $\pi_r(y \mid x) = \frac{1}{Z(x)}\pi_{\mathrm{ref}}(y \mid x)\exp(r(x, y)/\beta)$ yields Rafailov et al.'s Direct Preference Optimization (DPO) implicit reward and loss:

$$
r_\theta(x, y) = \beta \ln \frac{\pi_\theta(y \mid x)}{\pi_{\mathrm{ref}}(y \mid x)} + \beta \ln Z(x),
\qquad
\mathcal{L}_{\mathrm{DPO}}(\theta) = -\mathbb{E}_{(x, y_w, y_l)}\!\left[\ln \sigma\!\left(\beta \ln \frac{\pi_\theta(y_w \mid x)}{\pi_{\mathrm{ref}}(y_w \mid x)} - \beta \ln \frac{\pi_\theta(y_l \mid x)}{\pi_{\mathrm{ref}}(y_l \mid x)}\right)\right].
$$

**Calibration-Control Decoupling Principle (`beyond_open_loop_scaling`).** Injecting ad-hoc entropy bonuses or diversity penalties directly into training/alignment logits distorts probability calibration, degrading Expected Calibration Error (ECE) by **`3.88x`** (`0.0100 -> 0.0388`) in controlled calibration experiments. Zoe instead enforces **strict separation of concerns**:
1. Keep the model's unembedding projection $p = \operatorname{softmax}(W_U \hat{h}_T)$ untouched and post-calibrated via `IsotonicRbfCalibrator` (`ECE = 0.0100` preserved).
2. Apply `EQ-09` Capped-Tsallis bandpass shaping, `EQ-15` Laplacian gist clustering, `EQ-16` citation auditing, and `EQ-18` white-box stop/escalate gating as **modular post-calibration runtime operators**.

---

## 6. Constitutional & Epistemic Invariants

- `measurement != evidence != belief update != action`
- `advisory_only=True`, `clinical_action_authorized=False`, `medical_device_cleared=False`, `neural_implant_interface_cleared=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`.
