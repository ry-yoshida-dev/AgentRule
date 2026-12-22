"""Build the catalog of ry-yoshida-dev tools from GitHub descriptions and topics."""

import json
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

OWNER: str = "ry-yoshida-dev"

# Category topics, in the order the catalog lists them, and their headings.
CATEGORIES: dict[str, str] = {
    "image": "Image",
    "video": "Video",
    "audio": "Audio",
    "vision-model": "Vision models",
    "machine-learning": "Machine learning",
    "statistics": "Statistics",
    "signal-processing": "Signal and time series",
    "optimization": "Assignment, transport, and distance",
    "geometry": "Geometry and 3D",
    "geospatial": "Geospatial",
    "annotation-format": "Annotation formats",
    "data-io": "Files and storage",
    "config": "Configuration",
    "report": "Reports and plots",
    "web-app": "Web applications",
    "utility": "General utilities",
}


@dataclass(frozen=True)
class Repository:
    """A public repository listed in the catalog.

    Parameters
    ----------
    name : str
        Repository name.
    description : str
        One-line description set on GitHub.
    topics : frozenset[str]
        Topics set on GitHub.
    """

    name: str
    description: str
    topics: frozenset[str]

    @property
    def category(self) -> str | None:
        """The first category topic of the repository, in catalog order."""
        return next((topic for topic in CATEGORIES if topic in self.topics), None)

    @property
    def row(self) -> str:
        """The catalog table row of the repository."""
        link: str = f"[{self.name}](https://github.com/{OWNER}/{self.name})"
        description: str = self.description.replace("|", "\\|")
        return f"| {link} | {description} |"


def fetch_repositories() -> list[Repository]:
    """Fetch the public repositories of the owner that are neither forks nor archived.

    Returns
    -------
    list[Repository]
        Repositories sorted by name.
    """
    output: str = subprocess.run(
        [
            "gh",
            "repo",
            "list",
            OWNER,
            "--limit",
            "1000",
            "--visibility",
            "public",
            "--source",
            "--no-archived",
            "--json",
            "name,description,repositoryTopics",
        ],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    entries: list[dict[str, str | list[dict[str, str]] | None]] = json.loads(output)
    repositories: list[Repository] = []
    for entry in entries:
        name: str | list[dict[str, str]] | None = entry["name"]
        description: str | list[dict[str, str]] | None = entry["description"]
        topics: str | list[dict[str, str]] | None = entry["repositoryTopics"]
        if not isinstance(name, str):
            raise TypeError(f"Unexpected repository name: {name!r}")
        topic_names: frozenset[str] = (
            frozenset(topic["name"] for topic in topics)
            if isinstance(topics, list)
            else frozenset()
        )
        repositories.append(
            Repository(
                name=name,
                description=description if isinstance(description, str) else "",
                topics=topic_names,
            )
        )
    return sorted(repositories, key=lambda repository: repository.name.lower())


def render(repositories: list[Repository]) -> str:
    """Render the catalog as Markdown.

    Parameters
    ----------
    repositories : list[Repository]
        Repositories to list. Those without a category topic are left out.

    Returns
    -------
    str
        The catalog document.
    """
    lines: list[str] = [
        "# Catalog",
        "",
        "## Overview",
        "",
        f"Tools published under [{OWNER}](https://github.com/{OWNER}), grouped by"
        + " category topic. [catalog.yml](../.github/workflows/catalog.yml) generates"
        + " this file daily from the description and topics of each repository; change"
        + " those on GitHub, not this file.",
        "",
        "Give each repository exactly one of these category topics:",
        "",
    ]
    lines += [f"- `{topic}`: {heading}" for topic, heading in CATEGORIES.items()]
    for topic, heading in CATEGORIES.items():
        members: list[Repository] = [
            repository for repository in repositories if repository.category == topic
        ]
        if not members:
            continue
        lines += ["", f"## {heading}", "", "| Repository | Description |", "|---|---|"]
        lines += [repository.row for repository in members]
    return "\n".join(lines) + "\n"


def main() -> None:
    """Write the catalog to the path given as the only argument."""
    if len(sys.argv) != 2:
        raise SystemExit("usage: build_catalog.py <output path>")
    Path(sys.argv[1]).write_text(render(fetch_repositories()), encoding="utf-8")


if __name__ == "__main__":
    main()
