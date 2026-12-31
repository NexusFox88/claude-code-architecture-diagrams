"""Render stable, readable case pages for browsers and documentation clients."""
from html import escape
from pathlib import Path
from string import Template

HERE = Path(__file__).resolve().parent
BASE = 'https://nexusfox88.github.io/claude-code-architecture-diagrams/'
REPO = 'https://github.com/NexusFox88/claude-code-architecture-diagrams'
CASES = {
    'cloud': (
        'Claude Code: move reporting reads to an RDS replica',
        'Orders must write to the primary. Insights can tolerate stale data. A Studio save records both its new name and its locked position.',
        'Moving the read replaces one edge. Four other routes and all five positions stay fixed. Run /move-reads in the checkout to try your own proposal.',
        'proposed', 'Insights connects to Replica while Orders still writes to Primary',
        'studio.isotopo.json', 'Download the Studio baseline', 'guides/claude-code-architecture-diagram'),
    'office': (
        'Network topology: trace cable C17 across two views',
        'Build 02 moves from Access A to Access B. The ticket keeps both rack uplinks intact and assumes the new jack is on the same VLAN.',
        'In plan view, follow the orange link from Access B to Build 02. In the isometric view, find the host between the two racks. The other eight routes stay fixed.',
        'office-network', 'Cable C17 ends at Build 02 from Access B',
        'before.isotopo.json', 'Download the previous network', 'solutions/office-network'),
    'aws': (
        'AWS topology: trace an RDS write across two zones',
        'Web B and API B run in the same zone as the standby. Follow the solid line leaving API B to see where a write actually lands.',
        'Both API instances send writes to the primary in Zone A. The dashed path back to Zone B is synchronous replication. This deployment has no readable standby.',
        'aws-dual-az', 'Two application tiers write to one RDS primary across the zone boundary',
        'aws-dual-az-top.svg', 'Open the plan SVG', 'guides/agent-isometric-cloud-architecture'),
    'sql': (
        'LangChain SQL agent architecture: the double-counted order',
        'Orders 41 and 42 cost $30 each. Order 41 has two tea lines and order 42 has one. The question asks for the full value of orders containing tea.',
        'The join returns $90. Deduplicating prices returns $30. EXISTS returns $60 by counting each order once. The SQLite replay checks these results without calling a model.',
        'langchain-sql-agent', 'The SQL agent checks the draft before execution, but valid SQL can still produce the wrong total',
        '../queries.json', 'Inspect the three queries', 'examples/langchain-sql-agent'),
}

PAGE = Template("""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>$title · iso-topology</title>
<meta name="description" content="$summary">
<link rel="canonical" href="$url">
<link rel="stylesheet" href="../style.css">
<header><a href="../">All examples</a><a href="$repo">Run locally ↗</a></header>
<main class="case">
<h1>$title</h1>
<p>$summary</p>
<a id="download" href="../#$slug">Explore both views →</a>
<a href="$file.isotopo.json" download>Download project ↓</a>
<div class="pair">
<figure><a href="$file-top.svg"><img alt="Plan. $alt" src="$file-top.svg"></a><figcaption>Plan</figcaption></figure>
<figure><a href="$file-iso.svg"><img alt="Isometric. $alt" src="$file-iso.svg"></a><figcaption>Isometric</figcaption></figure>
</div>
<p>$answer</p>
<a href="$extra">$action ↗</a> · <a href="https://iso-topology.beauty/$guide">Full walkthrough ↗</a>
</main></html>
""")


def render(write=False):
    for slug, (title, summary, answer, file, alt, extra, action, guide) in CASES.items():
        folder = HERE / 'docs' / slug
        for name in (file + '-iso.svg', file + '-top.svg', file + '.isotopo.json', extra):
            if not (folder / name).is_file():
                raise FileNotFoundError(name)
        html = PAGE.substitute(title=escape(title), summary=escape(summary), url=BASE + slug + '/',
                               repo=REPO, slug=slug, file=file, alt=escape(alt), answer=escape(answer),
                               extra=extra, action=action, guide=guide)
        page = folder / 'index.html'
        if write:
            page.write_text(html, encoding='utf-8')
        elif page.read_text(encoding='utf-8') != html:
            raise ValueError(f'Rebuild {slug} with python3 cases.py')


if __name__ == '__main__':
    render(write=True)
