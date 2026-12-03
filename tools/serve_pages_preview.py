#!/usr/bin/env python3
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class ProjectPathHandler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        prefix = "/pocket-sweeper"
        if path == prefix or path.startswith(prefix + "/"):
            path = path[len(prefix):] or "/"
        return super().translate_path(path)


parser = argparse.ArgumentParser()
parser.add_argument("--root", required=True)
parser.add_argument("--port", type=int, default=4173)
args = parser.parse_args()
handler = partial(ProjectPathHandler, directory=str(Path(args.root).resolve()))
ThreadingHTTPServer(("127.0.0.1", args.port), handler).serve_forever()
