"""Validate the machine-readable public project catalogue."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "data-projects.json"
REQUIRED_FIELDS = {
    "order",
    "slug",
    "title",
    "repository_url",
    "category",
    "status",
    "question",
    "tools",
}
EXPECTED_URL_PREFIX = "https://github.com/kavita355321/"


def load_projects() -> list[dict]:
    """Load projects from the repository catalogue."""
    with CATALOGUE.open(encoding="utf-8") as source:
        payload = json.load(source)
    projects = payload.get("projects")
    if not isinstance(projects, list) or not projects:
        raise ValueError("projects must be a non-empty list")
    return projects


def validate_projects(projects: list[dict]) -> None:
    """Raise ValueError when an entry is incomplete or inconsistent."""
    slugs: set[str] = set()
    urls: set[str] = set()

    for expected_order, project in enumerate(projects, start=1):
        missing = REQUIRED_FIELDS - project.keys()
        if missing:
            raise ValueError(
                f"project {expected_order} is missing: {', '.join(sorted(missing))}"
            )
        if project["order"] != expected_order:
            raise ValueError("project order must be consecutive and start at 1")
        if project["status"] != "complete":
            raise ValueError("only completed public projects belong in this catalogue")
        if not project["repository_url"].startswith(EXPECTED_URL_PREFIX):
            raise ValueError("repository_url must point to the owner's public GitHub profile")
        if not isinstance(project["tools"], list) or not project["tools"]:
            raise ValueError("each project must list at least one tool")
        if project["slug"] in slugs:
            raise ValueError(f"duplicate slug: {project['slug']}")
        if project["repository_url"] in urls:
            raise ValueError(f"duplicate repository URL: {project['repository_url']}")
        slugs.add(project["slug"])
        urls.add(project["repository_url"])


def main() -> None:
    projects = load_projects()
    validate_projects(projects)
    print(f"Portfolio catalogue valid: {len(projects)} completed projects")


if __name__ == "__main__":
    main()
