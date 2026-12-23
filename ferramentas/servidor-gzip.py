# -*- coding: utf-8 -*-
"""Servidor local com compressão gzip, só para medir desempenho de forma parecida com a hospedagem real.
uso: python _ferramentas/servidor-gzip.py <pasta> <porta>"""
import gzip, http.server, os, sys

PASTA, PORTA = sys.argv[1], int(sys.argv[2])
TIPOS = ('.html', '.js', '.css', '.svg', '.json')


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=PASTA, **k)

    def do_GET(self):
        path = self.translate_path(self.path.split('?')[0])
        if os.path.isdir(path):
            path = os.path.join(path, 'index.html')
        if os.path.isfile(path) and path.lower().endswith(TIPOS) and 'gzip' in self.headers.get('Accept-Encoding', ''):
            data = gzip.compress(open(path, 'rb').read(), 6)
            self.send_response(200)
            self.send_header('Content-Type', self.guess_type(path))
            self.send_header('Content-Encoding', 'gzip')
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        else:
            super().do_GET()

    def log_message(self, *a):
        pass


http.server.ThreadingHTTPServer(('127.0.0.1', PORTA), H).serve_forever()
