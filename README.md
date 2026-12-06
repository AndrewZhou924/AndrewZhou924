<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/profile-header-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="./assets/profile-header-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/profile-header-dark.svg">
  <img src="./assets/profile-header-light.svg" width="100%" alt="Trustworthy Machine Reasoning with Foundation Models. AlphaApollo reasons, AlphaDiana measures, and AlphaHebe improves, feeding updates back into the next run.">
</picture>

# Hi, I'm Zhanke (Andrew) Zhou

<p>
  <a href="https://andrewzhou924.github.io/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/link-website-dark.svg"><img src="./assets/link-website-light.svg" width="108" height="38" alt="Website"></picture></a>
  <a href="https://scholar.google.com/citations?user=GVXErr0AAAAJ&amp;hl=en"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/link-scholar-dark.svg"><img src="./assets/link-scholar-light.svg" width="148" height="38" alt="Google Scholar"></picture></a>
  <a href="mailto:cszkzhou@comp.hkbu.edu.hk"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/link-email-dark.svg"><img src="./assets/link-email-light.svg" width="88" height="38" alt="Email"></picture></a>
</p>

I investigate **trustworthy machine reasoning with foundation models**: how to reason reliably, understand the limits of reasoning, and advance scientific discovery.

I am a Ph.D. student in the [TMLR Group](https://bhanml.github.io/group.html) at Hong Kong Baptist University, where I lead the reasoning team. I am advised by [Prof. Bo Han](https://bhanml.github.io/) and collaborate with [Prof. Jiangchao Yao](https://sunarker.github.io/).

I was a visiting student at Stanford University's [STAIR Lab](https://stair.cs.stanford.edu/team/) (January–July 2025), working with [Prof. Sanmi Koyejo](https://cs.stanford.edu/~sanmi/). Before that, I was a visiting student at Tsinghua University's [LARS Group](https://lars-group.github.io/pages/group.html) (January 2021–May 2024), working with [Prof. Quanming Yao](https://lars-group.github.io/) and [Prof. Yongqi Zhang](https://yzhangee.github.io/).

## Research foundations: Alpha systems

**Reason → Measure → Improve.** Three complementary systems connect task execution, evaluation, and improvement through feedback.

- **[AlphaApollo](https://alphaapollo.org/)** — Combines models, tools, and skills for reasoning across mathematics, software, biology, and robotics. [Code](https://github.com/tmlr-group/AlphaApollo) · [Paper](https://arxiv.org/abs/2510.06261)
- **[AlphaDiana](https://alphadiana.org/)** — Evaluates agent capabilities, failures, and computational cost on verifiable tasks. [Code](https://github.com/tmlr-group/AlphaDiana) · [Paper](https://arxiv.org/abs/2610.20675)
- **[AlphaHebe](https://alphahebe.org/)** — Improves models and agent harnesses by evaluating candidate updates under a fixed budget. [Code](https://github.com/tmlr-group/AlphaHebe)

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/alpha-systems-loop-mobile-dark.png">
  <source media="(max-width: 600px)" srcset="./assets/alpha-systems-loop-mobile-light.png">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/alpha-systems-loop-dark.png">
  <img src="./assets/alpha-systems-loop.png" width="100%" alt="AlphaApollo plans, acts, and checks with models, tools, skills, and memory, producing results and execution traces. AlphaDiana measures verifier scores, failure modes, and resource use. AlphaHebe proposes, evaluates, and selects harness or model updates for future runs.">
</picture>

## Research topics: Methodology, evaluation, and application

The papers below develop the methods, evaluation tools, and applications that inform the Alpha systems.

### Topic 1 (Methodology): How to conduct trustworthy reasoning and solve problems?

Learning and coordination methods support **AlphaApollo's reasoning** and **AlphaHebe's model and harness optimization**.

- **[CoDaPO](https://arxiv.org/abs/2606.07950)** — Adaptive policy optimization based on confidence and task difficulty. *ICML 2026*
- **[RewardFlow](https://arxiv.org/abs/2603.18859)** — Action-level reward estimation from state-graph structure. *NeurIPS 2026*
- **[TACA](https://arxiv.org/abs/2611.11330)** — Transition-aware credit assignment for reliable tool use in agentic reinforcement learning. *NeurIPS 2026*
- **[ECON](https://arxiv.org/abs/2506.08292)** — Belief-driven multi-agent reasoning through Bayesian Nash equilibrium. *ICML 2025*
- **[Co-rewarding](https://openreview.net/forum?id=fDk95XPsCU)** — Self-supervised reinforcement learning to improve reasoning. *ICLR 2026*

**More in this topic:** [Multi-agent Communication](https://arxiv.org/abs/2610.03769) · [Multi-token Prediction](https://arxiv.org/abs/2611.31966) · [DyPO](https://openreview.net/pdf?id=OWDBiMKYdo) · [Causal Reasoning](https://ojs.aaai.org/index.php/AAAI/article/view/33669) · [RGIB](https://arxiv.org/abs/2311.01196) · [CoPA](https://arxiv.org/abs/2410.12474)

### Topic 2 (Evaluation): Where is the boundary of reasoning capabilities, and why?

Benchmarks and failure analysis inform **AlphaDiana's evaluation**, with a focus on reasoning limits, robustness, and safety.

- **[AR-Bench](https://arxiv.org/abs/2506.08295)** — Evaluating active reasoning and question asking under incomplete information. *ICML 2025*
- **[NoRa](https://arxiv.org/abs/2410.23856)** — Understanding how noisy rationales affect chain-of-thought reasoning. *NeurIPS 2024*
- **[Landscape of Thoughts](https://arxiv.org/abs/2503.22165)** — Visualizing the reasoning processes of language models. *ICLR 2026*
- **[DeepInception](https://arxiv.org/abs/2311.03191)** — Probing language-model safety with jailbreak prompts. *NeurIPS 2024 SafeGenAI Workshop*

**More in this topic:** [SATBench](https://aclanthology.org/2025.emnlp-main.1716/) · [VeriBench](https://scholar.google.com/citations?view_op=view_citation&user=GVXErr0AAAAJ&citation_for_view=GVXErr0AAAAJ:aqlVkmm33-oC) · [CertJudge](https://openreview.net/pdf?id=xmHP3UhGQ8) · [G-effect](https://arxiv.org/abs/2502.19301) · [NTTA](https://arxiv.org/abs/2502.14604) · [EOE](https://arxiv.org/abs/2406.00806) · [Graph Reconstruction Attacks](https://arxiv.org/abs/2306.09104) · [Fairness Surrogates](https://arxiv.org/abs/2310.11211)

### Topic 3 (Application): How to boost scientific discovery and solve real-world problems?

Applications in spatial reasoning, molecular optimization, and knowledge graphs connect trustworthy reasoning to scientific and practical problems.

- **[Spatial Harness](https://spatial-harness.github.io/)** — Grounding spatial reasoning in explicit world states and physics-engine feedback. *NeurIPS 2026*
- **[RePO](https://arxiv.org/abs/2603.05900)** — LLM reasoning for molecular optimization with reference-guided policy learning. *ICLR 2026*
- **[Learning to Evolve](https://scholar.google.com/citations?view_op=view_citation&user=GVXErr0AAAAJ&citation_for_view=GVXErr0AAAAJ:g5m5HwL7SMYC)** — Progress-shaped reinforcement learning for open-ended molecular optimization. *ICML 2026 AI for Math Workshop*
- **[Neural Atoms](https://arxiv.org/abs/2311.01276)** — Capturing long-range interactions in molecular graphs. *ICLR 2024*
- **[AdaProp](https://arxiv.org/abs/2205.15319)** — Adaptive graph neural network propagation for efficient knowledge graph reasoning. *KDD 2023*

**More in this topic:** [Deliberate Evolution](https://arxiv.org/abs/2606.04360) · [Physics Reasoner](https://aclanthology.org/2025.coling-main.747/) · [One-shot Subgraph Reasoning](https://arxiv.org/abs/2403.10231) · [KGTuner](https://arxiv.org/abs/2205.02460) · [Federated RL for WiFi](https://ieeexplore.ieee.org/document/9348485/)

## Collaborate

We welcome collaborations with **visiting Ph.D. students, research assistants, and undergraduate researchers** interested in trustworthy reasoning and scientific discovery. To discuss opportunities, email [Prof. Bo Han](mailto:bhanml@comp.hkbu.edu.hk) and [me](mailto:cszkzhou@comp.hkbu.edu.hk).
