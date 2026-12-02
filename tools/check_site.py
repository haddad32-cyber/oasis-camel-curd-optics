"""Request every local page, linked file and HTML anchor through a clean loopback server."""
from functools import partial
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.parse import urljoin, urlsplit, unquote
from urllib.request import urlopen
from zipfile import ZipFile

website = Path(__file__).resolve().parents[1] / "website"
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs: self.ids.add(attrs["id"])
        for key in ("href", "src"):
            if key in attrs: self.links.append(attrs[key])
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args): pass
with ThreadingHTTPServer(("127.0.0.1",0), partial(Quiet, directory=website)) as server:
    Thread(target=server.serve_forever, daemon=True).start()
    host = f"http://127.0.0.1:{server.server_port}/"
    checked = set()
    for path in website.rglob("*.html"):
        relative = path.relative_to(website).as_posix()
        page = Page()
        page.feed(path.read_text(encoding="utf-8-sig"))
        for link in page.links + [relative.rsplit("/",1)[-1]]:
            url = urlsplit(urljoin(urljoin(host,relative), link))
            if url.hostname != "127.0.0.1": continue
            dest = website / unquote(url.path).lstrip("/")
            if dest.is_dir(): dest /= "index.html"
            data = urlopen(url.geturl()).read()
            assert data == dest.read_bytes(), url
            if url.fragment:
                target = Page()
                target.feed(data.decode("utf-8-sig"))
                assert url.fragment in target.ids, url
            checked.add(url.geturl())
    server.shutdown()
with ZipFile(website / "products/camel-curd-optics/bench-kit-v1.zip") as z:
    assert z.testzip() is None and "kit/BOM.csv" in z.namelist()
print(f"Verified {len(checked)} distinct local HTTP targets and anchors, including kit ZIP integrity.")

