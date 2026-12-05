<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/profile-header-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="./assets/profile-header-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/profile-header-dark.svg">
  <img src="./assets/profile-header-light.svg" width="100%" alt="Zhanke (Andrew) Zhou — Trustworthy machine reasoning. Reason. Verify. Improve. Foundation models for scientific discovery.">
</picture>

<p>
  <a href="https://andrewzhou924.github.io/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/link-website-dark.svg"><img src="./assets/link-website-light.svg" width="108" height="38" alt="Website"></picture></a>
  <a href="https://scholar.google.com/citations?user=GVXErr0AAAAJ&amp;hl=en"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/link-scholar-dark.svg"><img src="./assets/link-scholar-light.svg" width="148" height="38" alt="Google Scholar"></picture></a>
  <a href="mailto:cszkzhou@comp.hkbu.edu.hk"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/link-email-dark.svg"><img src="./assets/link-email-light.svg" width="88" height="38" alt="Email"></picture></a>
</p>

I study **trustworthy machine reasoning with foundation models**: how to solve difficult problems, understand where reasoning fails, and use feedback to improve systems for scientific discovery.

I am a Ph.D. student in the [TMLR Group](https://bhanml.github.io/group.html) at Hong Kong Baptist University, advised by [Prof. Bo Han](https://bhanml.github.io/) and working with [Prof. Jiangchao Yao](https://sunarker.github.io/). I lead the group's reasoning team.

[Alpha systems](#alpha-systems) · [Research](#research) · [Background](#background) · [Collaborate](#collaborate)

## Alpha systems

**Solve → Measure → Improve.** AlphaApollo solves tasks, AlphaDiana evaluates the evidence, and AlphaHebe selects updates for future runs.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/alpha-systems-loop-mobile-dark.png">
  <source media="(max-width: 600px)" srcset="./assets/alpha-systems-loop-mobile-light.png">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/alpha-systems-loop-dark.png">
  <img src="./assets/alpha-systems-loop.png" width="100%" alt="AlphaApollo produces solutions and traces; AlphaDiana returns scores and diagnostics; AlphaHebe selects model and harness updates for the next run.">
</picture>

- **[AlphaApollo](https://alphaapollo.org/)** — Agentic reasoning across mathematics, software, biology, and robotics. [Code](https://github.com/tmlr-group/AlphaApollo) · [Paper](https://arxiv.org/abs/2510.06261)
- **[AlphaDiana](https://alphadiana.org/)** — Verifiable evaluation of capability, failures, and cost. [Code](https://github.com/tmlr-group/AlphaDiana) · [Paper](https://arxiv.org/abs/2610.20675)
- **[AlphaHebe](https://alphahebe.org/)** — Model and harness improvement through budgeted candidate evaluation. [Code](https://github.com/tmlr-group/AlphaHebe)

[View the diagram](./assets/alpha-systems-loop.png) · [Editable slides](./assets/alpha-systems-loop.pptx)

## Research

The Alpha systems connect three questions that run through my research. **Methodology** develops reasoning and learning mechanisms; **evaluation** tests their limits; **application** grounds them in scientific and practical problems.

### Methodology of Trustworthy Machine Reasoning

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/research-methodology-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="./assets/research-methodology-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/research-methodology-dark.svg">
  <img src="./assets/research-methodology-light.svg" width="100%" alt="How to conduct trustworthy reasoning and solve problems?">
</picture>

This thread informs **Apollo's task execution** and **Hebe's model and harness improvement**, from reinforcement learning to multi-agent coordination.

- **[CoDaPO](https://arxiv.org/abs/2606.07950)** — Confidence- and difficulty-adaptive policy optimization for LLM reasoning. *ICML 2026*
- **[RewardFlow](https://arxiv.org/abs/2603.18859)** — Estimating action-level rewards from state-graph topology. *NeurIPS 2026*
- **[ECON](https://arxiv.org/abs/2506.08292)** — Belief-driven multi-agent reasoning through Bayesian Nash equilibrium. *ICML 2025*
- **[Co-rewarding](https://openreview.net/forum?id=fDk95XPsCU)** — Self-supervised reinforcement learning for reasoning. *ICLR 2026*

**More in this theme:** [TACA](https://arxiv.org/abs/2611.11330) · [Multi-agent Communication](https://arxiv.org/abs/2610.03769) · [Multi-token Prediction](https://arxiv.org/abs/2611.31966) · [DyPO](https://openreview.net/pdf?id=OWDBiMKYdo) · [Causal Reasoning](https://ojs.aaai.org/index.php/AAAI/article/view/33669) · [RGIB](https://arxiv.org/abs/2311.01196) · [CoPA](https://arxiv.org/abs/2410.12474)

### Evaluation of Trustworthy Machine Reasoning

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/research-evaluation-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="./assets/research-evaluation-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/research-evaluation-dark.svg">
  <img src="./assets/research-evaluation-light.svg" width="100%" alt="Where is the boundary of reasoning capabilities, and why?">
</picture>

This thread motivates **Diana's evaluation and diagnostics**: understanding capability, robustness, safety, and the evidence needed to trust a result.

- **[AR-Bench](https://arxiv.org/abs/2506.08295)** — Active reasoning and question asking under incomplete information. *ICML 2025*
- **[NoRa](https://arxiv.org/abs/2410.23856)** — Robustness of chain-of-thought reasoning to noisy rationales. *NeurIPS 2024*
- **[Landscape of Thoughts](https://arxiv.org/abs/2503.22165)** — Visualizing the reasoning process of language models. *ICLR 2026*
- **[DeepInception](https://arxiv.org/abs/2311.03191)** — Probing language-model safety through jailbreak prompts. *NeurIPS 2024 SafeGenAI Workshop*

**More in this theme:** [SATBench](https://aclanthology.org/2025.emnlp-main.1716/) · [VeriBench](https://scholar.google.com/citations?view_op=view_citation&user=GVXErr0AAAAJ&citation_for_view=GVXErr0AAAAJ:aqlVkmm33-oC) · [CertJudge](https://openreview.net/pdf?id=xmHP3UhGQ8) · [G-effect](https://arxiv.org/abs/2502.19301) · [NTTA](https://arxiv.org/abs/2502.14604) · [EOE](https://arxiv.org/abs/2406.00806) · [Graph Reconstruction Attacks](https://arxiv.org/abs/2306.09104) · [Fairness Surrogates](https://arxiv.org/abs/2310.11211)

### Application of Trustworthy Machine Reasoning

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/research-application-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="./assets/research-application-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/research-application-dark.svg">
  <img src="./assets/research-application-light.svg" width="100%" alt="How to boost scientific discovery and solve real-world problems?">
</picture>

Molecular optimization, symbolic regression, and other scientific tasks give the **Apollo–Diana–Hebe loop** concrete problems to solve and outcomes to evaluate.

- **[RePO](https://arxiv.org/abs/2603.05900)** — Reference-guided policy optimization for molecular optimization via LLM reasoning. *ICLR 2026*
- **[Learning to Evolve](https://scholar.google.com/citations?view_op=view_citation&user=GVXErr0AAAAJ&citation_for_view=GVXErr0AAAAJ:g5m5HwL7SMYC)** — Open-ended molecular optimization with progress-shaped RL. *ICML 2026 AI for Math Workshop*
- **[Deliberate Evolution](https://arxiv.org/abs/2606.04360)** — Agentic reasoning for sample-efficient symbolic regression. *ICML 2026*
- **[Neural Atoms](https://arxiv.org/abs/2311.01276)** — Propagating long-range interactions in molecular graphs. *ICLR 2024*

**More in this theme:** [Spatial Harness](https://spatial-harness.github.io/) · [Physics Reasoner](https://aclanthology.org/2025.coling-main.747/) · [One-shot Subgraph Reasoning](https://arxiv.org/abs/2403.10231) · [AdaProp](https://arxiv.org/abs/2205.15319) · [KGTuner](https://arxiv.org/abs/2205.02460) · [Federated RL for WiFi](https://ieeexplore.ieee.org/document/9348485/)

Publication details, authors, code, and talks are on my [website](https://andrewzhou924.github.io/#-core-publications). [Google Scholar](https://scholar.google.com/citations?user=GVXErr0AAAAJ&hl=en) includes the full record and preprints.

## Background

I previously visited the [STAIR Lab](https://stair.cs.stanford.edu/team/) at Stanford University (January–July 2025), working with [Prof. Sanmi Koyejo](https://cs.stanford.edu/~sanmi/), and the [LARS Group](https://lars-group.github.io/pages/group.html) at Tsinghua University, working with [Prof. Quanming Yao](https://lars-group.github.io/) and [Prof. Yongqi Zhang](https://yzhangee.github.io/).

## Collaborate

We welcome collaborations with **visiting Ph.D. students, research assistants, and undergraduate trainees** interested in trustworthy reasoning and scientific discovery. Please email [Prof. Bo Han](mailto:bhanml@comp.hkbu.edu.hk) and [me](mailto:cszkzhou@comp.hkbu.edu.hk) to discuss opportunities.

<!--
Paper coverage checked against all 42 Google Scholar records on 2026-12-05:
28 conference/journal papers and 5 workshop papers, grouped by research topic.
Topic connections describe research themes, not a claim that every paper is implemented in an Alpha system.
Original logos, checked 2026-12-05:
https://alphaapollo.org/img/brand/red-a-logo.svg
https://alphadiana.org/img/brand/blue-arrow-logo.svg
https://alphahebe.org/img/brand/green-h-logo.svg
-->
