# Aster: an Arcturion orchestration workspace

**Open the folder and you should be able to understand the agent’s job. Open its boot manifest and the agent should be able to find its bearings.**

Aster is a fictional coordinator for a constellation of specialists. Its workspace has a place for deciding direction, handing work to the right agent, checking the health of the constellation, maintaining the brand, and keeping the wider system coherent. Those responsibilities give the folders their names.

This example is a structural adaptation of **ARCTURUS’s current working layout**, inspected at the directory level. It includes the operating pages and domain organization that make that workspace recognizable. The identity and document text are newly written examples. Real projects, personal material, memory records, logs, configuration, editor data and legacy backups stay private.

## 🗺️ The complete public workspace

Every folder is expanded below, together with every substantive file and all four relative symbolic links. Only the small `.gitkeep` placeholders used to retain empty folders are hidden from the display. An arrow means “another route to this source.”

```text
sample-agent/
├── 00 🛡 Governance/
│   ├── Example references/
│   │   ├── Arcturion Code.md
│   │   └── Founder_core.md
│   ├── Laws/
│   └── Rules/
├── 000 🤖 Aster/
│   ├── Boot/
│   │   ├── context/
│   │   ├── 🏠 home.md
│   │   ├── Arcturion Code.md → ../../00 🛡 Governance/Example references/Arcturion Code.md
│   │   ├── Duties.md
│   │   ├── Founder_core.md → ../../00 🛡 Governance/Example references/Founder_core.md
│   │   ├── Founder.md
│   │   ├── Interagent Context.md
│   │   ├── Map.md
│   │   ├── Objectives.md
│   │   ├── operating_intelligence.md
│   │   ├── Queue.md
│   │   ├── soul.md
│   │   └── voice.md
│   ├── dashboard/
│   ├── Heartbeats & Automations/
│   ├── Identity/
│   ├── Inbox/
│   │   └── README.md
│   ├── Knowledge/
│   │   ├── Foundations/
│   │   ├── Founder/
│   │   ├── Lessons/
│   │   ├── Methods/
│   │   ├── Patterns/
│   │   ├── Sources/
│   │   ├── Standards/
│   │   ├── CONTEXT_HOME_MAP.md
│   │   └── LINK_MANIFEST.md
│   ├── Memory/
│   │   ├── Decisions/
│   │   ├── People/
│   │   ├── Pointers/
│   │   ├── Preferences/
│   │   └── Sessions/
│   ├── Photo/
│   ├── Skills/
│   │   └── README.md
│   ├── Tools/
│   │   └── README.md
│   └── 09_Linked_Surfaces → ../09_Linked_Surfaces
├── 01 🖥️ Jurisdiction Overview/
├── 02 🎯 Strategy & North Star/
│   ├── Backlog/
│   ├── Projects/
│   │   ├── Active/
│   │   ├── Completed/
│   │   └── Superseded/
│   ├── Reference/
│   ├── Runbooks/
│   └── Systems/
├── 03 🕸️ Orchestration & Dispatch/
│   ├── Backlog/
│   ├── Projects/
│   │   ├── Active/
│   │   ├── Completed/
│   │   └── Superseded/
│   ├── Reference/
│   ├── Runbooks/
│   ├── Systems/
│   └── Tools/
├── 04 ⭐ Constellation Health/
│   ├── Backlog/
│   ├── Projects/
│   │   ├── Active/
│   │   ├── Completed/
│   │   └── Superseded/
│   ├── Reference/
│   ├── Runbooks/
│   └── Systems/
├── 05 🛰️ Arcturion Group & Brand/
│   ├── Backlog/
│   ├── Projects/
│   │   ├── Active/
│   │   ├── Completed/
│   │   └── Superseded/
│   ├── Reference/
│   ├── Runbooks/
│   └── Systems/
├── 06 🧬 Prong Coherence/
│   ├── Backlog/
│   ├── Projects/
│   │   ├── Active/
│   │   ├── Completed/
│   │   └── Superseded/
│   ├── Reference/
│   ├── Runbooks/
│   └── Systems/
├── 07 🚀 Growth & Revenue/
│   ├── Backlog/
│   ├── Projects/
│   │   ├── Active/
│   │   ├── Completed/
│   │   └── Superseded/
│   ├── Reference/
│   ├── Runbooks/
│   └── Systems/
├── 09_Linked_Surfaces/
├── 77 🛠 Back Office/
│   ├── _templates/
│   ├── prompts/
│   └── scripts/
├── 88 📦 Deliverables/
│   ├── Automation-Outputs/
│   ├── Logs/
│   ├── Outbox/
│   ├── Scripts/
│   └── State/
├── 99 🗄️ Archive/
│   ├── Safe_to_delete/
│   └── Sunsetting/
├── tools/
│   ├── render_entrypoints.py
│   └── test_render_entrypoints.py
├── _canonical_home → 000 🤖 Aster
├── AGENTS.md
├── ANTIGRAVITY.md
├── CLAUDE.md
├── entrypoints.json
├── GEMINI.md
├── HERMES.md
└── README.md
```

