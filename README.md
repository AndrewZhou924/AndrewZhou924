<p>
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/profile-header-mobile-dark.svg">
    <source media="(max-width: 600px)" srcset="./assets/profile-header-mobile-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="./assets/profile-header-dark.svg">
    <img src="./assets/profile-header-light.svg" width="100%" alt="Trustworthy Machine Reasoning with Foundation Models. AlphaApollo reasons, AlphaDiana measures, and AlphaHebe improves, feeding updates back into the next run.">
  </picture>
</p>

# Hi, I'm Zhanke (Andrew) Zhou

<p>
  <a href="https://andrewzhou924.github.io/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/link-website-dark.svg"><img src="./assets/link-website-light.svg" width="108" height="38" alt="Website"></picture></a>
  <a href="https://scholar.google.com/citations?user=GVXErr0AAAAJ&amp;hl=en"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/link-scholar-dark.svg"><img src="./assets/link-scholar-light.svg" width="148" height="38" alt="Google Scholar"></picture></a>
  <a href="mailto:andrewzhou924@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/link-email-dark.svg"><img src="./assets/link-email-light.svg" width="88" height="38" alt="Email"></picture></a>
</p>

I investigate **trustworthy machine reasoning with foundation models**: how to reason reliably, understand the limits of reasoning, and advance scientific discovery.

