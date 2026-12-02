<p align="center">
  <img src="assets/header.svg" width="100%" alt="Everald Tah: AI engineer, game developer, iOS and full-stack builder in London" />
</p>

<p align="center">
  <a href="https://zenith-umbra.vercel.app"><img src="https://img.shields.io/badge/Play-ZENITH%2F%2FUMBRA-FF5A36?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Play ZENITH//UMBRA in your browser" /></a>
  <a href="https://www.roblox.com/games/98535534968890"><img src="https://img.shields.io/badge/Roblox-Colossus%20Raid-00A2FF?style=for-the-badge&logo=roblox&logoColor=white" alt="ZENITH//UMBRA Colossus Raid on Roblox" /></a>
  <a href="https://nebula-dominion.vercel.app"><img src="https://img.shields.io/badge/Play-Nebula%20Dominion-7C3AED?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Play Nebula Dominion in your browser" /></a>
  <a href="https://www.youtube.com/@ZenithUmbra"><img src="https://img.shields.io/badge/YouTube-@ZenithUmbra-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="ZenithUmbra on YouTube" /></a>
</p>

## Hi, I'm Everald 👋

I'm a London-based engineer who takes ideas from a blank repo to a live product, usually on my own. My work sits where **AI agents**, **real-time 3D games** and **native apps** meet:

- an original anime hero shooter that runs in the browser, on Windows, in Unity, on iPhone and on Roblox;
- coding-agent harnesses in TypeScript and Rust, and tools that run Claude Code on local models;
- an iOS notes app with on-device AI and its own fine-tuned 2B model;
- Claude Code running natively on an iPhone.

Alongside this I'm studying cybersecurity and building towards a software company of my own.

> **In one line:** I design the system, write the code, set up the infrastructure, test it, ship it, and write down what I learned.

### 🧭 Start here

<table>
<tr>
<td width="33%" valign="top">

**👋 New here?**

