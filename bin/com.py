import socket
import threading

class server(threading.Thread):
    def __init__(self, *args, ip, port, **kwags):
        assert type(port) == int
        s = socket.socket()
        s.bind((ip, port))
        self.s = s
        super().__init__(*args, **kwags)


s = server(ip="127.0.0.1", port="5000")