## 🧭 The floors describe the job

The numbered floors give a person a dependable route through the workspace. They also give the agent explicit places to find context, do work and leave a result.

| Floor | What it is for |
| --- | --- |
| `00 🛡 Governance/` | Local laws, rules and shared conduct references |
| `000 🤖 Aster/` | Identity, orientation, learning, continuity and working guidance |
| `01 🖥️ Jurisdiction Overview/` | A readable front door: what this agent owns and where to look |
| `02 🎯 Strategy & North Star/` | Direction, priorities and the reasoning behind the work |
| `03 🕸️ Orchestration & Dispatch/` | Coordination, specialist handoffs and dispatch tooling |
| `04 ⭐ Constellation Health/` | The condition of the agent network and work that improves it |
| `05 🛰️ Arcturion Group & Brand/` | The organization’s presentation and brand work |
| `06 🧬 Prong Coherence/` | How ATLAS, agent workspaces, shared HQ and runtime fit together |
| `07 🚀 Growth & Revenue/` | Growth work, opportunities and business experiments |
| `09_Linked_Surfaces/` | Navigation to shared resources owned elsewhere |
| `77 🛠 Back Office/` | Templates, prompts and internal scripts |
| `88 📦 Deliverables/` | Outputs and supporting records prepared for a handoff |
| `99 🗄️ Archive/` | Work leaving active use |

These are the responsibilities of an orchestration role. An engineer or researcher would have different domain names. The pattern worth carrying forward is a clear remit for each floor, a recognizable inner workspace, and visible places for active work and its results.

## 🤖 The inner workspace: who, where, what next

### Boot gives the agent its bearings

The entry point is [Boot/🏠 home.md](000%20%F0%9F%A4%96%20Aster/Boot/%F0%9F%8F%A0%20home.md). The operating pages around it answer different questions:

| File or shelf | The question it answers |
| --- | --- |
| `soul.md` | Who is this agent, and what are its role and boundaries? |
| `voice.md` | How should it communicate? |
| `Founder_core.md` and `Founder.md` | Whom does it serve, and what is the working relationship? |
| `Arcturion Code.md` | Where is the shared conduct reference? |
| `Map.md` | Where does the agent’s work belong? |
| `Duties.md` | What responsibilities continue beyond a single task? |
| `Objectives.md` | What outcomes should guide its work? |
| `Queue.md` | What is currently being worked on, and what comes next? |
| `Interagent Context.md` | What information makes a specialist handoff useful? |
| `operating_intelligence.md` | What working guidance is relevant to a reasoning-heavy task? |
| `context/` | Where can selected task context be kept? |

A queue and a session record have different jobs: the queue points forward to active work; a session record preserves enough history to continue. Duties describe an ongoing remit; objectives describe the outcomes being pursued. Giving those ideas separate homes makes the workspace easier to inspect and maintain.

The operating pages are available for navigation and task selection. Their presence in Boot does **not** mean they are all loaded at every start. The documented adaptive design protects the identity kernel and selects the other material when the task calls for it.

### The rest of the core supports the work

