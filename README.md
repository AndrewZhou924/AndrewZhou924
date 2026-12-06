## Zhanke (Andrew) Zhou

I study **trustworthy machine reasoning with foundation models**, from reliable problem solving&nbsp;to&nbsp;scientific&nbsp;discovery.

I am a Ph.D. student in Hong Kong Baptist University's [TMLR Group](https://bhanml.github.io/group.html), advised by [Prof.&nbsp;Bo&nbsp;Han](https://bhanml.github.io/). I lead the reasoning team and collaborate with&nbsp;[Prof.&nbsp;Jiangchao&nbsp;Yao](https://sunarker.github.io/).

I was a visiting student at **Stanford University** ([STAIR Lab](https://stair.cs.stanford.edu/team/), Jan–Jul&nbsp;2025), working&nbsp;with&nbsp;[Prof.&nbsp;Sanmi&nbsp;Koyejo](https://cs.stanford.edu/~sanmi/).

Previously, I was a visiting student at **Tsinghua University** ([LARS Group](https://lars-group.github.io/pages/group.html), Jan&nbsp;2021–May&nbsp;2024), working with [Prof.&nbsp;Quanming&nbsp;Yao](https://lars-group.github.io/) and&nbsp;[Prof.&nbsp;Yongqi&nbsp;Zhang](https://yzhangee.github.io/).

[Website](https://andrewzhou924.github.io/) · [Google&nbsp;Scholar](https://scholar.google.com/citations?user=GVXErr0AAAAJ&hl=en) · [Email](mailto:andrewzhou924@gmail.com)

<p>
  <a href="./assets/profile-header-light.svg#gh-light-mode-only"><picture>
    <source media="(max-width: 1023px)" srcset="./assets/profile-header-mobile-light.svg">
    <img src="./assets/profile-header-light.svg" width="100%" alt="Trustworthy Machine Reasoning with Foundation Models. Reason with AlphaApollo, measure with AlphaDiana, and improve with AlphaHebe.">
  </picture></a><a href="./assets/profile-header-dark.svg#gh-dark-mode-only"><picture>
    <source media="(max-width: 1023px)" srcset="./assets/profile-header-mobile-dark.svg">
    <img src="./assets/profile-header-dark.svg" width="100%" alt="Trustworthy Machine Reasoning with Foundation Models. Reason with AlphaApollo, measure with AlphaDiana, and improve with AlphaHebe.">
  </picture></a>
</p>

## Alpha systems

**Reason → Measure → Improve.** Task execution, evaluation, and improvement form a&nbsp;continuous&nbsp;feedback&nbsp;loop.

- **[AlphaApollo](https://alphaapollo.org/)** · [Code](https://github.com/tmlr-group/AlphaApollo) · [Paper](https://arxiv.org/abs/2510.06261)<br>
  Solves reasoning tasks with models, tools,&nbsp;skills,&nbsp;and&nbsp;memory.
- **[AlphaDiana](https://alphadiana.org/)** · [Code](https://github.com/tmlr-group/AlphaDiana) · [Paper](https://arxiv.org/abs/2610.20675)<br>
  Measures agent capabilities, failures, and costs on tasks&nbsp;with&nbsp;verifiable&nbsp;answers.
- **[AlphaHebe](https://alphahebe.org/)** · [Code](https://github.com/tmlr-group/AlphaHebe)<br>
  Proposes, tests, and selects model and harness updates within&nbsp;a&nbsp;defined&nbsp;budget.

<p>
  <a href="./assets/alpha-systems-loop.png#gh-light-mode-only"><picture>
    <source media="(max-width: 1023px)" srcset="./assets/alpha-systems-loop-mobile-light.png">
    <img src="./assets/alpha-systems-loop.png" width="100%" alt="AlphaApollo plans, acts, and checks with models, tools, skills, and memory, producing results and execution traces. AlphaDiana measures verifier scores, failure modes, and resource use. AlphaHebe proposes, evaluates, and selects harness or model updates for future runs.">
  </picture></a><a href="./assets/alpha-systems-loop-dark.png#gh-dark-mode-only"><picture>
    <source media="(max-width: 1023px)" srcset="./assets/alpha-systems-loop-mobile-dark.png">
    <img src="./assets/alpha-systems-loop-dark.png" width="100%" alt="AlphaApollo plans, acts, and checks with models, tools, skills, and memory, producing results and execution traces. AlphaDiana measures verifier scores, failure modes, and resource use. AlphaHebe proposes, evaluates, and selects harness or model updates for future runs.">
  </picture></a>
</p>

## Research topics

Three research topics connect the Alpha systems with trustworthy learning&nbsp;and&nbsp;structured&nbsp;data.

### Topic 1 (Methodology)

*How to conduct trustworthy reasoning&nbsp;and&nbsp;solve&nbsp;problems?*

Learning and coordination methods inform **AlphaApollo's reasoning** and **AlphaHebe's model&nbsp;and&nbsp;harness&nbsp;optimization**.

- **[CoDaPO (ICML&nbsp;2026)](https://arxiv.org/abs/2606.07950)**<br>
  Adapting policy optimization to model confidence&nbsp;and&nbsp;task&nbsp;difficulty.
- **[RewardFlow (NeurIPS&nbsp;2026)](https://arxiv.org/abs/2603.18859)**<br>
  Estimating action-level rewards from the structure&nbsp;of&nbsp;state&nbsp;graphs.
- **[TACA (NeurIPS&nbsp;2026)](https://arxiv.org/abs/2611.11330)**<br>
  Assigning credit across tool-use transitions for more&nbsp;reliable&nbsp;agent&nbsp;learning.
- **[ECON (ICML&nbsp;2025)](https://arxiv.org/abs/2506.08292)**<br>
  Coordinating agent beliefs using the&nbsp;Bayesian&nbsp;Nash&nbsp;equilibrium.
- **[Co-rewarding (ICLR&nbsp;2026)](https://openreview.net/forum?id=fDk95XPsCU)**<br>
  Self-supervised reinforcement learning&nbsp;to&nbsp;improve&nbsp;reasoning.

<details>
<summary>More in this topic</summary>

- [Multi-agent Communication (NeurIPS&nbsp;2026)](https://arxiv.org/abs/2610.03769)<br>
  Explaining when compressed messages help multi-agent decisions and when raw&nbsp;context&nbsp;works&nbsp;better.
- [Multi-token Prediction (NeurIPS&nbsp;2026)](https://arxiv.org/abs/2611.31966)<br>
  Improving multi-token prediction with complementary supervision from full&nbsp;and&nbsp;masked&nbsp;contexts.
- [DyPO (ICML&nbsp;2025 Workshop)](https://openreview.net/pdf?id=OWDBiMKYdo)<br>
  Optimizing multi-turn reasoning with environment feedback at&nbsp;each&nbsp;interaction&nbsp;step.
- [Causal Reasoning (AAAI&nbsp;2025)](https://ojs.aaai.org/index.php/AAAI/article/view/33669)<br>
  Optimizing reasoning prompts by estimating the causal effects&nbsp;of&nbsp;instruction&nbsp;features.
- [RGIB (NeurIPS&nbsp;2023)](https://arxiv.org/abs/2311.01196)<br>
  Learning robust graph representations when edge noise corrupts both&nbsp;topology&nbsp;and&nbsp;labels.
- [CoPA (NeurIPS&nbsp;2024)](https://arxiv.org/abs/2410.12474)<br>
  Adapting images and prototypes separately to new domains&nbsp;with&nbsp;few&nbsp;labels.

</details>

### Topic 2 (Evaluation)

*Where is the boundary of reasoning&nbsp;capabilities,&nbsp;and&nbsp;why?*

Benchmarks and failure analysis inform **AlphaDiana's evaluation**, with a focus on reasoning limits,&nbsp;robustness,&nbsp;and&nbsp;safety.

- **[Landscape of Thoughts (ICLR&nbsp;2026)](https://arxiv.org/abs/2503.22165)**<br>
  Visualizing the reasoning processes&nbsp;of&nbsp;language&nbsp;models.
- **[AR-Bench (ICML&nbsp;2025)](https://arxiv.org/abs/2506.08295)**<br>
  Evaluating reasoning and question asking when key&nbsp;information&nbsp;is&nbsp;missing.
- **[NoRa (NeurIPS&nbsp;2024)](https://arxiv.org/abs/2410.23856)**<br>
  Studying how noisy reasoning steps affect a&nbsp;model's&nbsp;final&nbsp;answer.
- **[DeepInception (NeurIPS&nbsp;2024 SafeGenAI&nbsp;Workshop)](https://arxiv.org/abs/2311.03191)**<br>
  Probing language-model safety&nbsp;with&nbsp;jailbreak&nbsp;prompts.

<details>
<summary>More in this topic</summary>

- [SATBench (EMNLP&nbsp;2025)](https://aclanthology.org/2025.emnlp-main.1716/)<br>
  Evaluating logical reasoning with automatically generated SAT puzzles&nbsp;of&nbsp;controllable&nbsp;difficulty.
- [VeriBench (ICML&nbsp;2025 AI&nbsp;for&nbsp;Math&nbsp;Workshop)](https://scholar.google.com/citations?view_op=view_citation&user=GVXErr0AAAAJ&citation_for_view=GVXErr0AAAAJ:aqlVkmm33-oC)<br>
  Evaluating end-to-end code verification through Lean 4 programs, tests,&nbsp;specifications,&nbsp;and&nbsp;proofs.
- [CertJudge (ICML&nbsp;2026 AI&nbsp;for&nbsp;Math&nbsp;Workshop)](https://openreview.net/pdf?id=xmHP3UhGQ8)<br>
  Testing LLM judges through falsifiable checks on&nbsp;Lean&nbsp;4&nbsp;artifacts.
- [G-effect (ICLR&nbsp;2025)](https://arxiv.org/abs/2502.19301)<br>
  Using model gradients to diagnose the effects of&nbsp;LLM&nbsp;unlearning&nbsp;objectives.
- [NTTA (ICLR&nbsp;2025)](https://arxiv.org/abs/2502.14604)<br>
  Separating classification and noise detection in vision-language models&nbsp;at&nbsp;test&nbsp;time.
- [EOE (ICML&nbsp;2024)](https://arxiv.org/abs/2406.00806)<br>
  Zero-shot outlier detection using class labels&nbsp;generated&nbsp;by&nbsp;LLMs.
- [Graph Reconstruction Attacks (ICML&nbsp;2023)](https://arxiv.org/abs/2306.09104)<br>
  Studying graph privacy leakage through Markov chain&nbsp;attacks&nbsp;and&nbsp;defenses.
- [Fairness Surrogates (TMLR&nbsp;2024)](https://arxiv.org/abs/2310.11211)<br>
  Reducing gaps between fairness definitions and surrogate objectives to improve&nbsp;fairness&nbsp;and&nbsp;stability.

</details>

### Topic 3 (Application)

*How to boost scientific discovery and&nbsp;solve&nbsp;real‑world&nbsp;problems?*

Applications in spatial reasoning, molecules, and knowledge graphs connect the loop&nbsp;to&nbsp;scientific&nbsp;discovery.

- **[Spatial Harness (NeurIPS&nbsp;2026)](https://spatial-harness.github.io/)**<br>
  Grounding spatial reasoning in world states checked by&nbsp;a&nbsp;physics&nbsp;engine.
- **[RePO (ICLR&nbsp;2026)](https://arxiv.org/abs/2603.05900)**<br>
  Learning to optimize molecules with LLMs&nbsp;and&nbsp;reference&nbsp;examples.
- **[Learning to Evolve (ICML&nbsp;2026 AI&nbsp;for&nbsp;Math&nbsp;Workshop)](https://scholar.google.com/citations?view_op=view_citation&user=GVXErr0AAAAJ&citation_for_view=GVXErr0AAAAJ:g5m5HwL7SMYC)**<br>
  Training molecular refinement with rewards&nbsp;for&nbsp;stepwise&nbsp;progress.
- **[Neural Atoms (ICLR&nbsp;2024)](https://arxiv.org/abs/2311.01276)**<br>
  Modeling interactions across distant atoms&nbsp;in&nbsp;molecular&nbsp;graphs.
- **[AdaProp (KDD&nbsp;2023)](https://arxiv.org/abs/2205.15319)**<br>
  Adapting graph propagation for scalable reasoning&nbsp;on&nbsp;knowledge&nbsp;graphs.

<details>
<summary>More in this topic</summary>

- [Deliberate Evolution (ICML&nbsp;2026)](https://arxiv.org/abs/2606.04360)<br>
  Improving symbolic regression through adaptive search, analytical tools,&nbsp;and&nbsp;reflective&nbsp;memory.
- [Physics Reasoner (COLING&nbsp;2025)](https://aclanthology.org/2025.coling-main.747/)<br>
  Combining formula retrieval with checklists to guide LLM reasoning&nbsp;on&nbsp;physics&nbsp;problems.
- [One-shot Subgraph Reasoning (ICLR&nbsp;2024)](https://arxiv.org/abs/2403.10231)<br>
  Scaling knowledge graph reasoning with one relevant&nbsp;subgraph&nbsp;per&nbsp;query.
- [KGTuner (ACL&nbsp;2022)](https://arxiv.org/abs/2205.02460)<br>
  Accelerating hyperparameter search by transferring promising configurations from small subgraphs&nbsp;to&nbsp;full&nbsp;graphs.
- [Federated RL for WiFi (VTC 2020-Fall)](https://ieeexplore.ieee.org/document/9348485/)<br>
  Combining federated learning and reinforcement learning to improve WiFi throughput&nbsp;and&nbsp;user&nbsp;fairness.

</details>

## Research collaborations

We welcome collaborations with **visiting Ph.D. students, research assistants, and undergraduate researchers** interested in trustworthy reasoning and scientific discovery. To discuss opportunities,&nbsp;please&nbsp;[email&nbsp;me](mailto:andrewzhou924@gmail.com).
