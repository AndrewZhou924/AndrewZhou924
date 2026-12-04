# Hi there 👋 I am (Andrew) Zhanke Zhou

I am a Ph.D. student in the [TMLR Group](https://bhanml.github.io/group.html) at Hong Kong Baptist University, advised by [Prof. Bo Han](https://bhanml.github.io/) and working with [Prof. Jiangchao Yao](https://sunarker.github.io/). I previously visited the [STAIR Lab](https://stair.cs.stanford.edu/team/) at Stanford University (January–July 2025), working with [Prof. Sanmi Koyejo](https://cs.stanford.edu/~sanmi/), and the [LARS Group](https://lars-group.github.io/pages/group.html) at Tsinghua University, working with [Prof. Quanming Yao](https://lars-group.github.io/) and [Prof. Yongqi Zhang](https://yzhangee.github.io/).

[Personal website](https://andrewzhou924.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=GVXErr0AAAAJ&hl=en) · [Email](mailto:cszkzhou@comp.hkbu.edu.hk)

My research advances **trustworthy machine reasoning with foundation models** to solve complex problems and accelerate scientific discovery. I study reasoning capability together with reliability, robustness, safety, interpretability, and computational cost.

## The Alpha Systems

My current work centers on three complementary systems for **solving tasks, measuring results, and improving future performance**:

| System | Focus | Resources |
| --- | --- | --- |
| **[AlphaApollo](https://alphaapollo.org/)** · Solve | Deep agentic reasoning across mathematics, software, biology, and robotics, combining models, tools, skills, and verifiable execution workflows. | [Code](https://github.com/tmlr-group/AlphaApollo) · [Paper](https://arxiv.org/abs/2510.06261) |
| **[AlphaDiana](https://alphadiana.org/)** · Measure | Evaluate agents on verifiable reasoning tasks; compare models and harnesses through scores, resource use, failure diagnostics, and execution traces. | [Code](https://github.com/tmlr-group/AlphaDiana) · [Paper](https://arxiv.org/abs/2610.20675) |
| **[AlphaHebe](https://alphahebe.org/)** · Optimize | Improve agent harnesses and models using task feedback, candidate evaluation, and version selection within a defined budget. | [Code](https://github.com/tmlr-group/AlphaHebe) |

Apollo produces solutions and execution evidence; Diana measures their quality and cost; Hebe uses feedback to improve the models and workflows used in subsequent runs.

## Other Research

- **Reasoning and learning:** reinforcement learning, tool use, and multi-agent coordination, including [CoDaPO](https://arxiv.org/abs/2606.07950), [RewardFlow](https://arxiv.org/abs/2603.18859), [Co-rewarding](https://openreview.net/forum?id=fDk95XPsCU), and [ECON](https://arxiv.org/abs/2506.08292).
- **Evaluation and understanding:** capability boundaries, robustness, and interpretability, including [AR-Bench](https://arxiv.org/abs/2506.08295), [NoRa](https://arxiv.org/abs/2410.23856), [Landscape of Thoughts](https://arxiv.org/abs/2503.22165), and [SATBench](https://aclanthology.org/2025.emnlp-main.1716/).
- **Scientific and structured reasoning:** molecular optimization, symbolic regression, spatial reasoning, and knowledge graphs, including [RePO](https://arxiv.org/abs/2603.05900), [Deliberate Evolution](https://arxiv.org/abs/2606.04360), [Spatial Harness](https://spatial-harness.github.io/), [Neural Atoms](https://arxiv.org/abs/2311.01276), and [AdaProp](https://arxiv.org/abs/2205.15319).

## Publications

Conference and journal papers are listed by venue year, followed by workshop papers. See my [website](https://andrewzhou924.github.io/#-core-publications) for authors, code, talks, and other resources, and [Google Scholar](https://scholar.google.com/citations?user=GVXErr0AAAAJ&hl=en) for the full record, including preprints.

<!-- Checked against all 42 Google Scholar records on 2026-12-05: 28 conference/journal papers and 5 workshop papers. Venue years are used rather than preprint years. -->

### 2026

- **NeurIPS** · [RewardFlow: Can Action-Level Reward Be Estimated from State-Graph Topology in Agentic RL?](https://arxiv.org/abs/2603.18859)
- **NeurIPS** · [Bayes-Sufficient Compression Is Not Enough: How Does Communication Help Multi-Agent Systems?](https://arxiv.org/abs/2610.03769)
- **NeurIPS** · [Spatial Harness: Grounding Spatial Reasoning in Executable World States with Physics Engines](https://spatial-harness.github.io/)
- **NeurIPS** · [On the Information Loss of Multi-Token Prediction: Origin and Solution](https://arxiv.org/abs/2611.31966)
- **NeurIPS** · [When Credit Turns Against Tools: Transition-Aware Credit Assignment in Agentic Reinforcement Learning](https://arxiv.org/abs/2611.11330)
- **ICML** · [The Easy, the Hard, and the Learnable: Confidence and Difficulty-Adaptive Policy Optimization for LLM Reasoning](https://arxiv.org/abs/2606.07950)
- **ICML** · [Deliberate Evolution: Agentic Reasoning for Sample-Efficient Symbolic Regression with LLMs](https://arxiv.org/abs/2606.04360)
- **ICLR** · [Landscape of Thoughts: Visualizing the Reasoning Process of Large Language Models](https://arxiv.org/abs/2503.22165)
- **ICLR** · [Reference-Guided Policy Optimization for Molecular Optimization via LLM Reasoning](https://arxiv.org/abs/2603.05900)
- **ICLR** · [Co-rewarding: Stable Self-supervised RL for Eliciting Reasoning in Large Language Models](https://openreview.net/forum?id=fDk95XPsCU)

### 2025

- **EMNLP** · [SATBench: Benchmarking LLMs' Logical Reasoning via Automated Puzzle Generation from SAT Formulas](https://aclanthology.org/2025.emnlp-main.1716/)
- **ICML** · [From Passive to Active Reasoning: Can Large Language Models Ask the Right Questions under Incomplete Information?](https://arxiv.org/abs/2506.08295)
- **ICML** · [From Debate to Equilibrium: Belief-Driven Multi-Agent LLM Reasoning via Bayesian Nash Equilibrium](https://arxiv.org/abs/2506.08292)
- **ICLR** · [Rethinking LLM Unlearning Objectives: A Gradient Perspective and Go Beyond](https://arxiv.org/abs/2502.19301)
- **ICLR** · [Noisy Test-Time Adaptation in Vision-Language Models](https://arxiv.org/abs/2502.14604)
- **AAAI** · [Eliciting Causal Abilities in Large Language Models for Reasoning Tasks](https://ojs.aaai.org/index.php/AAAI/article/view/33669)
- **COLING** · [Physics Reasoner: Knowledge-Augmented Reasoning for Solving Physics Problems with Large Language Models](https://aclanthology.org/2025.coling-main.747/)

### 2024

- **NeurIPS** · [Can Language Models Perform Robust Reasoning in Chain-of-thought Prompting with Noisy Rationales?](https://arxiv.org/abs/2410.23856)
- **NeurIPS** · [Mind the Gap Between Prototypes and Images in Cross-domain Finetuning](https://arxiv.org/abs/2410.12474)
- **ICML** · [Envisioning Outlier Exposure by Large Language Models for Out-of-Distribution Detection](https://arxiv.org/abs/2406.00806)
- **ICLR** · [Less is More: One-shot Subgraph Reasoning on Large-scale Knowledge Graphs](https://arxiv.org/abs/2403.10231)
- **ICLR** · [Neural Atoms: Propagating Long-range Interaction in Molecular Graphs through Efficient Communication Channel](https://arxiv.org/abs/2311.01276)
- **TMLR** · [Understanding Fairness Surrogate Functions in Algorithmic Fairness](https://arxiv.org/abs/2310.11211)

### 2023 and Earlier

- **NeurIPS 2023** · [Combating Bilateral Edge Noise for Robust Link Prediction](https://arxiv.org/abs/2311.01196)
- **KDD 2023** · [AdaProp: Learning Adaptive Propagation for Graph Neural Network Based Knowledge Graph Reasoning](https://arxiv.org/abs/2205.15319)
- **ICML 2023** · [On Strengthening and Defending Graph Reconstruction Attack with Markov Chain Approximation](https://arxiv.org/abs/2306.09104)
- **ACL 2022 (long paper)** · [KGTuner: Efficient Hyper-parameter Search for Knowledge Graph Learning](https://arxiv.org/abs/2205.02460)
- **VTC2020-Fall** · [Enhancing WiFi Multiple Access Performance with Federated Deep Reinforcement Learning](https://ieeexplore.ieee.org/document/9348485/)

### Workshop Papers

- **ICML 2026 · 3rd AI for Math Workshop: Toward Self-Evolving Scientific Agents** · [Learning to Evolve: Open-ended Molecular Optimization with Progress-shaped RL](https://scholar.google.com/citations?view_op=view_citation&user=GVXErr0AAAAJ&citation_for_view=GVXErr0AAAAJ:g5m5HwL7SMYC)
- **ICML 2026 · 3rd AI for Math Workshop: Toward Self-Evolving Scientific Agents** · [CertJudge: Evaluating Lean Formal-Code With Falsifiable Properties](https://openreview.net/pdf?id=xmHP3UhGQ8)
- **ICML 2025 · 2nd AI for Math Workshop** · [VeriBench: End-to-End Formal Verification Benchmark for AI Code Generation in Lean 4](https://scholar.google.com/citations?view_op=view_citation&user=GVXErr0AAAAJ&citation_for_view=GVXErr0AAAAJ:aqlVkmm33-oC)
- **ICML 2025 · Workshop on Programmatic Representations for Agent Learning** · [DyPO: Dynamic Policy Optimization for Multi-Turn Interactive Reasoning](https://openreview.net/pdf?id=OWDBiMKYdo)
- **NeurIPS 2024 · Safe Generative AI Workshop** · [DeepInception: Hypnotize Large Language Model to Be Jailbreaker](https://arxiv.org/abs/2311.03191)

## Collaboration

I lead the reasoning team in the TMLR Group. **We welcome collaborations with visiting Ph.D. students, research assistants, and undergraduate trainees.** Please email [Prof. Bo Han](mailto:bhanml@comp.hkbu.edu.hk) and [me](mailto:cszkzhou@comp.hkbu.edu.hk) to discuss opportunities.

E-mail: cszkzhou [at] comp.hkbu.edu.hk / andrewzhou924 [at] gmail.com

<p align="center"><img src="./Data-Wisdom.png" alt="From data to wisdom" width="800" /></p>
