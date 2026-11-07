# ATLAS: a place for the work

A useful assistant needs somewhere work can live after a conversation ends. ATLAS is the document workspace in this architecture: a navigable home for notes, references, projects, and the materials people and agents use.

It is organized into numbered subject areas, with ordinary folders and readable documents. The structure gives a document a home; links and indexes help a reader move between related work. The Brain can index selected sources across the wider system, but an index entry is a pointer back to material—not a replacement for reading the source.

## A selective view

This deliberately shows only a few business and shared-system categories. It is **not** the complete vault, a template to copy, or a listing of individual documents.

```text
ATLAS/
├── 07. 💼 Business HQ/
├── 13. 📲 Content HQ/
├── 15. 🧬 Universe & Agentic HQ/
└── 16. 🔌 Systems HQ/
```

In practice, a shelf can contain project folders, reference material, and navigation notes. The details vary by area. A document belongs where people can find and maintain it; its path alone does not determine who may read or change it. Personal areas and their contents are omitted from this view.

### How the pieces relate

ATLAS is the document workspace, while the shared HQ holds shared governance, skills and project coordination. An agent's own workspace holds its domain work and materials prepared for review. These are related locations with different responsibilities; a project does not need to be duplicated in each one.

The following is a **generic illustration of an agent workspace**, not a listing of ATLAS or a real agent's files. The included [sample agent](../sample-agent/README.md) uses this kind of navigation:

```text
Example agent workspace/
├── Governance/       # local rules and references
├── Agent core/       # boot, knowledge, memory, skills and tools
├── Domain areas/     # work organized by responsibility
├── Back Office/      # internal operations
└── Deliverables/     # work prepared for review
```

For a document project, the agent can work in its domain area and prepare an output in Deliverables. Important materials can be filed in the appropriate ATLAS area under the applicable permissions. Shared guidance belongs in the shared HQ when it is meant to serve the wider system. The [system map](system-map.md) shows how these locations relate; it does not imply automatic synchronization.

```mermaid
flowchart LR
    A[Documents and project materials] --> B[Subject-area folders]
    B --> C[Indexes and links]
    B -. selected sources .-> D[Brain index]
    D --> E[Context with source pointers]
    E --> F[Person or agent checks the source]
```

## Care before automation

ATLAS includes private material. The public tree omits personal areas and individual filenames, and the architecture does not require publishing a vault to demonstrate the idea. The local workspace has an additive-only structural rule; this page describes that rule without claiming that every possible tool enforces it.

Documents can change, links can go stale, and an assistant can retrieve an incomplete or wrong passage. For consequential work, check the original document and its current context. A folder, an index, or a generated summary is not itself proof.

## Explore and contribute

For a smaller public example of maintaining a document-based memory, see [Arcturion Memory](https://github.com/ArcturionTechnologies/arcturion-memory): it offers audit, index, deduplication and recall tools. It is a separate project, not the ATLAS vault. Its repository has setup instructions and synthetic examples; issues and documentation improvements are welcome there.
