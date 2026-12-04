# Hi there 👋 I am (Andrew) Zhanke Zhou

I am a Ph.D. student in the [TMLR Group](https://bhanml.github.io/group.html) at Hong Kong Baptist University, advised by [Prof. Bo Han](https://bhanml.github.io/) and working with [Prof. Jiangchao Yao](https://sunarker.github.io/). I previously visited the [STAIR Lab](https://stair.cs.stanford.edu/team/) at Stanford University (January–July 2025), working with [Prof. Sanmi Koyejo](https://cs.stanford.edu/~sanmi/), and the [LARS Group](https://lars-group.github.io/pages/group.html) at Tsinghua University, working with [Prof. Quanming Yao](https://lars-group.github.io/) and [Prof. Yongqi Zhang](https://yzhangee.github.io/).

[Personal website](https://andrewzhou924.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=GVXErr0AAAAJ&hl=en) · [Email](mailto:cszkzhou@comp.hkbu.edu.hk)

My research advances **trustworthy machine reasoning with foundation models** to solve complex problems and accelerate scientific discovery. I study reasoning capability together with reliability, robustness, safety, interpretability, and computational cost.

## The Alpha Systems

My current work centers on three complementary systems for **solving tasks, measuring results, and improving future performance**:

- <img src="./assets/alphaapollo-logo.svg" alt="AlphaApollo logo" width="32" height="32" /> **[AlphaApollo](https://alphaapollo.org/) · Solve.** Deep agentic reasoning across mathematics, software, biology, and robotics, combining models, tools, skills, and verifiable execution workflows. [Code](https://github.com/tmlr-group/AlphaApollo) · [Paper](https://arxiv.org/abs/2510.06261)
- <img src="./assets/alphadiana-logo.svg" alt="AlphaDiana logo" width="32" height="32" /> **[AlphaDiana](https://alphadiana.org/) · Measure.** Evaluate agents on verifiable reasoning tasks; compare models and harnesses through scores, resource use, failure diagnostics, and execution traces. [Code](https://github.com/tmlr-group/AlphaDiana) · [Paper](https://arxiv.org/abs/2610.20675)
- <img src="./assets/alphahebe-logo.svg" alt="AlphaHebe logo" width="32" height="32" /> **[AlphaHebe](https://alphahebe.org/) · Optimize.** Improve agent harnesses and models using task feedback, candidate evaluation, and version selection within a defined budget. [Code](https://github.com/tmlr-group/AlphaHebe)

Apollo produces solutions and execution evidence; Diana measures their quality and cost; Hebe uses feedback to select model and harness updates for subsequent Apollo runs.

![The Alpha systems form a feedback loop: AlphaApollo sends solutions and traces to AlphaDiana; AlphaDiana provides scores and diagnostics to AlphaHebe; AlphaHebe returns selected model and harness updates to AlphaApollo. The loop connects methodology, evaluation, and application.](./assets/alpha-systems-loop.png)

[Editable slide](./assets/alpha-systems-loop.pptx)

<!-- Original logos from the official project websites, checked 2026-12-05:
https://alphaapollo.org/img/brand/red-a-logo.svg
https://alphadiana.org/img/brand/blue-arrow-logo.svg
https://alphahebe.org/img/brand/green-h-logo.svg
-->

## Research Topics and Publications

The same questions that motivate the Alpha systems organize my research below: **how to reason, how to evaluate reasoning, and how to apply it**. These themes connect my current agent research with earlier work on trustworthy learning and structured data.

- **Methodology of Trustworthy Machine Reasoning:** How to conduct trustworthy reasoning and solve problems?\
  Reasoning and learning methods inform **[AlphaApollo](https://github.com/tmlr-group/AlphaApollo)** for task execution and **[AlphaHebe](https://github.com/tmlr-group/AlphaHebe)** for model and harness improvement.\
  [\[CoDaPO\]](https://arxiv.org/abs/2606.07950) [\[RewardFlow\]](https://arxiv.org/abs/2603.18859) [\[ECON\]](https://arxiv.org/abs/2506.08292) [\[Co-rewarding\]](https://openreview.net/forum?id=fDk95XPsCU) [\[TACA\]](https://arxiv.org/abs/2611.11330) [\[Multi-agent Communication\]](https://arxiv.org/abs/2610.03769) [\[Multi-token Prediction\]](https://arxiv.org/abs/2611.31966) [\[DyPO\]](https://openreview.net/pdf?id=OWDBiMKYdo) [\[Causal Reasoning\]](https://ojs.aaai.org/index.php/AAAI/article/view/33669) [\[RGIB\]](https://arxiv.org/abs/2311.01196) [\[CoPA\]](https://arxiv.org/abs/2410.12474)

- **Evaluation of Trustworthy Machine Reasoning:** Where is the boundary of reasoning capabilities, and why?\
  Benchmarks, robustness studies, and diagnostics motivate **[AlphaDiana](https://github.com/tmlr-group/AlphaDiana)** and provide feedback for improving the loop.\
  [\[AR-Bench\]](https://arxiv.org/abs/2506.08295) [\[NoRa\]](https://arxiv.org/abs/2410.23856) [\[Landscape of Thoughts\]](https://arxiv.org/abs/2503.22165) [\[DeepInception\]](https://arxiv.org/abs/2311.03191) [\[SATBench\]](https://aclanthology.org/2025.emnlp-main.1716/) [\[VeriBench\]](https://scholar.google.com/citations?view_op=view_citation&user=GVXErr0AAAAJ&citation_for_view=GVXErr0AAAAJ:aqlVkmm33-oC) [\[CertJudge\]](https://openreview.net/pdf?id=xmHP3UhGQ8) [\[G-effect\]](https://arxiv.org/abs/2502.19301) [\[NTTA\]](https://arxiv.org/abs/2502.14604) [\[EOE\]](https://arxiv.org/abs/2406.00806) [\[Graph Reconstruction Attacks\]](https://arxiv.org/abs/2306.09104) [\[Fairness Surrogates\]](https://arxiv.org/abs/2310.11211)

- **Application of Trustworthy Machine Reasoning:** How to boost scientific discovery and solve real-world problems?\
  Molecular optimization, symbolic regression, physics, spatial reasoning, and structured-data tasks ground the **Apollo–Diana–Hebe loop** in scientific and practical problems.\
  [\[RePO\]](https://arxiv.org/abs/2603.05900) [\[Learning to Evolve\]](https://scholar.google.com/citations?view_op=view_citation&user=GVXErr0AAAAJ&citation_for_view=GVXErr0AAAAJ:g5m5HwL7SMYC) [\[Deliberate Evolution\]](https://arxiv.org/abs/2606.04360) [\[Neural Atoms\]](https://arxiv.org/abs/2311.01276) [\[Spatial Harness\]](https://spatial-harness.github.io/) [\[Physics Reasoner\]](https://aclanthology.org/2025.coling-main.747/) [\[One-shot Subgraph Reasoning\]](https://arxiv.org/abs/2403.10231) [\[AdaProp\]](https://arxiv.org/abs/2205.15319) [\[KGTuner\]](https://arxiv.org/abs/2205.02460) [\[Federated RL for WiFi\]](https://ieeexplore.ieee.org/document/9348485/)

See my [website](https://andrewzhou924.github.io/#-core-publications) for publication venues, authors, code, and talks, and [Google Scholar](https://scholar.google.com/citations?user=GVXErr0AAAAJ&hl=en) for the full record, including preprints.

<!-- Paper coverage checked against all 42 Google Scholar records on 2026-12-05:
28 conference/journal papers and 5 workshop papers, grouped by research topic.
Topic connections describe research themes, not a claim that every paper is implemented in an Alpha system.
-->

## Collaboration

I lead the reasoning team in the TMLR Group. **We welcome collaborations with visiting Ph.D. students, research assistants, and undergraduate trainees.** Please email [Prof. Bo Han](mailto:bhanml@comp.hkbu.edu.hk) and [me](mailto:cszkzhou@comp.hkbu.edu.hk) to discuss opportunities.

E-mail: cszkzhou [at] comp.hkbu.edu.hk / andrewzhou924 [at] gmail.com

<p align="center"><img src="./Data-Wisdom.png" alt="From data to wisdom" width="800" /></p>
