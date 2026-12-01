import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPTS_DIRECTORY = Path(__file__).resolve().parent
REPOSITORY_ROOT = SCRIPTS_DIRECTORY.parent
COMMITTED_GRAPH_FILES = ("connections/graph/nodes.csv", "connections/graph/edges.csv")
AUDIT_STEP = "audit_graph.py"
BUILD_STEPS = (
    "build_matrix.py",
    "compact_matrix.py",
    "relevance_matrix.py",
    "build_report.py",
    "export_findings.py",
    "build_graph.py",
    AUDIT_STEP,
    "build_graph_stats.py",
    "build_graph_map.py",
    "build_process_map.py",
    "build_tea_compass.py",
    "build_aroma_wheel.py",
)


def copy_committed_graph(snapshot_directory):
    """Copy the evidence graph of the last commit into a directory.

    Args:
        snapshot_directory: directory that receives the committed graph files.

    Returns:
        True when every graph file was read from the last commit.
    """
    for relative_path in COMMITTED_GRAPH_FILES:
        try:
            committed_file = subprocess.run(["git", "show", f"HEAD:{relative_path}"],
                                            cwd=REPOSITORY_ROOT, capture_output=True)
        except OSError:
            return False
        if committed_file.returncode != 0:
            return False
        (Path(snapshot_directory) / Path(relative_path).name).write_bytes(committed_file.stdout)
    return True


def run_step(script_name, arguments):
    """Run one build script and stop the rebuild when it fails.

    Args:
        script_name: file name of the script in the scripts directory.
        arguments: extra command-line arguments for the script.

    Raises:
        SystemExit: when the script exits with an error.
    """
    print(f"== {script_name}", flush=True)
    completed_step = subprocess.run([sys.executable, str(SCRIPTS_DIRECTORY / script_name), *arguments],
                                    cwd=REPOSITORY_ROOT)
    if completed_step.returncode != 0:
        sys.exit(completed_step.returncode)


def main():
    """Run every build step in order and audit the graph against the last commit."""
    with tempfile.TemporaryDirectory() as snapshot_directory:
        audit_arguments = [snapshot_directory] if copy_committed_graph(snapshot_directory) else []
        for script_name in BUILD_STEPS:
            run_step(script_name, audit_arguments if script_name == AUDIT_STEP else [])


if __name__ == "__main__":
    main()
