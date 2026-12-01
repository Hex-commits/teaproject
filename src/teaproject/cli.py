import argparse


def parser():
    """Return the argument parser of the tea command.

    Returns:
        The configured parser.
    """
    root = argparse.ArgumentParser(prog="tea")
    commands = root.add_subparsers(dest="command", required=True)
    commands.add_parser("build")
    serve = commands.add_parser("serve")
    serve.add_argument("--port", type=int, default=8000)
    commands.add_parser("resolve").add_argument("term")
    commands.add_parser("scan")
    queries = commands.add_parser("query").add_subparsers(dest="query", required=True)
    queries.add_parser("node").add_argument("node")
    evidence = queries.add_parser("evidence")
    evidence.add_argument("source")
    evidence.add_argument("target")
    queries.add_parser("contradictions")
    paths = queries.add_parser("paths")
    paths.add_argument("source")
    paths.add_argument("target")
    paths.add_argument("max_hops", nargs="?", type=int, default=3)
    queries.add_parser("document").add_argument("key")
    queries.add_parser("stats")
    engines = commands.add_parser("search").add_subparsers(dest="engine", required=True)
    engines.add_parser("epmc").add_argument("log")
    engines.add_parser("openalex").add_argument("log")
    scholar_search = engines.add_parser("scholar")
    scholar_search.add_argument("out")
    scholar_search.add_argument("queries", nargs="+")
    commands.add_parser("licence")
    commands.add_parser("cite")
    commands.add_parser("jats").add_argument("paper")
    return root


def run_query(arguments):
    """Answer one question about the evidence graph.

    Args:
        arguments: the parsed command line.
    """
    from teaproject.graph import query

    graph = query.load()
    if arguments.query == "node":
        query.cmd_node(graph, arguments.node)
    elif arguments.query == "evidence":
        query.cmd_evidence(graph, arguments.source, arguments.target)
    elif arguments.query == "contradictions":
        query.cmd_contradictions(graph)
    elif arguments.query == "paths":
        query.cmd_paths(graph, arguments.source, arguments.target, arguments.max_hops)
    elif arguments.query == "document":
        query.cmd_document(graph, arguments.key)
    else:
        query.cmd_stats(graph)


def run_search(arguments):
    """Search one literature database for the queries on stdin or the command line.

    Args:
        arguments: the parsed command line.
    """
    if arguments.engine == "epmc":
        from teaproject.sources import epmc

        epmc.main(arguments.log)
    elif arguments.engine == "openalex":
        from teaproject.sources import openalex

        openalex.main(arguments.log)
    else:
        from teaproject.sources import scholar

        scholar.main(arguments.out, arguments.queries)


def main():
    """Run the tea command."""
    arguments = parser().parse_args()
    if arguments.command == "build":
        from teaproject.build import build

        build()
    elif arguments.command == "serve":
        from teaproject.site import serve

        serve(arguments.port)
    elif arguments.command == "resolve":
        from teaproject.matrix import detailed

        detailed.resolve(arguments.term)
    elif arguments.command == "scan":
        from teaproject.matrix import compact

        compact.print_scan()
    elif arguments.command == "query":
        run_query(arguments)
    elif arguments.command == "search":
        run_search(arguments)
    elif arguments.command == "licence":
        from teaproject.sources import licence

        licence.main()
    elif arguments.command == "cite":
        from teaproject.sources import crossref

        crossref.main()
    else:
        from teaproject.sources import jats

        jats.main(arguments.paper)
