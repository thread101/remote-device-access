import socket
import threading

HOSTNAME = socket.gethostname()
IP = socket.gethostbyname(HOSTNAME)

class server(threading.Thread):
    def __init__(self, *args, ip, port, nclients=5, **kwags):
        assert type(port) == int, "port address must be of type interger"
        s = socket.socket()
        s.bind((ip, port))
        s.listen(nclients)
        self.nclients = nclients
        self.s = s
        self.clients = []
        super().__init__(*args, **kwags)

    def run(self):
        s = self.s
        nclients = self.nclients
        for i in range(nclients):
            c = s.accept()
            self.clients.append(c)

    def recv(self, client, dsize=1024):
        assert type(client) == socket.socket, "wrong client object"
        msg = client.recv(dsize).decode()
        return msg
    
    def send(self, client, msg):
        assert type(client) == socket.socket, "wrong client object"
        msg = msg.encode("utf-8")
        client.send(msg)

    def close(self, client):
        assert type(client) == socket.socket, "wrong client object"
        client.close()

    def end(self):
        s = self.s
        s.close()

class client:
    def __init__(self, ip, port):
        assert type(port) == int, "port should be an interger"
        c = socket.socket()
        c.connect((ip, port))
        self.c = c

    def recv(self, dsize=1024):
        c = self.c
        msg = c.recv(dsize).decode()
        return msg
    
    def send(self, msg):
        c = self.c
        msg = msg.encode("utf-8")
        c.send(msg)

    def close(self):
        c = self.c
        c.close()