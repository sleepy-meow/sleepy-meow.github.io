"""Loopback-only site preview with optimistic saves for existing article files."""
import json
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import runpy
import sys
import tempfile
import threading

ROOT = Path(__file__).resolve().parent
INDEX = runpy.run_path(str(ROOT / 'build-index.py'))
LOCK = threading.Lock()


def replace_text(path, text):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        try:
            tmp.write(text.encode('utf-8'))
            tmp.flush()
            os.chmod(tmp.name, path.stat().st_mode & 0o777)
            os.replace(tmp.name, path)
        finally:
            Path(tmp.name).unlink(missing_ok=True)


def save_article(data):
    if not isinstance(data, dict) or not all(isinstance(data.get(k), str)
                                             for k in ('path', 'original', 'text')):
        return 400, 'Invalid edit.'
    name = data['path']
    path = ROOT / name
    manifest = ROOT / 'files.json'
    site = json.loads(manifest.read_text(encoding='utf-8'))
    entries = [page for group in site['folders'] for page in group['files']
               if page['path'] == name]
    if (not entries or name != 'learnings/' + path.name or path.suffix != '.md'
            or path.resolve() != path or not path.is_file()):
        return 403, 'Only existing articles can be edited.'
    original = path.read_bytes().decode('utf-8-sig')
    if original != data['original']:
        return 409, 'This file changed on disk. Copy your edits before reloading.'
    text = data['text'].replace('\r\n', '\n')
    if '\r\n' in original:
        text = text.replace('\n', '\r\n')
    if text != original:
        bom = path.read_bytes().startswith(b'\xef\xbb\xbf')
        replace_text(path, ('\ufeff' if bom else '') + text)

    # Refresh just this article, without regenerating other Markdown files.
    try:
        notes = INDEX['find_note_index']()
        INDEX['add_note_links'](notes)
        note = notes[path.stem.lower()]
        for page in entries:
            for key in ('headings', 'tags', 'links'):
                if key in note:
                    page[key] = note[key]
                else:
                    page.pop(key, None)
        updated = json.dumps(site, ensure_ascii=False, indent=2) + '\n'
        if updated != manifest.read_text(encoding='utf-8'):
            replace_text(manifest, updated)
    except (OSError, KeyError, ValueError):
        return 200, 'Saved. Restart the preview to refresh the page index.'
    return 200, ''


class Preview(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('X-Local-Editor', '1')
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def do_POST(self):
        host = self.headers.get('Host')
        port = self.server.server_port
        if (self.path != '/_save' or host not in (f'localhost:{port}', f'127.0.0.1:{port}')
                or self.headers.get('Origin') != 'http://' + host
                or self.headers.get_content_type() != 'application/json'):
            self.send_error(403)
            return
        try:
            size = int(self.headers.get('Content-Length', 0))
            if not 0 < size <= 4 * 1024 * 1024:
                self.send_error(413)
                return
            data = json.loads(self.rfile.read(size))
            with LOCK:
                status, message = save_article(data)
        except (ValueError, KeyError, OSError):
            status, message = 400, 'Could not save. Check the file and try again.'
        self.send_response(status)
        self.send_header('Content-Type', 'text/plain; charset=utf-8')
        self.end_headers()
        self.wfile.write(message.encode())


if __name__ == '__main__':
    os.chdir(ROOT)
    with ThreadingHTTPServer(('127.0.0.1', int(sys.argv[1])), Preview) as server:
        server.serve_forever()
