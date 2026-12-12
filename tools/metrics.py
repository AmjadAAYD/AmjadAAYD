"""Update only the linked Voltgeist figures. On any API error the prior graphic stays in place."""
from pathlib import Path
import json
import subprocess


def read(path):
    return json.loads(subprocess.check_output(
        ["gh", "api", "repositories/1329215309" + path], encoding="utf-8"
    ))


def totals():
    project = read("")
    if project["id"] != 1329215309:
        raise ValueError("Unexpected project")
    assets = {}
    for page in range(1, 101):
        batch = read(f"/releases?per_page=100&page={page}")
        if not isinstance(batch, list):
            raise ValueError("Expected a release list")
        for release in batch:
            if release["draft"] or not release["published_at"]:
                continue
            for item in release["assets"]:
                if item["state"] == "uploaded":
                    assets[item["id"]] = item["download_count"]
        if len(batch) < 100:
            break
    else:
        raise ValueError("Incomplete release list")
    if not assets:
        raise ValueError("Missing releases")
    return [sum(assets.values()), project["stargazers_count"], project["forks_count"]]


def update():
    numbers = totals()
    if not all(isinstance(n, int) and n >= 0 for n in numbers):
        raise ValueError("Invalid metric")
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="175" viewBox="0 0 1200 175" role="img"><title>Voltgeist on GitHub</title><rect width="1200" height="175" fill="#0a081b"/>']
    for x, count, label in zip([60, 550, 928], numbers, ["File downloads", "Stars", "Forks"]):
        svg.append(f'<text font-family="Arial, sans-serif" font-weight="bold" fill="#fff7e6" x="{x}" y="85" font-size="67">{count:,}</text><text font-family="Arial, sans-serif" fill="#ffc58a" x="{x}" y="134" font-size="31">{label}</text>')
    svg.append("</svg>")
    dest = Path(__file__).resolve().parents[1] / "assets/folio/metrics.svg"
    dest.write_text("".join(svg)+"\n", encoding="utf-8")


if __name__ == "__main__":
    update()
