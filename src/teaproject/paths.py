from pathlib import Path


def find_root():
    """Return the project root, the nearest folder at or above the working directory that holds connections/ and sources/.

    Returns:
        The project root folder.

    Raises:
        SystemExit: when no project root is found.
    """
    for folder in (Path.cwd(), *Path.cwd().parents, Path(__file__).resolve().parents[2]):
        if (folder / "connections").is_dir() and (folder / "sources").is_dir():
            return folder
    raise SystemExit("run tea inside the tea project folder")


ROOT = find_root()
CONNECTIONS = ROOT / "connections"
MATRIX = CONNECTIONS / "matrix"
GRAPH = CONNECTIONS / "graph"
PROCESS = CONNECTIONS / "process"
COMPASS = CONNECTIONS / "compass"
FINDINGS = CONNECTIONS / "findings.csv"
INDEX = ROOT / "sources" / "index.md"
SITE = ROOT / "site"
TEMPLATES = Path(__file__).resolve().parent / "templates"