- Play [ZENITH//UMBRA](https://zenith-umbra.vercel.app) in your browser, no install needed
- Join the [Colossus Raid](https://www.roblox.com/games/98535534968890) on Roblox
- Skim the [skills](#-skills-in-depth) below, or the [tech universe](#-tech-universe) for the full tool map
- Every project in [featured work](#-featured-work) has a README that explains how it works

</td>
<td width="33%" valign="top">

**💼 Recruiters**

- **Strongest in:** TypeScript/Node, Python, Swift, C# (Unity) and Rust; LLM agents and tooling; real-time 3D; CI/CD
- **Proof:** a 49k-line Rust workspace with 640+ tests · a game codebase with 260+ automated tests and headless bot matches · iOS apps shipped to TestFlight from GitHub Actions
- **Good fit for:** AI/LLM engineer, applied AI, developer tools, game or engine programmer, full-stack product engineer

</td>
<td width="33%" valign="top">

**📈 Investors**

- **Speed:** since September 2026 I've shipped one game IP on five platforms, a launcher with accounts, friends and parties, and four Apple apps to TestFlight
- **Capital-efficient:** AI pipelines run on free Kaggle TPUs and GPUs, a 6 GB laptop GPU and serverless free tiers
- **Current bets:** ZENITH//UMBRA as a cross-platform game franchise, and Synapse as a private, local-first AI notes app

</td>
</tr>
</table>

## 🧠 Skills in depth

### 🤖 AI engineering & agent systems

*Building the harnesses that let models plan, use tools, run code safely and remember.*

- **Agent harnesses.** [Qwenodyssey](https://github.com/Everaldtah/Qwenodyssey) is a local-first coding-agent CLI tuned for small models (TypeScript, 18k lines). I rewrote it as [Qwenodyssey 2.0](https://github.com/Everaldtah/qwenodyssey-2.0) in **Rust**: 8 crates (core, providers, tools, net, pipeline, swarm, media, CLI), about 49k lines and 640+ tests.
- **Sandboxed execution.** [HELIOS](https://github.com/Everaldtah/helios) gives a host model one tool schema and routes each call to OpenAI Codex or OpenClaude, running inside a per-session **E2B** sandbox that survives reconnects. [Telemachus](https://github.com/Everaldtah/telemachus) puts a coding agent on Telegram, in **Daytona** sandboxes, with live terminal streaming.
- **Local models.** [claudelocal](https://github.com/Everaldtah/claudelocal) runs Claude Code on any GGUF on the machine (llama.cpp, LM Studio, Ollama), switchable from `/model`. [ossify](https://github.com/Everaldtah/ossify) adds a VRAM-aware MoE loader that fits gpt-oss-20b and Qwen3.5-35B-A3B on a 6 GB laptop GPU.
- **Multi-agent orchestration.** I run teams of coding agents in parallel (Claude, Codex, GLM, Kimi, and Qwen on Kaggle TPUs) with task boards, git worktrees, resource limits and a lead agent that merges. [PermPilot](https://github.com/Everaldtah/permpilot) approves their permission prompts from one desktop window.
- **Memory & retrieval.** Obsidian vaults as long-term memory for agents, with embedding search (nomic-embed-text) and wiki-linked knowledge maps of my own codebase.
- **Security agent.** [OpenKaliClaude](https://github.com/Everaldtah/openkalicode) drives a 140-tool Kali Linux catalogue through the Claude Agent SDK or local models, with target-scope validation and a live tool viewer.

### 🧬 Model training & on-device AI

*Getting useful models onto small hardware, from data generation to quantised export.*

- **Synapse Alpha 1.0.** I fine-tuned **Qwen3.5-2B** for transcript clean-up, note-taking and in-app agent work. The training data comes from running the app's own prompt builders against a larger teacher model on Kaggle TPUs, and the result is exported to **MLX 4-bit** for iPhone and **GGUF** for desktop.
- **On-device inference.** Synapse runs Apple Foundation Models and downloadable MLX models (Qwen3, Llama 3.2, Phi-4 mini) on iPhone, with a router that sends only the hard tasks to the cloud.
- **Generative 3D pipeline.** SDXL concept art → TRELLIS image-to-3D → automatic rigging in Blender (MediaPipe pose, bone-heat weights, spring chains for hair and cloth) → Draco/WebP game assets, all on free Kaggle GPUs.
- **Licence-aware.** I check model and dataset licences before they reach a product. For example, I dropped Hunyuan3D because its licence excludes the UK and EU.

### 🎮 Game development & real-time 3D

*One original IP, five builds, with engine work, netcode and testing underneath.*

- **[ZENITH//UMBRA](https://github.com/Everaldtah/zenith-umbra)** is an original anime hero shooter: 10 heroes with mirrored counters, piloted mechs, and a co-op campaign against colossus bosses.
  - **Web & Windows** (TypeScript, Three.js, Electron). I wrote a frame layer over Three.js (frame pacing, interpolation, dynamic resolution, FSR 1 upscaling, broadphase physics) that cut CPU frame time from 16.7 ms to 7.6 ms. Online play has matchmaking, binary netcode, tick rates that adapt to each player's connection (60 down to 8 Hz) and host lag compensation, plus an Overwatch-style career profile. 260+ automated tests, including headless bot matches.
  - **[Unity 6 URP edition](https://github.com/Everaldtah/zenith-umbra-unity)**: the simulation ported to C#; 10-bot matches pass on all 8 maps.
  - **iPhone** (IL2CPP/Metal) with a touch PlayStation-style controller, on TestFlight.
  - **Roblox** (Luau): a battlegrounds game and the live [Colossus Raid](https://www.roblox.com/games/98535534968890), built from the terminal through Roblox Studio's MCP server.
- **[Zenith.net](https://github.com/Everaldtah/zenith-net)** is a Battle.net-style platform: a Next.js site and an Electron launcher with accounts, `Name#1234` tags, friends, presence, parties, forums and installer distribution, on Supabase.
- **[Nebula Dominion](https://nebula-dominion.vercel.app)** is a browser RTS with three races, tech trees and procedural audio, plus a first-person campaign with online co-op over WebRTC.
- **Marketing pipeline.** Gameplay trailers are captured on a deterministic virtual clock at 60 fps, voiced with TTS and uploaded through the YouTube Data API to [@ZenithUmbra](https://www.youtube.com/@ZenithUmbra).

### 📱 iOS, macOS & Apple platforms

*Native Swift apps, built and shipped without a Mac on my desk.*

- **[Synapse](https://github.com/Everaldtah/synapse)**: notes, docs and databases with `[[linked thinking]]`, local-first AI and an Agents tab; Claude runs on your own subscription. Submitted to the App Store.
- **[TermForge](https://github.com/Everaldtah/termforge)**: Claude Code running **in-process on iPhone**. I rebuilt nodejs-mobile with ICU, wired up SwiftTerm, added an iSH-based Linux layer (bash, git, Python, ripgrep) and wrote a fetch shim for V8 without a JIT. On TestFlight.
- **[Z Computer](https://github.com/Everaldtah/zcomputer)**: an AI-controlled computer, with Virtualization.framework VMs on macOS, a v86 x86 emulator on iPhone, 41 model providers, memory and a multi-agent "team mode".
- **CI-only Apple pipeline**: XcodeGen, GitHub Actions macOS runners, the App Store Connect API, automated TestFlight uploads and signing-certificate rotation.

### 🌐 Full-stack web, SaaS & product

*From landing page to database to deploy, and quick to test whether an idea has legs.*

- **Stack:** Next.js 15/16, React, Node, Electron and Tailwind; Postgres (Supabase, Neon) and Redis (Upstash); auth with Clerk and Supabase OAuth/PKCE; deploys to Vercel, Railway, Fly.io and Cloudflare R2.
- **[Katoptron](https://github.com/Everaldtah/katoptron)** streams a Windows desktop to any browser over peer-to-peer WebRTC (NVENC capture, adaptive quality) with touch, keyboard and gamepad control, and per-device pairing instead of a shared password.
- **Rapid validation:** 50+ SaaS MVPs for small businesses (churn prediction, invoice follow-up, review management, SOC 2 evidence, contract renewals), each built to test one idea fast.

### 🛡️ Cybersecurity

*Studying it formally, and building with it in mind.*

- Hands-on with Kali tooling (nmap, nikto, sqlmap, hydra, hashcat, Metasploit) through OpenKaliClaude, which only acts on authorised, in-scope targets.
- Secure by design: per-device pairing and hashed tokens (Katoptron), security-definer database functions for every write (Zenith.net), sandboxed execution for AI-written code (HELIOS), and history scans for secrets before a repo goes public.
- Research: the [AEGIS](https://github.com/Everaldtah/AEGIS-v0.1-Safe-Security-Research-Sandbox) security sandbox (Rust) and [kernel](https://github.com/Everaldtah/AEGIS-OS-KERNEL) experiments (C), [LOGLENS](https://github.com/Everaldtah/LOGLENS-) security monitoring (Swift), and SOC 2 / ISO 27001 compliance tooling.

### ⚙️ Systems, DevOps & Windows internals

- PowerShell and Win32 tools for real problems: [tetherguard](https://github.com/Everaldtah/tetherguard) keeps an iPhone USB tether up and self-repairing, and [btfixer](https://github.com/Everaldtah/btfixer) repairs a stuck Bluetooth stack.
- Resource governance so many agents and GPU jobs can share one laptop safely: commit-charge caps, GPU slots and CPU limits.
- Linux everywhere: WSL distros (Kali, an Arch-based desktop), Docker, and a custom distro experiment ([COGNIX](https://github.com/Everaldtah/COGNIX-DISTRO)).
- GitHub Actions as infrastructure: macOS builds, release pipelines and self-scheduling autonomous agents.

### 🔬 Mathematics, research & quant

- **[bsd-lab](https://github.com/Everaldtah/bsd-lab)**: an independent, pure-Python lab for the Birch and Swinnerton-Dyer formula (Tate's algorithm, L-series, AGM periods, Néron–Tate heights), cross-checked against the LMFDB on about 39,000 curves. The comparison found two real bugs in my code, both now fixed.
- **[P vs NP daily agent](https://github.com/Everaldtah/P-equals-NP-daily-agent-)**: an autonomous Claude Code agent on GitHub Actions that works on open lemmas in **Lean 4** for the public [pequalnp.com](https://pequalnp.com) proof effort, where its contributions are credited.
- **Quant:** crypto trading bots with risk management and Monte Carlo analysis.

## ⭐ Featured work

| Project | What it is | Built with |
|---|---|---|
| [ZENITH//UMBRA](https://github.com/Everaldtah/zenith-umbra) · [play](https://zenith-umbra.vercel.app) | Anime hero shooter on web, Windows, Unity, iOS and Roblox | TypeScript · Three.js · Electron · C# · Luau |
| [Zenith.net](https://github.com/Everaldtah/zenith-net) | Game launcher with accounts, friends, parties and forums | Next.js · Electron · React · Supabase |
| [Synapse](https://github.com/Everaldtah/synapse) | Local-first notes app for iPhone with on-device AI | Swift · MLX · Apple Foundation Models |
| [TermForge](https://github.com/Everaldtah/termforge) | Claude Code running natively on iPhone | Swift · nodejs-mobile · SwiftTerm · iSH |
| [Z Computer](https://github.com/Everaldtah/zcomputer) | AI-controlled virtual machines on Mac and iPhone | Swift · Virtualization.framework · v86 · Go |
| [Qwenodyssey 2.0](https://github.com/Everaldtah/qwenodyssey-2.0) | Coding-agent CLI for local and cloud models | Rust (8 crates, 640+ tests) |
| [HELIOS](https://github.com/Everaldtah/helios) | Codex + OpenClaude harness in E2B sandboxes | TypeScript · E2B |
| [claudelocal](https://github.com/Everaldtah/claudelocal) · [ossify](https://github.com/Everaldtah/ossify) | Claude Code on local models, sized for a 6 GB GPU | Node · llama.cpp · LM Studio · Ollama |
| [OpenKaliClaude](https://github.com/Everaldtah/openkalicode) | AI security agent over Kali Linux tools | TypeScript · Claude Agent SDK · WSL |
| [Katoptron](https://github.com/Everaldtah/katoptron) | Desktop-to-browser streaming with touch control | WebRTC · Next.js · FFmpeg · Win32 |
| [Nebula Dominion](https://github.com/Everaldtah/nebula-dominion) · [play](https://nebula-dominion.vercel.app) | Browser RTS and FPS campaign with online co-op | TypeScript · Three.js · WebRTC |
| [bsd-lab](https://github.com/Everaldtah/bsd-lab) | Birch–Swinnerton-Dyer computational lab | Python · SymPy · mpmath |

## 🌌 Tech universe

<p align="center">
  <img src="assets/tech-universe.svg" width="100%" alt="Logos of 109 companies, AI platforms and tools Everald builds with, grouped into frontier AI labs, AI coding agents, AI infrastructure, languages, engines and frameworks, cloud platforms, and security" />
</p>
<p align="center"><sub>Also available as a <a href="assets/tech-universe.png">PNG</a> for slides and posts.</sub></p>

## 🛠️ How I work

- **Ship, then harden.** Nothing is done until it has tests: unit, end-to-end, and headless bots playing real matches.
- **Write it down.** Research notes, architecture docs and post-mortems live next to the code.
- **Use AI hard, own the result.** I orchestrate agents heavily, but I review, test and answer for everything that ships.
- **Cheap by default.** Free tiers, local GPUs and serverless first; spend money only when it moves the product.

## 📫 Let's talk

I'm open to **AI/LLM engineering roles**, **game and engine work**, **collaborations** and **conversations with investors**.

- Follow me here on GitHub for new releases
- Watch ZENITH//UMBRA on [YouTube](https://www.youtube.com/@ZenithUmbra)

<p align="center"><sub>London, UK · updated December 2026</sub></p>
