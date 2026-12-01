import subprocess
import tempfile
from functools import partial
from pathlib import Path

from teaproject import findings, site
from teaproject.graph import audit
from teaproject.graph import build as graph
from teaproject.matrix import compact, detailed, relevance
from teaproject.pages import aroma_wheel, compass, evidence_map, process_map, report, stats
from teaproject.paths import ROOT, SITE

COMMITTED_GRAPH_FILES = ("connections/graph/nodes.csv", "connections/graph/edges.csv")


def copy_committed_graph(snapshot_directory):
    """Copy the evidence graph of the last commit into a directory.

    Args:
        snapshot_directory: directory that receives the committed graph files.

    Returns:
        True when every graph file was read from the last commit.
    """
    for relative_path in COMMITTED_GRAPH_FILES:
        try:
            committed_file = subprocess.run(["git", "show", f"HEAD:{relative_path}"], cwd=ROOT, capture_output=True)
        except OSError:
            return False
        if committed_file.returncode != 0:
            return False
        (Path(snapshot_directory) / Path(relative_path).name).write_bytes(committed_file.stdout)
    return True


def build():
    """Rebuild every data product and page, auditing the graph against the last commit."""
    SITE.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as snapshot_directory:
        before_dir = snapshot_directory if copy_committed_graph(snapshot_directory) else None
        steps = (
            ("matrix", detailed.main),
            ("compact matrix", compact.main),
            ("relevance matrix", relevance.main),
            ("report", report.main),
            ("findings", findings.main),
            ("graph", graph.main),
            ("audit", partial(audit.main, before_dir)),
            ("statistics", stats.main),
            ("evidence map", evidence_map.main),
            ("process map", process_map.main),
            ("tea compass", compass.main),
            ("aroma wheel", aroma_wheel.main),
            ("site index", site.write_index),
        )
        for name, step in steps:
            print(f"== {name}", flush=True)
            step()
