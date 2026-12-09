# How the Arcturion agent system is organized

← Back to the [constellation architecture overview](../README.md)

**Folder architecture for about 15 agents, four knowledge stores ("second brains"), a local-model stack, and the workflows and surfaces that connect them.**

The system is file-first. Each agent has its own folder with the same numbered layout, knowledge lives in named stores that people can browse, and installed tools and services run in a separate runtime layer. Agents and people read the same structure.

## 1. Agent folder template

Every agent follows one template. The same structure is repeated across about 15 agents, so a person who knows one agent's folder can navigate all of them.

Business agents include ARCTURUS (CEO), ALTAIR (engineering), COVENANT (governance), CASSIOPEIA (front-end), IO (digital products), LYRA (creative), ORION (research), SIRIUS (finance), NEMESIS (legal), VEGA (trading) and POLARIS (personal ops).

```text
<Agent>/
├── 00 🛡 Governance/                 rules and shared governance references
├── 000 🤖 <Agent>/                   the agent's core
│   ├── Boot/ 🏠 home                 boot manifest and starting point
│   ├── Crew/                         related agents and roles
│   ├── Heartbeats & Automations/     scheduled jobs the agent owns
│   ├── Inbox/                        incoming work and messages
│   ├── Knowledge/                    reference material and methods
│   ├── Memory/                       decisions, lessons, preferences
│   ├── Skills/                       skills the agent uses
│   └── Tools/                        tools the agent uses
├── 01 🖥️ Jurisdiction Overview/      what this agent is responsible for
├── 02–08 <domain departments>/      departments specific to the agent (see below)
├── 09_Linked_Surfaces/               surfaces this agent works through
├── 77 🛠 Back Office/                scripts, templates, prompts
├── 88 📦 Deliverables/               finished work for review
├── 99 🗄️ Archive/                    retired material
├── AGENTS.md · CLAUDE.md · GEMINI.md · ANTIGRAVITY.md · HERMES.md
│                                     harness-neutral instruction files (one source)
├── approvals.json                    per-agent approval gate
└── inbox.md
```

### Department floors by role

The numbered floors from 02 to 08 are filled with departments that match the agent's role.

```text
ALTAIR (engineering)                  VEGA (trading)                     COVENANT (governance)
├── Systems Overview                  ├── Strategies & Playbooks         ├── Memory Integrity
├── Local LLM & Brain                 ├── Execution & Paper Trading      ├── Brain & Knowledge-Graph Governance
├── Integrations & Tools              ├── Markets & Macro                ├── Governance Enforcement
├── Automation & Gates                ├── Crypto & DeFi                  ├── Commandment Compliance
├── Network · Security · Mobility     ├── Intel & Sentiment              ├── Agent Audits & Scorecards
├── System Health & Telemetry         ├── Data Sources & APIs            ├── Drift & Anomaly Detection
├── OPS                               ├── Risk & Performance             └── Promotion Review
└── Voice & Comms                     └── TradingView & Charts
```

