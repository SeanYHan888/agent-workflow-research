"""Offline checks for the shareable course. Run at the repository root after staging pin changes."""
import re
import subprocess
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def headings(file):
    for title in re.findall(r"^#+ (.+)$", file.read_text(), re.M):
        title = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", title)
        yield re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


errors = []
index = Path("materials/online-resources.md")
readings = defaultdict(set)
modules = Path(".gitmodules").read_text()
roots = {url.removesuffix(".git") for url in re.findall(r"url = (.*)", modules)}

pages = [Path(name) for name in git("ls-files", "*.md").splitlines()
         if not name.startswith("materials/provenance/")]
links = 0
for page in pages:
    for number, line in enumerate(page.read_text().splitlines(), 1):
        for href in re.findall(r"\]\((<[^>]+>|[^)]+)\)", line):
            url = href.strip("<>")
            if url.startswith(("https:", "http:")):
                if (page.parts[0] in {"course", "teaching", "materials", "ROADMAP.md"}
                        and page not in {index, Path("materials/versions.md")} and url not in roots):
                    readings[url].add(page.resolve())
                continue
            links += 1
            path, _, anchor = unquote(url).partition("#")
            target = page.parent / path if path else page
            if not target.exists():
                errors.append(f"{page}:{number} missing {href}")
            elif anchor and target.suffix == ".md" and anchor not in headings(target):
                errors.append(f"{page}:{number} unknown heading {href}")

# Only the main teaching pages contribute to the online index.
indexed = {}
for line in index.read_text().splitlines():
    match = re.match(r"^\| .*?\]\((https?://[^)]+)\) \|", line)
    if match:
        paths = re.findall(r"\]\(([^)]+\.md)\)", line[match.end():])
        indexed[match[1]] = {(index.parent / path).resolve() for path in paths}
for url in sorted(readings.keys() | indexed.keys()):
    if readings.get(url) != indexed.get(url):
        errors.append(f"Stale or missing resource mapping for {url}")
if not index.read_text().startswith(f"# Online resources\n\n{len(readings)} external readings"):
    errors.append("Update the online reading count")

pins = {path: sha for sha, path in re.findall(
    r"^160000 (\w+) 0\t(.+)$", git("ls-files", "-s"), re.M
)}
catalog = Path("materials/README.md").read_text()
listed = dict(re.findall(r"^\| \[?`([^`]+)`[^|]*\|[^|]*\| `([0-9a-f]{12})`", catalog, re.M))
expected = {path.removeprefix("materials/sources/"): sha[:12] for path, sha in pins.items()}
for name in sorted(expected.keys() | listed.keys()):
    if listed.get(name) != expected.get(name):
        errors.append(f"{name} catalog and Git index disagree")
for path, sha in pins.items():
    if (Path(path) / ".git").exists() and git("-C", path, "rev-parse", "HEAD") != sha:
        errors.append(f"{path} checkout differs from staged pin")

workload = Path("course/WORKLOAD.md").read_text()
rows = re.findall(r"^\| M(\d+) \| (\d+)(?:–(\d+))? \|", workload, re.M)
ids = sorted(int(number) for number, _, _ in rows)
if ids != list(range(1, 21)):
    errors.append("Expected one workload row for each milestone M1–M20")
for name in ("course/modules/README.md", "ROADMAP.md", "course/projects/agentic-linux-distribution/README.md"):
    found = set(map(int, re.findall(r"\bM(\d+)\b", Path(name).read_text())))
    if found != set(ids):
        errors.append(f"{name} milestone IDs differ from workload")
low = sum(int(a) for _, a, _ in rows)
high = sum(int(b or a) for _, a, b in rows)
if f"| **Total** | **{low}–{high}**" not in workload or f"{low}–{high} directed hours" not in Path("README.md").read_text():
    errors.append("Workload total differs from rows or README")

print(f"{len(pages)} pages, {links} local links, {len(readings)} readings, {len(pins)} pins, {len(ids)} milestones, {low}–{high} hours")
if errors:
    raise SystemExit("\n".join(errors))
