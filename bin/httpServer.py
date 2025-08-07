import http.server
import socketserver
import threading
import os


class server(threading.Thread):
    used_ports = []
    def __init__(self, *args, path, port, **kwags):
        self.path = path
        assert port not in server.used_ports, "port occupied"
        server.used_ports.append(port)
        self.port = port
        super().__init__(*args, **kwags)

    def run(self):
        path = self.path
        port = self.port

        assert os.path.exists(path), "Error: path specified doesn't exist"

        class handler(http.server.SimpleHTTPRequestHandler):
            def __init__(self, *args, **kwargs):                                                                 
                super().__init__(*args, directory=path, **kwargs)                                            

            def log_message(self, format, *args):
                return

        self.handler = handler
        with socketserver.TCPServer(("", port), handler) as httpd:
            httpd.serve_forever()
