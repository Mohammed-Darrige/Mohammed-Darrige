<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/svg/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/svg/hero-light.svg" />
    <img src="assets/svg/hero-dark.svg" alt="Mohammed Darrige - Deep Learning, NLP, Computer Vision, Multimodal AI" width="100%" />
  </picture>
</p>

Third-year Artificial Intelligence and Data Engineering undergraduate at **Firat University**, Co-Founder, General Secretary, and Research &amp; Development Coordinator at **[DIYAK](https://github.com/diyak-firat)**, and **Kaggle Notebooks Expert**. I focus on leak-free evaluation, fault-tolerant pipelines, and turning research ideas into reproducible systems.

<p align="center">
  <a href="https://darrige.tech">darrige.tech</a> ·
  <a href="https://www.linkedin.com/in/mohammed-darrige/">LinkedIn</a> ·
  <a href="https://www.kaggle.com/muhammedderric">Kaggle</a> ·
  <a href="https://github.com/diyak-firat">DIYAK</a> ·
  <a href="mailto:derricmuhammed@gmail.com">derricmuhammed@gmail.com</a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/svg/tracks-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/svg/tracks-light.svg" />
    <img src="assets/svg/tracks-dark.svg" alt="Three Engineering Tracks: NLP and Retrieval, Computer Vision, Speech and Decision AI" width="100%" />
  </picture>
</p>

<p align="center">
  <a href="#track-01--nlp--retrieval">Track 01: NLP &amp; Retrieval</a> ·
  <a href="#track-02--computer-vision">Track 02: Computer Vision</a> ·
  <a href="#track-03--speech--decision-ai">Track 03: Speech &amp; Decision AI</a> ·
  <a href="#competitions--applied-experience">Competitions &amp; Experience</a> ·
  <a href="#research--diyak">Research &amp; DIYAK</a> ·
  <a href="#tech-stack--certifications">Tech Stack</a>
</p>

---

## Track 01 · NLP &amp; Retrieval

<p align="center">
  <a href="https://github.com/Mohammed-Darrige/turkish-customer-nlu-rag">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/svg/spec-rag-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="assets/svg/spec-rag-light.svg" />
      <img src="assets/svg/spec-rag-dark.svg" alt="Turkish Customer NLU RAG" width="100%" />
    </picture>
  </a>
</p>

[GitHub Repo](https://github.com/Mohammed-Darrige/turkish-customer-nlu-rag) · `PostgreSQL` · `Hugging Face` · `Docker`

<p align="center">
  <a href="https://github.com/Mohammed-Darrige/all-in-the-mask-tr">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/svg/spec-mask-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="assets/svg/spec-mask-light.svg" />
      <img src="assets/svg/spec-mask-dark.svg" alt="It's All in The [MASK] TR" width="100%" />
    </picture>
  </a>
</p>

[GitHub Repo](https://github.com/Mohammed-Darrige/all-in-the-mask-tr) · [arXiv:2502.03793](https://arxiv.org/abs/2502.03793) · `PyTorch` · `Transformers` · `GitHub Actions`

---

## Track 02 · Computer Vision

<p align="center">
  <a href="https://github.com/Mohammed-Darrige/neural-style-transfer">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/svg/spec-lora-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="assets/svg/spec-lora-light.svg" />
      <img src="assets/svg/spec-lora-dark.svg" alt="Neural Style Transfer" width="100%" />
    </picture>
  </a>
</p>

[GitHub Repo](https://github.com/Mohammed-Darrige/neural-style-transfer) · [Live Demo](https://darrige.tech/projects/neural-style-lab) · [Artoria Dataset (2-person ML course project)](https://www.kaggle.com/datasets/h7alasaleh/artoria-dataset) · `PyTorch` · `Diffusers / LoRA`

---

## Track 03 · Speech &amp; Decision AI

<p align="center">
  <a href="https://github.com/Mohammed-Darrige/multilingual-voice-agent">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/svg/spec-voice-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="assets/svg/spec-voice-light.svg" />
      <img src="assets/svg/spec-voice-dark.svg" alt="Multilingual Voice Agent" width="100%" />
    </picture>
  </a>
</p>

[GitHub Repo](https://github.com/Mohammed-Darrige/multilingual-voice-agent) · [Live Demo](https://darrige.tech) · `Whisper / TTS` · `Python` · `Docker`

<p align="center">
  <a href="https://github.com/Mohammed-Darrige/ai-akinator">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/svg/spec-akinator-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="assets/svg/spec-akinator-light.svg" />
      <img src="assets/svg/spec-akinator-dark.svg" alt="Bayesian Akinator v4" width="100%" />
    </picture>
  </a>
</p>

[GitHub Repo](https://github.com/Mohammed-Darrige/ai-akinator) · [Live Demo](https://darrige.tech/projects/ai-akinator) · Deterministic 2-step information-gain engine (110 targets, 90 TR/EN/AR questions)

<details>
<summary><picture><source media="(prefers-color-scheme: dark)" srcset="assets/svg/btn-benchmarks-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="assets/svg/btn-benchmarks-light.svg" /><img src="assets/svg/btn-benchmarks-dark.svg" alt="Benchmarks and Engineering Details" width="320" height="32" align="absmiddle" /></picture></summary>

- **Turkish Customer NLU RAG:** `97.1%` TR Recall@5 (`82.9%` Hit@1) and `96.0%` out-of-scope abstention recall (`4.0%` FAR) on a frozen 120-query benchmark (`4a654e27...` SHA-256), with grounded `[doc_id:Madde N]` citations.
- **Multilingual Voice Agent:** 6-provider LLM failover with per-key cooldown pooling, `<1 ms` deterministic prompt-injection/PII pre-guard, and serverless neural TTS.
- **Neural Style Transfer:** 3 rank-4 UNet LoRA adapters (`3.08 MiB` each) tracked in a SHA-256 manifest alongside training provenance.
- **Bayesian Akinator v4:** `330/330` simulated runs in `7.11` average questions (`4.96 ms` mean selection time, zero turn-time LLM calls).

</details>

---

## Competitions &amp; Applied Experience

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/svg/competitions-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/svg/competitions-light.svg" />
    <img src="assets/svg/competitions-dark.svg" alt="Competitions and Applied Experience diagram" width="100%" />
  </picture>
</p>

- **Interdisciplinary Robotics &amp; Defense CV:** **APEX Team (TEKNOFEST 2026 Industrial Robotics)** passed PDR (`85.33`) to the mobility video stage (LiDAR/ROS2, PLC, operator control + OpenCV camera modules for QR detection, line tracking, and final approach); currently responsible for training and evaluating robust real-time computer vision detection models for **TEKNOFEST 2027 Air Defense Systems** (in preparation).
- **Industry Internship - Alfa Asistans (Jul-Aug 2026):** Deep Learning &amp; AI Intern; built a Turkish multimodal emotion recognition pipeline (`Wav2Vec2` + `BERTurk`) with a data quality gate and speaker-disjoint evaluation splits.
- **Kaggle Notebooks Expert ([muhammedderric](https://www.kaggle.com/muhammedderric)) &amp; Competitive ML:** Code-first foundation across 17+ public notebooks and 3 datasets (`4.9k+` downloads). **1st Place** in Datathon 2026 (Teknofest Club; broke a ~70% plateau to 78% via data-centric label-noise analysis), **4th / 29** in FEBITEK Datathon, and active competitor across national and global challenges including **TEKNOFEST x Trendyol E-Commerce Hackathon 2026**, **Name That LLM**, **Gemma 4 Good Hackathon**, and **Gemma 4 Developer Agent Paper**.

---

## Research &amp; DIYAK

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/svg/research-map-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/svg/research-map-light.svg" />
    <img src="assets/svg/research-map-dark.svg" alt="Research and DIYAK 2-track diagram" width="100%" />
  </picture>
</p>

At **[DIYAK](https://github.com/diyak-firat)** (NLP &amp; AI Research Club), I coordinate weekly paper readings, critical literature breakdowns, and code-level replications. Alongside club work, I submitted a **TUBITAK 2209-A** undergraduate research proposal on explainable visual/multimodal forgery analysis (under review).

<details>
<summary><picture><source media="(prefers-color-scheme: dark)" srcset="assets/svg/btn-papers-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="assets/svg/btn-papers-light.svg" /><img src="assets/svg/btn-papers-dark.svg" alt="Selected Paper Notes (5)" width="320" height="32" align="absmiddle" /></picture></summary>

- ***It's All in The [MASK]*** ([arXiv:2502.03793](https://arxiv.org/abs/2502.03793)) - Pretrained `W_MLM` single-token prediction vs. `[CLS]` heads; replicated on Turkish encoders in `all-in-the-mask-tr`.
- ***DeepSeek-R1*** ([arXiv:2501.12948](https://arxiv.org/abs/2501.12948)) - Group-relative pure RL (`GRPO`), self-verification emergence, and verifier/reward-hacking limits.
- ***I-JEPA*** ([arXiv:2301.08243](https://arxiv.org/abs/2301.08243)) - Latent-space target prediction with EMA teacher avoiding pixel noise and collapse.
- ***Attention Is All You Need*** ([arXiv:1706.03762](https://arxiv.org/abs/1706.03762)) - Scaled dot-product attention and core Transformer mechanics.
- ***Sparks of Weight-Space Programming*** ([technical note](https://rikiyat.github.io/blog/weight-space-programming/)) - Gradient-free weight inspection and minimal patching boundaries.

</details>

---

## Tech Stack &amp; Certifications

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/svg/tools-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/svg/tools-light.svg" />
    <img src="assets/svg/tools-dark.svg" alt="Python, PyTorch, TensorFlow, Hugging Face, Transformers, Diffusers / LoRA, OpenCV, NumPy, Pandas, Scikit-learn, Matplotlib, Whisper / TTS, Jupyter, Git, GitHub, Docker, PostgreSQL, GitHub Actions" width="100%" />
  </picture>
</p>

- **Certifications:** DeepLearning.AI Machine Learning Specialization · DeepLearning.AI TensorFlow Developer Specialization · Google Introduction to Git and GitHub · BTK Akademi Python Programming Language.
- **Languages:** Arabic (native) · Turkish (full professional) · English (working proficiency).
