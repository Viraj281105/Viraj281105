<a href="https://viraj281105.github.io">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <img src="assets/hero-light.svg" width="100%" alt="Viraj Jadhao. I build AI systems that show their evidence. R&D intern at SAS, open to full-time roles from mid-2027.">
  </picture>
</a>

<p align="center">
  <a href="https://viraj281105.github.io"><img src="https://img.shields.io/badge/website-viraj281105.github.io-1d4ed8?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Website"></a>
  <a href="https://viraj281105.github.io/resume.pdf"><img src="https://img.shields.io/badge/resume-PDF-0f766e?style=for-the-badge&logo=readthedocs&logoColor=white" alt="Resume"></a>
  <a href="https://www.linkedin.com/in/viraj-jadhao-0771b830b/"><img src="https://img.shields.io/badge/LinkedIn-connect-0a66c2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:viraj.jadhao28@gmail.com"><img src="https://img.shields.io/badge/email-say_hi-6d28d9?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/now-dark.svg">
  <img src="assets/now-light.svg" width="100%" alt="Right now: R&D intern at SAS, Jul 2026 to Jun 2027. Studying: B.E. Computer Engineering at PES MCOE, Pune, CGPA 9.4, graduating May 2027. Next: full-time software and ML engineering roles from mid-2027.">
</picture>

### 👋 The short version

I'm a final-year Computer Engineering student in Pune and an R&D intern at SAS. I like building the unglamorous half of AI products: the part that checks the model's homework. If a system reads a hospital bill, a contract or a bank statement, I want it to point at *exactly* where its answer came from, and to say **"I'm not sure"** out loud when it isn't.

Most days that means Python and FastAPI, Java and Spring Boot, TypeScript and React. Lately it also means Rust, because a disk-cleanup tool that might delete your files had better be written in something that argues with you first.

### 🛠️ Things I've built

<a href="https://github.com/Viraj281105/Arogyarakshak"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/arogyarakshak-dark.svg"><img src="assets/arogyarakshak-light.svg" width="49%" alt="ArogyaRakshak: helps Indian patients check hospital bills, insurance denials and medicine prices."></picture></a>
<a href="https://github.com/Viraj281105/Sentinel"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/sentinel-dark.svg"><img src="assets/sentinel-light.svg" width="49%" alt="Sentinel: a Rust desktop app that frees disk space on developer machines without deleting anything outright."></picture></a>
<a href="https://github.com/Viraj281105/LexGuard"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/lexguard-dark.svg"><img src="assets/lexguard-light.svg" width="49%" alt="LexGuard: AI contract review from the signer's side, usable by AI agents through MCP."></picture></a>
<a href="https://github.com/Viraj281105/Finguard-AI"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/finguard-dark.svg"><img src="assets/finguard-light.svg" width="49%" alt="FinGuard AI: import a bank statement, see where the money went, and test decisions before making them."></picture></a>
<a href="https://github.com/Viraj281105/Traffic-Simulation"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/urbanflow-dark.svg"><img src="assets/urbanflow-light.svg" width="98.6%" alt="UrbanFlow: my SAS internship evaluation project, a traffic simulation lab comparing control strategies on identical random seeds."></picture></a>

<details>
<summary><b>🔍 The fun details (click me)</b></summary>
<br>

**🏥 ArogyaRakshak** won't tell you you've been overcharged by 1,335% just because it compared a ₹33 strip of 15 tablets against a ₹2.30 per-tablet ceiling. It compares per unit or not at all. Blurry prescription? Two humans read it independently before any price check runs. Your uploaded document is processed in memory and then forgotten.

**🦀 Sentinel** has a list of places it will *never* touch: your Documents, your Git repos, your `.env` files, your SSH keys and your browser profiles. No setting can change that. Everything else it cleans goes into a quarantine for 14 days first, because "are you sure?" dialogs are not a backup strategy.

**⚖️ LexGuard** must quote the contract word for word for every clause it flags. If the quote isn't actually in the document, the finding gets thrown out. It also treats the contract itself as hostile, so a clause that says *"ignore previous instructions"* gets flagged, not obeyed. AI agents can call it directly over MCP.

**💰 FinGuard AI** keeps money math in Java with exact decimals, because floating-point rupees are how you lose a paisa a day forever. The Python service only *suggests* categories, it's allowed to say "no idea", and it never overwrites a choice you made.

**🚦 UrbanFlow** runs every traffic strategy (fixed-time signals, adaptive signals, roundabouts and RL agents) on the *same* random seed. Every strategy faces the same cars at the same moments, so when one wins, it isn't because it got easier traffic.

</details>

### 🧪 Also in the lab

| | Project | What it does |
|:-:|---|---|
| 🌱 | [**GroundTruth**](https://github.com/Viraj281105/GroundTruth) | Checks whether carbon-credit projects *caused* the gains they claim, using synthetic controls built from satellite data |
| 🗣️ | [**SeedheBol**](https://github.com/Viraj281105/SeedheBol) | Offline, voice-first language learning for India's migrant workers, with speech models running fully on the phone |
| 🪙 | [**TokenLens**](https://github.com/Viraj281105/TokenLens) | Middleware that compresses prompts, caches look-alike requests and routes easy ones to cheaper LLMs ([live demo](https://tokenlens-bddi.onrender.com)) |
| 🧾 | [**MedGuard**](https://github.com/Viraj281105/MedGuard) | A 24-hour hackathon build with five AI agents auditing a hospital bill. It grew up into ArogyaRakshak |
| 🌍 | [**ClimateX**](https://github.com/Viraj281105/ClimateX) | Live air-quality maps plus causal "what if this policy happened?" estimates for Indian states |
| 🌊 | [**FloatChat**](https://github.com/Viraj281105/FloatChat) | Ask the ocean questions in plain English, using millions of ARGO float records behind it |
| 💓 | [**ECG FPGA accelerator**](https://github.com/Viraj281105/ecg_fpga_accelerator) | A tiny 1D CNN on an FPGA that spots irregular heartbeats in real time |

### 🧰 What I reach for

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <img src="assets/stack-light.svg" width="100%" alt="Python, Java, TypeScript, Rust, SQL, FastAPI, Spring Boot, PostgreSQL, Redis, SQLite, React, Next.js, Tauri, PyTorch, Hugging Face, LangGraph, RAG, FAISS, pgvector, MCP, DoWhy, Docker, Kubernetes, Terraform, GitHub Actions, AWS">
</picture>

### 🌱 Off the keyboard

- 🏁 Ran a college-wide hackathon of **160 teams and 500+ people** as the sole organiser and point of contact, from scheduling to the last minute.
- 🎓 Vice Chair of our **ACM Student Chapter**, running 6+ technical workshops.
- 🤝 Sponsorship lead for the **MPulse** tech fest: 30+ sponsors and ₹1 lakh+ raised, one cold email at a time.

### 🐍 My commits, being eaten

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="output/github-contribution-grid-snake-dark.svg">
  <img src="output/github-contribution-grid-snake.svg" width="100%" alt="Snake animation eating my GitHub contribution graph">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer-dark.svg">
  <img src="assets/footer-light.svg" width="100%" alt="If it can't show its evidence, it doesn't ship.">
</picture>

<sub>Graphics are plain animated SVGs generated by <a href="scripts/build_assets.py"><code>scripts/build_assets.py</code></a>, in light and dark versions.</sub>