| Shelf | Purpose |
| --- | --- |
| `Identity/` | A place for identity-related reference or development; canonical soul and voice remain in Boot |
| `Inbox/` | Incoming requests and information awaiting triage |
| `Skills/` | Instructions for performing a kind of work |
| `Tools/` | Guidance for using particular capabilities |
| `Heartbeats & Automations/` | Descriptions and operating instructions for recurring routines |
| `dashboard/` | A place for a readable working overview |
| `Photo/` | Visual identity material |

These are recognizable locations from the modern source layout. Empty shelves reserve an address; they do not install a dashboard, connect a service or start a schedule.

## 📚 Knowledge and Memory serve different jobs

**Knowledge holds reusable understanding. Memory preserves the history and relationships that give ongoing work its context.** Both persist outside a conversation; neither is the model’s temporary context window.

| 📚 Knowledge | 🗂️ Memory |
| --- | --- |
| Apply reusable understanding to the next task | Continue with an accurate record of what happened |
| Methods, standards, patterns, lessons and references | Decisions, sessions, preferences, people and source pointers |
| “How to review a repository before publication” | “This release was approved with these limits and this evidence” |
| Improve the next piece of work | Preserve the history behind the current one |

### The Knowledge shelves

| Shelf | What belongs here |
| --- | --- |
| `Foundations/` | The concepts and background the agent’s craft rests on |
| `Founder/` | Curated working knowledge about serving the person the agent supports, with appropriate privacy and authority |
| `Lessons/` | Specific learning distilled from experience, including its limits |
| `Methods/` | Repeatable ways to perform a task |
| `Patterns/` | Useful arrangements or approaches that recur across tasks |
| `Sources/` | References and provenance supporting the agent’s understanding |
| `Standards/` | The criteria used to judge the quality of work |

A method can be revised when better evidence arrives. A lesson should preserve the circumstances that limit where it applies. Placement in Knowledge does not make a statement universally true or grant it authority over current instructions.

### The Memory shelves

| Shelf | What belongs here |
| --- | --- |
| `Decisions/` | What was decided, by whom, why, with what scope and supporting evidence |
| `People/` | Relevant relationship context, limited to information appropriate to retain |
| `Pointers/` | Where a source or artifact lives, so the agent can return to the original |
| `Preferences/` | Recorded choices and corrections, including when they apply |
| `Sessions/` | Continuity records: the goal, progress, open work, artifacts and verification |

The same event can contribute to both shelves. In an invented release example, Memory records the approved version and the checks that passed. Knowledge holds a reusable release-review method learned from that work. The method can link back to its evidence without copying the entire session into a second home.

`Knowledge/Founder` and `Memory/Preferences` therefore have different emphases: the first organizes useful understanding; the second preserves specific recorded choices and corrections. Neither replaces a current instruction or permission check.

In the documented private design, the Brain retrieves relevant context and points back to its sources. An agent asks a focused question and reads the material needed for the task; it does not bulk-load Knowledge or Memory at boot. This sample contains empty shelves and does not include that retrieval service.


## 🛠️ Work lives directly on its domain floor

Each domain has `Backlog/`, `Projects/`, `Reference/`, `Runbooks/` and `Systems/` directly beneath it. Projects are divided into `Active/`, `Completed/` and `Superseded/`. The orchestration floor also has a `Tools/` shelf for its domain-specific tooling.

| Shelf | What belongs there |
| --- | --- |
| `Backlog/` | Work to consider or prioritize |
| `Projects/Active/` | Projects being worked on |
| `Projects/Completed/` | Completed project records |
| `Projects/Superseded/` | Projects or approaches replaced by later work |
| `Reference/` | Material supporting that domain |
| `Runbooks/` | Instructions for repeatable operations |
| `Systems/` | Descriptions of the systems the domain relies on or maintains |

This matches the inspected modern domain organization. A person can move from strategy to orchestration and recognize the same working shelves. An agent can move from a goal to an active project or a runbook through named locations.

The domain reference shelf supports a subject; the inner Knowledge shelves organize the agent’s reusable learning. Give a document a clear owning home and link to it where useful, so revisions do not leave competing copies behind.

## 🔄 Follow a piece of work

Imagine a request to prepare a public field guide for a fictional project.

