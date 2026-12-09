# Arcturion Architecture

![Arcturion architecture — folders people can read, context agents can follow](assets/architecture.svg)

**A file-first design for AI agents. People can walk through it, and agents can boot from it.**

This architecture gives working state a home in named files and folders. A person can open a folder and see what an agent is responsible for, what it is working on and what it has prepared for review. An agent starts from an explicit boot order and knows which floor it owns. It follows links instead of guessing, and it recalls past context by asking a question instead of reading everything.

This repository is a public tour of a private working system. It also includes a small synthetic template that you can inspect, check and adapt.

## 🔭 Two readers, one structure

| Reader | What the structure gives them |
| --- | --- |
| 👤 **People** | Numbered floors with plain names, an overview page at the front, a back office, a deliverables shelf and an archive. Working state is meant to live in files, not only inside a model's context. |
| 🤖 **Agents** | A boot manifest that lists what to load and in what order, clear ownership of each floor, relative links between sources, and recall through a query that returns pointers back to each source. |

The same folders serve both readers, and the rest of the design follows from that choice.

## 🗺 The system at a glance

```mermaid
flowchart LR
    P([Person: direction and review])
    HQ[Shared HQ<br/>governance · skills · projects]
    W[Agent workspaces<br/>boot · domain work · deliverables]
    AT[ATLAS<br/>documents by subject]
    RT[Runtime<br/>installed tools and services]
    B{{Brain<br/>index · retrieval · source pointers}}
    P --> W
    HQ --> W
    W --> RT
    AT -.-> B
    HQ -.-> B
    W -.-> B
    RT -.-> B
    B --> W
    W -->|work for review| P
```

There are four working areas, and each has one job:

- **Agent workspaces** hold each specialist's identity, domain work and deliverables.
- The **shared HQ** holds the governance, skills and project coordination that all agents use.
- **ATLAS** is the document workspace, organized by subject.
- The **runtime** holds installed tools, services and dependencies.

The **Brain** is not a fifth area. It connects the other four: it indexes selected sources and returns a limited amount of context, with a pointer back to each source. Dashed lines show indexing relationships. They do not mean files sync automatically. The [system map](docs/system-map.md) follows one piece of work through every area.

## 🏠 One agent's workspace

The [sample agent](sample-agent/) is a fictional adaptation of the inspected ARCTURUS orchestration workspace, combining shared core shelves with role-specific floors and extensions:

```text
sample-agent/
├── 00 🛡 Governance/              local rules and example shared references
├── 000 🤖 Aster/                  the agent's core
│   ├── Boot/                      manifest, identity, voice, context
│   ├── Knowledge/                 Foundations · Founder · Lessons · Methods
│   │                              Patterns · Sources · Standards
│   ├── Memory/                    Decisions · People · Pointers
│   │                              Preferences · Sessions
│   ├── Identity/ · dashboard/     role-specific structural shelves
│   ├── Skills/ · Tools/           what it can do, and with what
│   ├── Inbox/                     incoming work and intel
│   ├── Heartbeats & Automations/  scheduled routines
│   └── Photo/
├── 01 🖥️ Jurisdiction Overview/   the front door to its domain
├── 02–07                         strategy, orchestration, health, brand,
│                              coherence and growth floors
├── 09_Linked_Surfaces/            links to shared surfaces (empty here)
├── 77 🛠 Back Office/             internal operations
├── 88 📦 Deliverables/            work prepared for human review
├── 99 🗄️ Archive/                 retired material, out of the way
└── AGENTS.md, CLAUDE.md, …        five generated entry pointers
```

**The common floors.** `00` holds the agent's local governance. `000` is the core, with these parts:

- The boot manifest and identity files.
- Two separate shelves: Knowledge for how to do the work, and Memory for what happened.
- Skills, tools, an inbox and scheduled routines.

`01` is the front door. Across the inspected workspaces, floors `77`, `88` and `99` keep the same roles: internal operations, deliverables and retired material.

**What changes per specialist.** Domain floors `02`–`07` are renamed to match each agent's responsibilities, and some specialists add more floors. Extra inner folders such as `Identity`, `Crew`, `dashboard`, `domains` or `logs` appear only where a role needs them. These are optional extensions, not requirements. Aster includes `Identity` and `dashboard` as role-specific examples.

