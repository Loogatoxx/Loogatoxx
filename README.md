<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="Carlos Gameiro — AI Builder · AI Systems & Workflow Builder" src="assets/banner-light.svg" width="100%">
</picture>

### Hi, I'm Carlos

I'm a student developer from Portugal, finishing a two-year degree in **Information Systems Technology & Programming** at the [Polytechnic Institute of Tomar](https://www.ipt.pt/).

I build with AI. I've been using **Claude Code** daily since May 2026. I write the specs, choose the architecture, coordinate several AI agents (Claude, Codex, Gemini) on the same project, and review what they produce. Then I ship real tools that I actually use: a per-app volume mixer for macOS, an offline music player with on-device recommendations, browser extensions, games.

I'm also open about the method. Every project keeps a `historique_prompts.md` file, a log of what I asked the AI and why. You can read exactly how each project was built.

> **Now:** making my workflow reusable as Claude Code skills, hooks and plugins → [`claude-code-workflows`](https://github.com/Loogatoxx/claude-code-workflows)<br>
> **Learning:** reading my own codebases line by line, focusing on Kotlin and Swift<br>
> **Next:** a development internship in Portugal, from February 2027

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/frise-dark.svg"><img alt="" src="assets/frise-light.svg" width="100%"></picture>

### Featured projects

<a href="https://github.com/Loogatoxx/Rouages"><img alt="Rouages gameplay: clockwork toys defend the central clock against a swarm of beetles on a wooden model board" src="assets/rouages-demo.gif" width="100%"></a>
<sub><b>Rouages</b>, a few seconds of a real game, played by the game's own auto-player and recorded by Godot.</sub>

<p>
<a href="https://github.com/Loogatoxx/Rouages"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/rouages-dark.svg"><img alt="Rouages — Clockwork 3D tower defense built in five days by a team of AI agents: Claude leads, Codex codes, Gemini designs. (Godot 4.7 · GDScript · 146 tests)" src="assets/cards/rouages-light.svg" width="49%"></picture></a>
<a href="https://github.com/Loogatoxx/claude-code-workflows"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/claude-code-workflows-dark.svg"><img alt="claude-code-workflows — My Claude Code setup as a plugin marketplace: multi-AI bridge, token economy, a hook that blocks leaked secrets. (Claude Code · Shell · Python)" src="assets/cards/claude-code-workflows-light.svg" width="49%"></picture></a>
</p>
<p>
<a href="https://github.com/Loogatoxx/AppMixer"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/appmixer-dark.svg"><img alt="AppMixer — Per-app volume mixer for macOS, from 0 to 200 %, with no kernel driver. I use it every day. (Swift · SwiftUI · Core Audio)" src="assets/cards/appmixer-light.svg" width="49%"></picture></a>
<a href="https://github.com/Loogatoxx/Onzer"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/onzer-dark.svg"><img alt="Onzer — 100 % local, offline music player with an on-device recommendation engine that learns your taste. (Rust · Tauri 2 · React)" src="assets/cards/onzer-light.svg" width="49%"></picture></a>
</p>
<p>
<a href="https://github.com/Loogatoxx/GoSaver"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/gosaver-dark.svg"><img alt="GoSaver — A storage atlas for macOS: your disk drawn as a map you can explore, clean up and migrate. (Swift · SwiftUI · RealityKit)" src="assets/cards/gosaver-light.svg" width="49%"></picture></a>
<a href="https://github.com/Loogatoxx/Lysto"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/lysto-dark.svg"><img alt="Lysto — Browser extension that spots the show you're watching on any streaming site and resumes it later. (JavaScript · WebExtensions)" src="assets/cards/lysto-light.svg" width="49%"></picture></a>
</p>
<p>
<a href="https://github.com/Loogatoxx/pokerogue-bot"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/pokerogue-bot-dark.svg"><img alt="pokerogue-bot — A reinforcement-learning agent that plays PokeRogue and explains each of its decisions. (Python · PyTorch · TypeScript)" src="assets/cards/pokerogue-bot-light.svg" width="49%"></picture></a>
<a href="https://github.com/Loogatoxx/gridrunner"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/gridrunner-dark.svg"><img alt="GRIDRUNNER — Hacker-terminal web game: a virtual file system, a command parser and a five-mission campaign. (Vanilla JS · playable online)" src="assets/cards/gridrunner-light.svg" width="49%"></picture></a>
</p>

<sub>GRIDRUNNER runs in your browser: <a href="https://loogatoxx.github.io/gridrunner/">play it →</a></sub>

<details>
<summary><b>More projects</b></summary>

<br>

| Project | What it does | Stack |
|---|---|---|
| **[recreate](https://github.com/Loogatoxx/recreate)** | Learn to code through visual reverse engineering: look at a target, rebuild it, and a gauge shows how close you are. | Next.js · React |
| **[agente-explorador-arena-rag](https://github.com/Loogatoxx/agente-explorador-arena-rag)** | An autonomous Java agent that explores a 3D arena and solves puzzles with a local RAG pipeline (Ollama). Built with [Afonso Trindade](https://github.com/Afonso4538) for our final year project. | Java · REST · Ollama |
| **[unbound-fr](https://github.com/Loogatoxx/unbound-fr)** | Tooling for a French translation of the Pokémon Unbound ROM hack, within the cartridge's memory limits. No ROM included. | Python |
| **RemoteLink** (private) | Control an Android phone from a Mac terminal over signed MQTT, even on 4G/5G. The source stays private for security reasons. | Kotlin · MQTT |

</details>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/frise-dark.svg"><img alt="" src="assets/frise-light.svg" width="100%"></picture>

### How I work

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/methode-dark.svg"><img alt="How I work: I write the spec, Claude Code leads, Codex and Gemini build from briefs in parallel, everything is cross-reviewed and tested, and I approve every commit." src="assets/methode-light.svg" width="100%"></picture>

- **Spec first.** I write down the goal, scope and constraints before any code. AI agents get a brief, not a vague wish.
- **Several agents, one owner.** Claude Code leads; Codex and Gemini work from one-page briefs through MCP and [bridge scripts](https://github.com/Loogatoxx/claude-code-workflows/tree/main/plugins/multi-ai-bridge). The reviewer is never the producer.
- **Everything is logged.** Prompts, decisions and dead ends go into the repo, so the history explains itself.
- **Tools I use myself.** Most of these projects exist because I needed them.

### Stack

**Languages:** C · JavaScript / TypeScript · Python · HTML / CSS · SQL · and, in my projects, Swift · Kotlin · Rust · Java · GDScript
**Frameworks & platforms:** React · Next.js · Tauri · SwiftUI · Android · Godot · Supabase · WebExtensions
**AI tooling:** Claude Code (skills, hooks, subagents, plugins) · Codex · Antigravity (Gemini) · MCP servers: Blender, Roblox Studio, agy-bridge · Hyper3D (image-to-3D) · Ollama · PyTorch

### Languages

Portuguese (native) · French (fluent, schooled in France) · English (B2) · Spanish (B1)

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/frise-dark.svg"><img alt="" src="assets/frise-light.svg" width="100%"></picture>

### Get in touch

[![Email](https://img.shields.io/badge/Email-carlos.santos.gameiro%40gmail.com-1a4d7a?style=flat-square&logo=gmail&logoColor=white)](mailto:carlos.santos.gameiro@gmail.com)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Carlos%20Gameiro-1a4d7a?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/carlos-gameiro-a7562a398/)
