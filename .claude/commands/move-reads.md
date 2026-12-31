Read docs/cloud/topology.tf and docs/cloud/application.json. Explain which
service can tolerate replication lag. Stop if the evidence is missing.
Open docs/cloud/studio.isotopo.json as the read-only baseline. Show me its
current data paths in plan view using isotopo render --projection top.
Propose moving only the reporting read from Primary to Replica. Preserve
the Insights label, locked positions, and every unrelated connection.
Use docs/cloud/expected.json as the connection contract. Keep the reports
edge on the right of the diagram using a waypoint at wx 392, wy 372.
Save the changed project as mine.isotopo.json in the repository root.
Do not edit any baseline, contract, application configuration or infrastructure.
Run isotopo verify docs/cloud/studio.isotopo.json mine.isotopo.json --expect docs/cloud/expected.json
and stop on failure. If iso_review is available, also pass both complete
project objects and the parsed rule as before, after and expect.
Render mine.isotopo.json with isotopo render --projection top into out/plan
and --projection iso into out/iso. Show both SVG paths and summarize the diff.
Do not commit or deploy.