1. **Receive it.** The request enters the working conversation or Inbox. The agent identifies the goal, scope and permissions.
2. **Get oriented.** The manifest establishes the role. The relevant map, duties, objectives and current queue clarify ownership and the next action.
3. **Retrieve context.** The agent asks the Brain for relevant material and follows source pointers. It selects the applicable domain guidance, skills and tools.
4. **Do the work.** A coordination task belongs on the orchestration floor; its project material has a home in `Projects/Active/`. A handoff carries the task, evidence, allowed scope and next action.
5. **Prepare the result.** Work for review goes to Deliverables, with a clear account of what was checked and what remains uncertain.
6. **Preserve continuity.** Memory records the decisions and continuation state. Reusable learning can be distilled into Knowledge. Finished or replaced project records move to the appropriate lifecycle shelf.

That is a working pattern for people and agents to follow. The folders themselves do not automate those moves.

## ⚙️ Back office, deliverables and archive

**Back Office** keeps `_templates/`, `prompts/` and `scripts/` together. These are the reusable materials behind the work.

**Deliverables** provides places for `Automation-Outputs/`, `Logs/`, `Outbox/`, `Scripts/` and `State/`. These are neutral output categories retained for this public adaptation; actual private deliverable and project names are omitted. An Outbox deposit stages a handoff. It does not send anything, establish approval or prove publication.

**Archive** retains `Sunsetting/` and `Safe_to_delete/` as example lifecycle categories. The latter’s name alone grants no permission to delete. These example categories do not reproduce the real workspace’s private archive contents.

## 🔗 One reference, several routes

The four symbolic links keep navigation connected without making duplicate copies:

| Link | Destination inside this sample |
| --- | --- |
| `_canonical_home` | `000 🤖 Aster/` |
| `000 🤖 Aster/09_Linked_Surfaces` | The root `09_Linked_Surfaces/` |
| `000 🤖 Aster/Boot/Founder_core.md` | `00 🛡 Governance/Example references/Founder_core.md` |
| `000 🤖 Aster/Boot/Arcturion Code.md` | `00 🛡 Governance/Example references/Arcturion Code.md` |

The shared-reference text is fictional and all destinations stay inside this example. No real workspace’s absolute link targets were copied.

Knowledge also includes `CONTEXT_HOME_MAP.md` and `LINK_MANIFEST.md`, two navigation-file types observed in the source workspace. Their contents here are newly written, local explanatory notes.

## 🚀 A bounded boot, then the context the task needs

The five root instruction files—`AGENTS.md`, `ANTIGRAVITY.md`, `CLAUDE.md`, `GEMINI.md` and `HERMES.md`—point to the same manifest. Their first lines identify the harness; the remaining bytes match. Which file a particular host reads depends on its configuration.

In the inspected private adaptive design, the protected kernel preserves identity, a shared operating card and a small routing block exactly. Source-defined ceilings allow **10,000 estimated tokens for identity** and **14,000 for the complete kernel**: identity plus a 3,500-token card and a 500-token routing block.

That fits within the 15k boot design target. Task context is selected separately. These figures describe source-defined limits, not a measured live session or a provider tokenizer count; provider system prompts and tool definitions are outside that ceiling.

The public example depicts the design. It supplies no private Brain, controller, automatic context injection, compaction or cross-host enforcement.

## 🧪 Check and adapt it

The entry files are generated from `entrypoints.json` by `tools/render_entrypoints.py`. From `sample-agent/`, check for drift:

```sh
python3 tools/render_entrypoints.py --root . --check
```

After intentionally changing the local manifest, regenerate and review the entry files:

```sh
python3 tools/render_entrypoints.py --root . --write
```

From the repository root, check the structure, local links, relative symbolic links and generated pointers:

```sh
python3 scripts/check_architecture.py
```

When adapting this workspace, name the agent’s actual remit and domain floors, then write its own identity, duties and working guidance. Preserve a clear boundary between prepared work and an authorized external action. Review existing identity, Knowledge and Memory separately before sharing them.

This is a complete public example of one modern orchestration layout. It is not an export of a private agent or a claim that every specialist uses identical folders.