The harness-neutral instruction files follow the approach published in [cross-harness-canon](https://github.com/Robert-ArcturionTech/cross-harness-canon) and [harness-neutrality](https://github.com/ArcturionTechnologies/harness-neutrality): one source of instructions, rendered for each coding tool.

## 2. Second brains and knowledge stores

Four stores hold knowledge and memory. Each has one job.

```text
Knowledge and memory stores
├── ARCTURION_Brain/                  knowledge-graph memory engine (SQLite store)
│   ├── engine/                       ingest · graph_builder · edge_inference · assoc_ppr
│   │                                 embedder · aliases · closure · inverse relations
│   │                                 change_feed · enforcement · capacity_admission
│   │                                 companion · code_references · coverage_check
│   │                                 folder_edges · harvesters/ · extractors/
│   │                                 HTTP server · graph viewer
│   ├── cortex/                       learn · nightly · edge_quality · offline_eval
│   │                                 shadow_report · verdicts
│   ├── canon/                        numbered protocols:
│   │                                 entity schema · ingest · maintenance · retrieval
│   │                                 node taxonomy · relationship (predicate) taxonomy
│   │                                 ONTOLOGY.yaml
│   ├── context_packs/                assembled, budgeted context for a question
│   ├── journals/ · sessions/ · staging/
│   └── Ask-Brain iPhone Shortcut · cross-platform access spec
│
├── ATLAS/                            knowledge vault, 18 numbered HQ domains
│   ├── Notebook & Comms HQ
│   ├── Productivity HQ
│   ├── Business HQ
│   ├── Money HQ
│   ├── Trading & Markets HQ
│   ├── Content HQ
│   ├── Universe & Agentic HQ/        governance docs: Truth Hierarchy · Memory Tier System
│   │                                 LLM Tier Routing · Approval Gate Tiers
│   │                                 Anti-Loop Protocol · Cross-Agent Spawn Protocol
│   │                                 fleet connection guides
│   ├── Systems HQ
│   ├── Coaching & Education HQ
│   ├── (personal domains)
│   └── ArcturionGate catalog · Excalidraw diagrams
│
├── ARCTURION_HQ/                     company tower, organized by brand
│   ├── Arcturion Group · ArcturionShop · Arcturion Technologies
│   ├── Arcturion Capital · Dark Ascendant
│   ├── Skills & Tools/ · Playbooks & Templates/ · Shared Creative Assets/
│   └── Decisions & Change Log/
│
└── ARCTURION_EXTERNAL_RUNTIME/       runtime layer (kept apart from Founder-facing folders
    │                                 by a boundary manifest)
    ├── 10_INFRASTRUCTURE/
    │   ├── APIs · Automations · CLIs · Databases · Deployment · Local LLM
    │   ├── MCPs · Monitoring · Skills · System Health · Config
    │   └── Scripts · State · Backups · Shared · Research
    ├── service catalog
    └── arcturion_decision/           Jev / Kev decision models
```

**The Brain in one paragraph.** The Brain turns files into a knowledge graph in SQLite. Ingestion and extractors create nodes; harvesters and edge inference create typed relationships governed by the canon's predicate taxonomy. Retrieval combines keyword, alias and embedding candidates with associative Personalized PageRank (`assoc_ppr`), closure and inverse relations, and returns a budgeted context pack with source pointers. `capacity_admission` scopes access between the business and personal worlds. The cortex layer runs a nightly self-evaluating learning loop (edge quality, offline evaluation, verdicts) with a shadow mode, so proposed changes can be observed before they take effect. The engine's source edition is public: [arcturion-brain](https://github.com/ArcturionTechnologies/arcturion-brain).

## 3. Local LLM stack

```text
Local LLM stack (Apple Silicon, MLX)
├── Always-resident tiers
│   ├── Qwen3-8B                      classify · extract · route
│   └── Qwen3-14B                     reasoning
├── Cold-standby swap set
│   ├── Qwen3-Coder-30B MoE           code
│   ├── Qwen3-30B MoE                 deeper local reasoning
│   ├── Qwen2.5-VL-7B                 vision
│   ├── Qwen3-4B                      small / fast
│   └── Qwen2.5-Coder-14B             routine code
├── Guards
│   ├── model lock                    one generative model loaded at a time
│   └── thermal gate                  decides local vs cloud
├── Obsidian ACP router               sends Obsidian AI plugins to the local pool
├── Local embeddings
└── Self-hosted search                SearXNG · Perplexica
```

The public [local-llm-router](https://github.com/Robert-ArcturionTech/local-llm-router) shows the routing pattern: tiered local-first escalation, a thermal/heartbeat gate, a heavy-model lock, and rate and budget guards.

## 4. Skills, workflows and the surfaces they run on

### Shared skills library (examples)

`agent-orchestrator` · `agent-config-sync` · `agent-token-audit` · `arcturiongate` · `arcturionmail` · `brand-canon` · `carousel-builder` · `competitor-intel` · `daily-brief` · `deep-crawl` · `dispatching-parallel-agents` · `earnings-calendar` · `expense-categorizer`

### Workflows and surfaces

| Workflow | What it does | Surfaces it runs on |
| --- | --- | --- |
| Gateway build queue | Build requests are classified by task class and routed to the Claude Code, Codex or Gemini CLI. | Grok Bot (requests and results), Claude Code, Codex, Gemini CLI |
| Heartbeat automations | Scheduled jobs run with functional probes and record what they did in an action ledger. | Agent `Heartbeats & Automations` folders, runtime layer |
| VEGA / Argos paper trading desk | Paper-only desk with defined desk roles, a risk gate, and an engineer that writes proposals but never applies them. | Desk folders, Grok Bot |
| Lyra social content pipeline | Content production for social channels. | LYRA agent folder, content surfaces |
| Arcturion Decisions | Consults the Jev decision model before major calls; its output is advice, not approval. | Grok Bot, runtime (`arcturion_decision`) |
| Ask-Brain | Asks the Brain a question from a phone. | iPhone Shortcut |

### Surfaces

| Surface | Role |
| --- | --- |
| Grok Bot | Team of about 30 agents organized by department, with routines |
| Claude Code · Codex · Gemini / Antigravity · Hermes | Coding and agent harnesses; each reads its own harness-neutral instruction file |
| Obsidian | ATLAS vault and agent notes; AI plugins routed to the local model pool |
| Discord | Separate business and personal servers |
| Telegram | Messaging surface |
| Notion | Separate business and personal workspaces |
| iPhone Shortcut (Ask-Brain) | Mobile Brain queries |
| Voice (ElevenLabs, Kokoro) | Spoken output from agents |
| Apple Calendar and Reminders | Through a governed calendar service |
| Cloudflare tunnels | Remote access (hostnames not shown) |

The business and personal worlds are kept apart through capacity-scoped surfaces: separate Discord servers, separate Notion workspaces, and business/personal access scoping in the Brain.

## 5. How it connects

```mermaid
flowchart LR
    F([Founder: direction and approval])

    subgraph Surfaces
        GB[Grok Bot team<br/>~30 agents, routines]
        CLI[Coding harnesses<br/>Claude Code · Codex · Gemini · Hermes]
        OBS[Obsidian]
        MSG[Discord · Telegram<br/>business and personal, separate]
        NOT[Notion<br/>business and personal]
        PH[iPhone Shortcut<br/>Ask-Brain]
        VO[Voice<br/>ElevenLabs · Kokoro]
        CAL[Governed calendar<br/>Apple Calendar · Reminders]
    end

    subgraph Agents["Agent folders (shared template)"]
        A1[ARCTURUS · ALTAIR · COVENANT]
        A2[LYRA · ORION · SIRIUS · NEMESIS]
        A3[VEGA · POLARIS · CASSIOPEIA · IO]
        GATE{{approvals.json<br/>per-agent approval gate}}
    end

    subgraph Knowledge["Knowledge stores"]
        BR{{Brain<br/>knowledge graph · SQLite<br/>predicate canon · context packs}}
        AT[ATLAS<br/>18 HQ domains]
        HQ[ARCTURION_HQ<br/>company tower by brand]
    end

    subgraph Runtime["Runtime layer (boundary manifest)"]
        RT[Infrastructure tree<br/>CLIs · MCPs · automations · monitoring]
        BQ[Gateway build queue<br/>task-class routing]
        DEC[Arcturion Decisions<br/>Jev / Kev]
        HB[Heartbeats<br/>probes · action ledger]
    end

    subgraph Models["Models"]
        LL[Local MLX pool<br/>model lock · thermal gate]
        CL[Cloud models]
    end

    F --> GB
    F --> CLI
    GB --> Agents
    CLI --> Agents
    MSG --> GB
    NOT -.-> Agents
    OBS --> AT
    PH --> BR
    Agents --> GATE
    GATE -->|approved actions| RT
    Agents -->|questions| BR
    BR -->|context packs with sources| Agents
    AT -.->|indexed| BR
    HQ -.->|indexed| BR
    Agents --> HQ
    RT --> BQ
    BQ --> CLI
    Agents --> DEC
    HB --> Agents
    RT --> LL
    LL -->|thermal gate: local or cloud| CL
    Agents --> VO
    Agents --> CAL
```

Dashed lines show indexing relationships, not automatic syncing. The approval gate marks where a person's decision is required before a consequential action.