## 🗂 Folder architecture, workflows and surfaces

A detailed map of the working system: the shared agent-folder template and its department floors, the four knowledge stores (the Brain, ATLAS, the company HQ and the runtime layer), the local-model stack, and the workflows and the surfaces they run on. → [docs/folder-architecture.md](docs/folder-architecture.md)

## 📚 ATLAS: a place for the work

ATLAS is the document workspace. It uses numbered subject areas, ordinary folders and readable documents, with links and indexes for moving between them. A document belongs where people can find it and keep it up to date. The public tour maps its numbered areas with privacy-generalized labels and shows selected shared-system subtrees without private contents. → [docs/atlas.md](docs/atlas.md)

## 🧠 The Brain: anatomy and physiology

**Anatomy (how it is built).** Extractors read approved sources and record each one's title, path, summary, timestamps, content hash and links. A graph builder turns these records into nodes connected by typed relationships, stored in SQLite. The same database holds aliases, a full-text index and space for embeddings.

**Physiology (how it works).**

1. A question arrives with a scope.
2. Retrieval looks for matches by exact ID, alias, title and full-text search, plus a vector search where one is available.
3. It follows selected relationships to related records.
4. It returns a context pack that fits a token budget, with a pointer to each source.

Reading and proposed changes follow separate paths. The inspected MCP proposal interface validates fields, scans relevant text for secret patterns and stages proposals for review. That describes the proposal path; it does not certify every ingestion or administrative write.

A pointer tells you where to look next. It is not proof. → [docs/brain.md](docs/brain.md)

## 🚀 Boot: a small fixed kernel, then only what the task needs

The adaptive design starts an agent from a protected kernel: its exact identity and voice files, a shared operating card and a small routing block. These are loaded word for word and never summarized to fit. The private adaptive controller blocks activation if that kernel exceeds its ceiling. The source configuration caps the kernel at 14,000 estimated tokens, which is within a 15k design target for the agent boot. That is a limit set in source code, not a measured live footprint.

Everything else loads only when the task calls for it, and past context comes through the Brain. In this design, "identity" means a written role, voice, ownership and authority that a person with workspace access can inspect. → [docs/boot.md](docs/boot.md)

## 📦 What is in this repository

**Included and runnable**
- `sample-agent/`: a fictional orchestration workspace adapted from an inspected modern layout, with a synthetic boot manifest and example identity files.
- `sample-agent/tools/render_entrypoints.py`: a generator, limited to the sample, that writes the five harness entry pointers from one shared manifest. It comes with regression tests.
- `scripts/check_architecture.py`: a read-only checker for folders, local links, symlinks and generated pointers.

**Documented but not included**
- The private Brain service, the context controller, and the controllers, hooks and governance enforcement that run the private system. The pages here describe them from their source code. They are not a release of that code.

## ▶️ Check it yourself

You need Python 3.11 or newer. Run these from the repository root:

```sh
python3 scripts/check_architecture.py
python3 -m unittest discover -s sample-agent/tools -p 'test_*.py'
python3 -m unittest discover -s scripts -p 'test_*.py'
```

Nothing here installs an agent, starts a service or touches an account.

## 🛰 Related public tools

- [Arcturion Memory](https://github.com/ArcturionTechnologies/arcturion-memory): audit, index, deduplicate and recall document-based agent memory.
- [Arcturion Evals](https://github.com/ArcturionTechnologies/arcturion-evals): synthetic tasks for studying agent behavior over time.

Both are separate projects. Neither is the private Brain or vault.

## 🤝 Follow and contribute

- ⭐ Follow [Arcturion Technologies](https://github.com/ArcturionTechnologies) for the public work. Star or watch this repository to follow changes.
- 🧩 Open an issue with a specific architecture question, a broken link, or a folder or boot convention you would change. Include a small fictional example and the tradeoff.
- 🛠 Contribute improvements to the docs, the template, the pointer generator or the checker, with steps others can reproduce. See [CONTRIBUTING.md](CONTRIBUTING.md).

Use invented data only. Never attach a real memory archive, a production graph or credentials.

## License

[MIT](LICENSE), covering the original content of this repository. Linked projects and third-party material keep their own terms.
