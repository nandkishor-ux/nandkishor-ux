"""Render a public-only project activity card; no contribution claims."""
import argparse
import json
from pathlib import Path
from urllib.request import Request, urlopen
from xml.sax.saxutils import escape

PROJECTS = [
    ("NeuroRoute-Self-Optimizing-AI-Inference-Architecture", "NeuroRoute", "Adaptive inference"),
    ("legal-Document-Assistant", "Legal Document Assistant", "Corrective RAG"),
    ("AI-powered-network-security-forecast-system", "NetGuard AI", "Security forecasting"),
    ("AI-Based-Predictive-Personnel-Stress-and-Welfare-Monitoring-System", "Personnel Welfare", "Explainable ML"),
    ("smart-email-reply", "Smart Email Reply", "NLP pipeline"),
    ("nandkishor_protfolio", "Developer Portfolio", "React / Three.js"),
]
ROOT = Path(__file__).resolve().parents[1]

def fetch_public():
    records = []
    for slug, _, _ in PROJECTS:
        request = Request(
            f"https://api.github.com/repos/nandkishor-ux/{slug}",
            headers={"Accept": "application/vnd.github+json", "User-Agent": "nandkishor-ux-profile-card"},
        )
        with urlopen(request, timeout=20) as response:
            repo = json.load(response)
        if repo.get("private") is not False:
            raise ValueError(f"Cannot publish data for {slug}")
        records.append({
            "name": slug, "private": False,
            "stars": repo["stargazers_count"], "forks": repo["forks_count"],
            "pushed_at": repo["pushed_at"], "language": repo.get("language"),
        })
    return records

def render(records):
    by_slug = {row["name"]: row for row in records if row.get("private") is False}
    selected = [by_slug[slug] for slug, _, _ in PROJECTS]
    stars = sum(int(r["stars"]) for r in selected)
    forks = sum(int(r["forks"]) for r in selected)
    rows = []
    for index, (slug, label, focus) in enumerate(PROJECTS):
        row = by_slug[slug]
        x = 34 + (index % 2) * 534
        y = 96 + (index // 2) * 110
        date = escape(row["pushed_at"][:10])
        language = escape(row.get("language") or "Not classified")
        rows.append(f'''<g transform="translate({x} {y})">
  <rect width="518" height="96" rx="12" fill="#10263b" stroke="#3b5b75"/>
  <circle cx="17" cy="19" r="4" fill="#71f4d1"><animate attributeName="opacity" values="1;.45;1" dur="3s" begin="{index*.27}s" repeatCount="indefinite"/></circle>
  <text x="29" y="25" fill="#eef9ff" font-family="Arial,sans-serif" font-weight="bold" font-size="19">{escape(label)}</text>
  <text x="17" y="47" fill="#afc2d8" font-size="13">{escape(focus)} / {language}</text>
  <text x="17" y="76" fill="#71f4d1" font-size="11">LAST PUSH  {date}</text>
  <text x="502" y="76" text-anchor="end" fill="#c2baff" font-size="12">★ {int(row["stars"])}  ·  forks {int(row["forks"])}</text>
</g>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="453" viewBox="0 0 1120 453" role="img" aria-labelledby="title description">
<title id="title">Selected public projects — repository snapshot</title>
<desc id="description">Actual GitHub public repository metadata: {len(selected)} selected repositories, {stars} stars and {forks} forks. Each card shows the project, main language and latest repository push date.</desc>
<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#071520"/><stop offset="1" stop-color="#121936"/></linearGradient><pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" stroke="#c1dafa" stroke-opacity=".07" fill="none"/></pattern></defs>
<rect x="1" y="1" width="1118" height="451" rx="24" fill="url(#bg)" stroke="#355266"/><rect x="1" y="1" width="1118" height="451" rx="24" fill="url(#grid)"/>
<g font-family="ui-monospace,Consolas,monospace"><text x="34" y="43" font-size="17" fill="#a6ffe6" letter-spacing="1.5">SELECTED PROJECTS / PUBLIC GITHUB SNAPSHOT</text><text x="1086" y="43" font-size="13" fill="#c2baff" text-anchor="end">{len(selected)} REPOS · {stars} STARS · {forks} FORKS</text><text x="34" y="69" font-size="12" fill="#a6bacd">Real repository metadata. Refreshed weekly when changed.</text>
{chr(10).join(rows)}
<text x="34" y="438" fill="#a6bacd" font-size="11">PUSH DATES ARE REPOSITORY ACTIVITY, NOT PERSONAL COMMIT OR CONTRIBUTION COUNTS.</text></g></svg>
'''

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, help="Use verified public metadata JSON instead of making requests")
    args = parser.parse_args()
    records = json.loads(args.snapshot.read_text()) if args.snapshot else fetch_public()
    output = ROOT / "assets" / "project-pulse.svg"
    output.parent.mkdir(exist_ok=True)
    output.write_text(render(records), encoding="utf-8")

if __name__ == "__main__":
    main()
