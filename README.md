# Editable architecture diagrams with Claude Code

Can the reporting service read from a replica without moving any other connection? Start with a teammate’s Studio save. Ask Claude Code to change one route, then check the result in Git with [iso-topology](https://github.com/NexusFox88/iso-topology).

[Open the interactive example](https://nexusfox88.github.io/claude-code-architecture-diagrams/) · [Download all projects](https://github.com/NexusFox88/claude-code-architecture-diagrams/archive/refs/heads/main.zip) · [Watch the Studio handoff](https://iso-topology.beauty/guides/claude-code-architecture-diagram#continue-from-a-saved-cloud-diagram)

| Inspect the ports | Explain the change |
| --- | --- |
| ![Plan showing Insights reading from Replica](docs/cloud/proposed-top.svg) | ![The same project with the new route in lime](docs/cloud/proposed-iso.svg) |

## Try it in Claude Code

Use Node 22 and a signed-in Claude Code client. Review the [project command](.claude/commands/move-reads.md) and [MCP configuration](.mcp.json) before trusting the checkout.

```sh
git clone https://github.com/NexusFox88/claude-code-architecture-diagrams.git
cd claude-code-architecture-diagrams
npm install -g @nexusfox88/iso-topology@0.31.1
isotopo --version
claude
```

The project MCP entry starts the local `isotopo-mcp` executable. Approve it if you want tool calls and check `/mcp`. The CLI also works on its own. In Claude Code run:

```text
/move-reads
```

The [application](docs/cloud/application.json) tolerates lag on reports only. The [inventory](docs/cloud/topology.tf) identifies a writer and a replica. Both are fixtures, so there is no cloud account or deployment. The command asks for a diagram proposal in `mine.isotopo.json`. Review it in another terminal:

```sh
isotopo verify docs/cloud/studio.isotopo.json mine.isotopo.json --expect docs/cloud/expected.json
isotopo studio mine.isotopo.json
```

Look for one removed edge, one added edge, four unchanged routes and zero moved nodes. If you change the drawing in Studio, save and repeat verification. Keep the original project in Git for the next session. The check covers the diagram only.

## Reproduce the change without a model

With Python 3.10+ and the npm package above, run:

```sh
python3 check.py
isotopo review docs/cloud/studio.isotopo.json docs/cloud/proposed.isotopo.json
python3 -m http.server 8000 --directory docs
```

Open http://localhost:8000. The test replays the edit through local MCP, rejects a write to the replica and a cable connected to the wrong device, runs three SQLite queries and compares all 14 SVGs with fresh renders. This deterministic replay does not require Claude credentials. To refresh intentionally changed drawings use `python3 check.py --write` and inspect the diff.

## More examples

Read the side-by-side diagrams without running JavaScript:
[Claude Code](https://nexusfox88.github.io/claude-code-architecture-diagrams/cloud/) · [Cable C17](https://nexusfox88.github.io/claude-code-architecture-diagrams/office/) · [AWS](https://nexusfox88.github.io/claude-code-architecture-diagrams/aws/) · [SQL agent](https://nexusfox88.github.io/claude-code-architecture-diagrams/sql/)

| Question | Try it | Editable source |
| --- | --- | --- |
| Which switch port changed on cable C17? | [Compare both projections](https://nexusfox88.github.io/claude-code-architecture-diagrams/#office) | [Before](docs/office/before.isotopo.json) · [After](docs/office/office-network.isotopo.json) |
| Does an AWS write stay in the same zone? | [Trace API B](https://nexusfox88.github.io/claude-code-architecture-diagrams/#aws) | [Two-zone project](docs/aws/aws-dual-az.isotopo.json) |
| Why did a SQL agent count an order twice? | [Compare $90, $30 and $60](https://nexusfox88.github.io/claude-code-architecture-diagrams/#sql) | [SQL agent](docs/sql/langchain-sql-agent.isotopo.json) |

The SQL example replays recorded SQLite results. No live model or cloud service runs in the browser. Open any downloaded project with `isotopo studio <file>`.

Examples adapted from the [iso-topology project](https://github.com/NexusFox88/iso-topology). [Apache 2.0](LICENSE). Vendor marks belong to their respective owners.
