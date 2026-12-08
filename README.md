## Hi! I am "Andrew" Zhanke&nbsp;Zhou&nbsp;·&nbsp;周展科

I study **trustworthy machine reasoning with foundation models**, from reliable problem solving&nbsp;to&nbsp;scientific&nbsp;discovery.

I received my PhD from **Hong Kong Baptist University**, advised by [Prof.&nbsp;Bo&nbsp;Han](https://bhanml.github.io/).

I lead the reasoning team in the **[TMLR Group](https://bhanml.github.io/group.html)** and work closely with [Prof.&nbsp;Jiangchao&nbsp;Yao](https://sunarker.github.io/).

I was a visiting student at **Stanford University** ([STAIR Lab](https://stair.cs.stanford.edu/team/)) with [Prof.&nbsp;Sanmi&nbsp;Koyejo](https://cs.stanford.edu/~sanmi/), and at **Tsinghua University** ([LARS Group](https://lars-group.github.io/pages/group.html)) with [Prof.&nbsp;Quanming&nbsp;Yao](https://lars-group.github.io/) and&nbsp;[Prof.&nbsp;Yongqi&nbsp;Zhang](https://yzhangee.github.io/).

[Website](https://andrewzhou924.github.io/) · [Google&nbsp;Scholar](https://scholar.google.com/citations?user=GVXErr0AAAAJ&hl=en) · [LinkedIn](https://www.linkedin.com/in/zhanke-zhou-8230291bb/)&nbsp;·&nbsp;[Email](mailto:andrewzhou924@gmail.com)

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

- **[AlphaApollo](https://alphaapollo.org/)** solves tasks with foundation models, tools, skills,&nbsp;and&nbsp;memory.&nbsp;[[code]](https://github.com/tmlr-group/AlphaApollo)
- **[AlphaDiana](https://alphadiana.org/)** independently evaluates results, diagnoses failures, and&nbsp;measures&nbsp;cost.&nbsp;[[code]](https://github.com/tmlr-group/AlphaDiana)
- **[AlphaHebe](https://alphahebe.org/)** uses this feedback to test and select model or workflow updates for&nbsp;future&nbsp;runs.&nbsp;[[code]](https://github.com/tmlr-group/AlphaHebe)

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

These three topics connect the Alpha systems with my research on trustworthy learning&nbsp;and&nbsp;machine&nbsp;reasoning.

**Topic 1 (Methodology):** *How to conduct trustworthy reasoning&nbsp;and&nbsp;solve&nbsp;problems?*

Learning and coordination methods inform **AlphaApollo's reasoning** and **AlphaHebe's model&nbsp;and&nbsp;harness&nbsp;optimization**.

- **[CoDaPO (ICML&nbsp;2026)](https://arxiv.org/abs/2606.07950)**： Adapting policy optimization to model confidence&nbsp;and&nbsp;task&nbsp;difficulty.
- **[RewardFlow (NeurIPS&nbsp;2026)](https://arxiv.org/abs/2603.18859)**： Estimating action-level rewards from the structure&nbsp;of&nbsp;state&nbsp;graphs.
- **[TACA (NeurIPS&nbsp;2026)](https://arxiv.org/abs/2611.11330)**： Assigning credit across tool-use transitions for more&nbsp;reliable&nbsp;agent&nbsp;learning.
- **[Co-rewarding (ICLR&nbsp;2026)](https://openreview.net/forum?id=fDk95XPsCU)**： Self-supervised reinforcement learning&nbsp;to&nbsp;improve&nbsp;reasoning.
- **[ECON (ICML&nbsp;2025)](https://arxiv.org/abs/2506.08292)**： Coordinating agent beliefs using the&nbsp;Bayesian&nbsp;Nash&nbsp;equilibrium.

<details>
<summary>More in this topic · 5 papers</summary>

- [Multi-agent Communication (NeurIPS&nbsp;2026)](https://arxiv.org/abs/2610.03769)： Explaining when compressed messages help multi-agent decisions and when raw&nbsp;context&nbsp;works&nbsp;better.
- [Multi-token Prediction (NeurIPS&nbsp;2026)](https://arxiv.org/abs/2611.31966)： Improving multi-token prediction with complementary supervision from full&nbsp;and&nbsp;masked&nbsp;contexts.
- [Causal Reasoning (AAAI&nbsp;2025)](https://ojs.aaai.org/index.php/AAAI/article/view/33669)： Optimizing reasoning prompts by estimating the causal effects&nbsp;of&nbsp;instruction&nbsp;features.
- [CoPA (NeurIPS&nbsp;2024)](https://arxiv.org/abs/2410.12474)： Adapting images and prototypes separately to new domains&nbsp;with&nbsp;few&nbsp;labels.
- [RGIB (NeurIPS&nbsp;2023)](https://arxiv.org/abs/2311.01196)： Learning robust graph representations when edge noise corrupts both&nbsp;topology&nbsp;and&nbsp;labels.

</details>

**Topic 2 (Evaluation):** *Where is the boundary of reasoning&nbsp;capabilities,&nbsp;and&nbsp;why?*

Benchmarks and failure analysis inform **AlphaDiana's evaluation**, with a focus on reasoning limits,&nbsp;robustness,&nbsp;and&nbsp;safety.

- **[Landscape of Thoughts (ICLR&nbsp;2026)](https://arxiv.org/abs/2503.22165)**： Visualizing the reasoning processes&nbsp;of&nbsp;language&nbsp;models.
- **[AR-Bench (ICML&nbsp;2025)](https://arxiv.org/abs/2506.08295)**： Evaluating reasoning and question asking when key&nbsp;information&nbsp;is&nbsp;missing.
- **[NoRa (NeurIPS&nbsp;2024)](https://arxiv.org/abs/2410.23856)**： Studying how noisy rationales in prompting examples affect a&nbsp;model's&nbsp;final&nbsp;answer.
- **[DeepInception (NeurIPS&nbsp;2024 SafeGenAI&nbsp;Workshop)](https://arxiv.org/abs/2311.03191)**： Probing language-model safety&nbsp;with&nbsp;jailbreak&nbsp;prompts.
- **[Graph Reconstruction Attacks (ICML&nbsp;2023)](https://arxiv.org/abs/2306.09104)**： Studying graph privacy leakage through Markov chain&nbsp;attacks&nbsp;and&nbsp;defenses.

<details>
<summary>More in this topic · 7 papers</summary>

- [CertJudge (ICML&nbsp;2026 AI&nbsp;for&nbsp;Math&nbsp;Workshop)](https://openreview.net/pdf?id=xmHP3UhGQ8)： Testing LLM judges through falsifiable checks on&nbsp;Lean&nbsp;4&nbsp;artifacts.
- [SATBench (EMNLP&nbsp;2025)](https://aclanthology.org/2025.emnlp-main.1716/)： Evaluating logical reasoning with automatically generated SAT puzzles&nbsp;of&nbsp;controllable&nbsp;difficulty.
- [VeriBench (ICML&nbsp;2025 AI&nbsp;for&nbsp;Math&nbsp;Workshop)](https://icml.cc/virtual/2025/52376)： Evaluating end-to-end code verification through Lean 4 programs, tests,&nbsp;specifications,&nbsp;and&nbsp;proofs.
- [G-effect (ICLR&nbsp;2025)](https://arxiv.org/abs/2502.19301)： Using model gradients to diagnose the effects of&nbsp;LLM&nbsp;unlearning&nbsp;objectives.
- [NTTA (ICLR&nbsp;2025)](https://arxiv.org/abs/2502.14604)： Separating classification and noise detection in vision-language models&nbsp;at&nbsp;test&nbsp;time.
- [EOE (ICML&nbsp;2024)](https://arxiv.org/abs/2406.00806)： Zero-shot outlier detection using class labels&nbsp;generated&nbsp;by&nbsp;LLMs.
- [Fairness Surrogates (TMLR&nbsp;2024)](https://arxiv.org/abs/2310.11211)： Reducing gaps between fairness definitions and surrogate objectives to improve&nbsp;fairness&nbsp;and&nbsp;stability.

</details>

**Topic 3 (Application):** *How to boost scientific discovery and&nbsp;solve&nbsp;real‑world&nbsp;problems?*

Applications in spatial reasoning, molecules, and knowledge graphs connect the loop&nbsp;to&nbsp;scientific&nbsp;discovery.

- **[RePO (ICLR&nbsp;2026)](https://arxiv.org/abs/2603.05900)**： Learning to optimize molecules with LLMs&nbsp;and&nbsp;reference&nbsp;examples.
- **[Neural Atoms (ICLR&nbsp;2024)](https://arxiv.org/abs/2311.01276)**： Modeling interactions across distant atoms&nbsp;in&nbsp;molecular&nbsp;graphs.
- **[Spatial Harness (NeurIPS&nbsp;2026)](https://spatial-harness.github.io/)**： Grounding spatial reasoning in world states checked by&nbsp;a&nbsp;physics&nbsp;engine.
- **[Learning to Evolve (ICML&nbsp;2026 AI&nbsp;for&nbsp;Math&nbsp;Workshop)](https://icml.cc/virtual/2026/82445)**： Training molecular refinement with rewards&nbsp;for&nbsp;stepwise&nbsp;progress.
- **[AdaProp (KDD&nbsp;2023)](https://arxiv.org/abs/2205.15319)**： Adapting graph propagation for scalable reasoning&nbsp;on&nbsp;knowledge&nbsp;graphs.

<details>
<summary>More in this topic · 4 papers</summary>

- [Deliberate Evolution (ICML&nbsp;2026)](https://arxiv.org/abs/2606.04360)&nbsp;[[code]](https://github.com/Xinyu-Pang/Deliberate-Evolution)： Improving symbolic regression through adaptive search, analytical tools,&nbsp;and&nbsp;reflective&nbsp;memory.
- [Physics Reasoner (COLING&nbsp;2025)](https://aclanthology.org/2025.coling-main.747/)： Combining formula retrieval with checklists to guide LLM reasoning&nbsp;on&nbsp;physics&nbsp;problems.
- [One-shot Subgraph Reasoning (ICLR&nbsp;2024)](https://arxiv.org/abs/2403.10231)： Scaling knowledge graph reasoning with one relevant&nbsp;subgraph&nbsp;per&nbsp;query.
- [KGTuner (ACL&nbsp;2022)](https://arxiv.org/abs/2205.02460)： Accelerating hyperparameter search by transferring promising configurations from small subgraphs&nbsp;to&nbsp;full&nbsp;graphs.

</details>

[Full publication list](https://andrewzhou924.github.io/publications/) · [Google&nbsp;Scholar](https://scholar.google.com/citations?user=GVXErr0AAAAJ&hl=en)

## Join the TMLR Group

We're recruiting **visiting students, trainees, RAs, PhD students, and postdocs** for research on trustworthy machine reasoning, agentic systems, and AI for science. **Remote&nbsp;collaboration&nbsp;is&nbsp;welcome.**

If you'd like to work with me, please [email&nbsp;me](mailto:andrewzhou924@gmail.com?cc=bhanml%40comp.hkbu.edu.hk&subject=TMLR%20Group%20research%20opportunities) and cc [Prof.&nbsp;Bo&nbsp;Han](https://bhanml.github.io/). [About&nbsp;the&nbsp;group ↗](https://bhanml.github.io/group.html)
