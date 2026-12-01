import html
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from teaproject.pages import PAGES, TITLES
from teaproject.paths import SITE, TEMPLATES


def write_index():
    """Write the start page of the site with a link to every page."""
    items = "\n".join(f'    <li><a href="{PAGES[page]}">{html.escape(title)}</a></li>' for page, title in TITLES.items())
    page = (TEMPLATES / "index.html").read_text(encoding="utf-8").replace("{{pages}}", items)
    SITE.mkdir(exist_ok=True)
    (SITE / "index.html").write_text(page, encoding="utf-8")
    print(f"OK: {len(TITLES)} pages -> {SITE / 'index.html'}")


def serve(port):
    """Serve the built site on this computer until interrupted.

    Args:
        port: TCP port to listen on.

    Raises:
        SystemExit: when the site has not been built yet.
    """
    if not (SITE / "index.html").exists():
        raise SystemExit("site/ is missing: run `uv run tea build` first")
    handler = partial(SimpleHTTPRequestHandler, directory=str(SITE))
    with ThreadingHTTPServer(("127.0.0.1", port), handler) as server:
        print(f"http://127.0.0.1:{port}/")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