I am a Ph.D. student in the [TMLR Group](https://bhanml.github.io/group.html) at Hong Kong Baptist University, where I lead the reasoning team. I am advised by [Prof. Bo Han](https://bhanml.github.io/) and collaborate with [Prof. Jiangchao Yao](https://sunarker.github.io/).

I was a visiting student at Stanford University's [STAIR Lab](https://stair.cs.stanford.edu/team/) (January–July 2025), working with [Prof. Sanmi Koyejo](https://cs.stanford.edu/~sanmi/). Before that, I was a visiting student at Tsinghua University's [LARS Group](https://lars-group.github.io/pages/group.html) (January 2021–May 2024), working with [Prof. Quanming Yao](https://lars-group.github.io/) and [Prof. Yongqi Zhang](https://yzhangee.github.io/).

## Research foundations: Alpha systems

**Reason → Measure → Improve.** Three complementary systems connect task execution, evaluation, and improvement through feedback.

- **[AlphaApollo](https://alphaapollo.org/)** — Combines models, tools, and skills for reasoning across mathematics, software, biology, and robotics. [Code](https://github.com/tmlr-group/AlphaApollo) · [Paper](https://arxiv.org/abs/2510.06261)
- **[AlphaDiana](https://alphadiana.org/)** — Evaluates agent capabilities, failures, and computational cost on verifiable tasks. [Code](https://github.com/tmlr-group/AlphaDiana) · [Paper](https://arxiv.org/abs/2610.20675)
- **[AlphaHebe](https://alphahebe.org/)** — Uses task feedback to propose, evaluate, and select model and agent harness updates within a defined budget. [Code](https://github.com/tmlr-group/AlphaHebe)

<p>
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/alpha-systems-loop-mobile-dark.png">
    <source media="(max-width: 600px)" srcset="./assets/alpha-systems-loop-mobile-light.png">
    <source media="(prefers-color-scheme: dark)" srcset="./assets/alpha-systems-loop-dark.png">
    <img src="./assets/alpha-systems-loop.png" width="100%" alt="AlphaApollo plans, acts, and checks with models, tools, skills, and memory, producing results and execution traces. AlphaDiana measures verifier scores, failure modes, and resource use. AlphaHebe proposes, evaluates, and selects harness or model updates for future runs.">
  </picture>
</p>

## Research topics: Methodology, evaluation, and application

These three topics connect the Alpha systems with my broader work on trustworthy learning and structured data.

### Topic 1 (Methodology): How to conduct trustworthy reasoning and solve problems?

Learning and coordination methods inform **AlphaApollo's reasoning** and **AlphaHebe's model and harness optimization**.

- **[CoDaPO (ICML 2026)](https://arxiv.org/abs/2606.07950)** — Adaptive policy optimization based on confidence and task difficulty.
- **[RewardFlow (NeurIPS 2026)](https://arxiv.org/abs/2603.18859)** — Action-level reward estimation from state-graph structure.
- **[TACA (NeurIPS 2026)](https://arxiv.org/abs/2611.11330)** — Transition-aware credit assignment for reliable tool use in agentic reinforcement learning.
- **[ECON (ICML 2025)](https://arxiv.org/abs/2506.08292)** — Belief-driven multi-agent reasoning through Bayesian Nash equilibrium.
- **[Co-rewarding (ICLR 2026)](https://openreview.net/forum?id=fDk95XPsCU)** — Self-supervised reinforcement learning to improve reasoning.

<details>
<summary>More in this topic</summary>

- [Multi-agent Communication (NeurIPS 2026)](https://arxiv.org/abs/2610.03769) — Explaining when compressed messages help multi-agent decisions and when raw context works better.
- [Multi-token Prediction (NeurIPS 2026)](https://arxiv.org/abs/2611.31966) — Improving multi-token prediction with complementary supervision from full and masked contexts.
- [DyPO (ICML 2025 Workshop)](https://openreview.net/pdf?id=OWDBiMKYdo) — Extending policy optimization to multi-turn reasoning with feedback from dynamic environments.
- [Causal Reasoning (AAAI 2025)](https://ojs.aaai.org/index.php/AAAI/article/view/33669) — Optimizing reasoning prompts by estimating the causal effects of instruction features.
- [RGIB (NeurIPS 2023)](https://arxiv.org/abs/2311.01196) — Learning robust graph representations when edge noise corrupts both topology and labels.
- [CoPA (NeurIPS 2024)](https://arxiv.org/abs/2410.12474) — Adapting prototypes and images separately for cross-domain few-shot classification.

</details>

### Topic 2 (Evaluation): Where is the boundary of reasoning capabilities, and why?

Benchmarks and failure analysis inform **AlphaDiana's evaluation**, with a focus on reasoning limits, robustness, and safety.

- **[AR-Bench (ICML 2025)](https://arxiv.org/abs/2506.08295)** — Evaluating active reasoning and question asking under incomplete information.
- **[NoRa (NeurIPS 2024)](https://arxiv.org/abs/2410.23856)** — Understanding how noisy rationales affect chain-of-thought reasoning.
- **[Landscape of Thoughts (ICLR 2026)](https://arxiv.org/abs/2503.22165)** — Visualizing the reasoning processes of language models.
- **[DeepInception (NeurIPS 2024 SafeGenAI Workshop)](https://arxiv.org/abs/2311.03191)** — Probing language-model safety with jailbreak prompts.

<details>
<summary>More in this topic</summary>

- [SATBench (EMNLP 2025)](https://aclanthology.org/2025.emnlp-main.1716/) — Evaluating logical reasoning with automatically generated SAT puzzles of controllable difficulty.
- [VeriBench (ICML 2025 AI for Math Workshop)](https://scholar.google.com/citations?view_op=view_citation&user=GVXErr0AAAAJ&citation_for_view=GVXErr0AAAAJ:aqlVkmm33-oC) — Evaluating end-to-end code verification through Lean 4 programs, tests, specifications, and proofs.
- [CertJudge (ICML 2026 AI for Math Workshop)](https://openreview.net/pdf?id=xmHP3UhGQ8) — Testing LLM judges of Lean 4 artifacts against falsifiable behavioral properties.
- [G-effect (ICLR 2025)](https://arxiv.org/abs/2502.19301) — Using model gradients to diagnose the effects of LLM unlearning objectives.
- [NTTA (ICLR 2025)](https://arxiv.org/abs/2502.14604) — Separating noise detection from classification for robust test-time adaptation of vision-language models.
- [EOE (ICML 2024)](https://arxiv.org/abs/2406.00806) — Using LLM-generated outlier labels for zero-shot out-of-distribution detection.
- [Graph Reconstruction Attacks (ICML 2023)](https://arxiv.org/abs/2306.09104) — Analyzing graph privacy leakage and developing attacks and defenses through Markov chain approximations.
- [Fairness Surrogates (TMLR 2024)](https://arxiv.org/abs/2310.11211) — Reducing gaps between fairness definitions and surrogate objectives to improve fairness and stability.

</details>

### Topic 3 (Application): How to boost scientific discovery and solve real-world problems?

Applications in spatial reasoning, molecular optimization, and knowledge graphs connect trustworthy reasoning to scientific and practical problems.

- **[Spatial Harness (NeurIPS 2026)](https://spatial-harness.github.io/)** — Grounding spatial reasoning in explicit world states and physics-engine feedback.
- **[RePO (ICLR 2026)](https://arxiv.org/abs/2603.05900)** — LLM reasoning for molecular optimization with reference-guided policy learning.
- **[Learning to Evolve (ICML 2026 AI for Math Workshop)](https://scholar.google.com/citations?view_op=view_citation&user=GVXErr0AAAAJ&citation_for_view=GVXErr0AAAAJ:g5m5HwL7SMYC)** — Progress-shaped reinforcement learning for open-ended molecular optimization.
- **[Neural Atoms (ICLR 2024)](https://arxiv.org/abs/2311.01276)** — Capturing long-range interactions in molecular graphs.
- **[AdaProp (KDD 2023)](https://arxiv.org/abs/2205.15319)** — Adaptive graph neural network propagation for efficient knowledge graph reasoning.

<details>
<summary>More in this topic</summary>

- [Deliberate Evolution (ICML 2026)](https://arxiv.org/abs/2606.04360) — Improving symbolic regression through adaptive search, analytical tools, and reflective memory.
- [Physics Reasoner (COLING 2025)](https://aclanthology.org/2025.coling-main.747/) — Combining formula retrieval with checklists to guide LLM reasoning on physics problems.
- [One-shot Subgraph Reasoning (ICLR 2024)](https://arxiv.org/abs/2403.10231) — Scaling knowledge graph reasoning by extracting one query-specific subgraph before prediction.
- [KGTuner (ACL 2022)](https://arxiv.org/abs/2205.02460) — Accelerating hyperparameter search by transferring promising configurations from small subgraphs to full graphs.
- [Federated RL for WiFi (VTC 2020-Fall)](https://ieeexplore.ieee.org/document/9348485/) — Combining federated learning and reinforcement learning to improve WiFi throughput and user fairness.

</details>

## Collaborate

We welcome collaborations with **visiting Ph.D. students, research assistants, and undergraduate researchers** interested in trustworthy reasoning and scientific discovery. To discuss opportunities, email [Prof. Bo Han](mailto:bhanml@comp.hkbu.edu.hk) and [me](mailto:cszkzhou@comp.hkbu.edu.hk).
