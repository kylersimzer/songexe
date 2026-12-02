# songexe's local server: serves this folder to this computer only (127.0.0.1), quietly, so songexe can run
# as an installed app. Started by songexe.vbs; it keeps running in the background until you sign out.
import functools, http.server, os, sys

if sys.stderr is None:  # pythonw has no console to write to
    sys.stderr = sys.stdout = open(os.devnull, 'w')

ROOT = os.path.dirname(os.path.abspath(__file__))

class Quiet(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      '.webmanifest': 'application/manifest+json', '.js': 'text/javascript', '.songexe': 'text/javascript'}
    def log_message(self, *args):
        pass

http.server.ThreadingHTTPServer(('127.0.0.1', 5288), functools.partial(Quiet, directory=ROOT)).serve_forever()
