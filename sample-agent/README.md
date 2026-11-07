# Example agent workspace

This is a fictional, self-contained architecture example. It contains no real agent identity or personal memory. It does not install or execute a controller, connect services, enforce governance, or change host settings.

The common structure is `00` governance, a `000` inner workspace, `01` overview, domain floors, `09_Linked_Surfaces`, `77` back office, `88` deliverables, and `99` archive. The inner workspace includes Boot, Inbox, Knowledge, Memory, Skills, Tools, Heartbeats & Automations, and Photo. Knowledge and Memory shelves show names only. Domain names and counts vary by specialist; folders such as `Identity`, `Crew`, `dashboard`, `domains`, or `logs` are optional extensions, not universal requirements.

The relative links resolve only inside this example. Shared-reference files are fictional placeholders, not copies of live private documents. See the [boot manifest](000%20%F0%9F%A4%96%20Agent%20Name/Boot/%F0%9F%8F%A0%20home.md) for the depicted adaptive design and action boundary.

The five root entry files are generated from `entrypoints.json` by `tools/render_entrypoints.py`; their first lines name the harness and their remaining bytes match. From this directory:

```sh
python3 tools/render_entrypoints.py --root . --check
python3 tools/render_entrypoints.py --root . --write
```

The example renderer is scoped to this fixture and is not the live fleet generator. It cannot register an agent or activate a host. Review generated changes before using them. Nothing here establishes a license or redistribution terms for other source material.
