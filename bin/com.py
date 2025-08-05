import socket
import threading

class server(threading.Thread):
    def __init__(self, *args, ip, port, nclients=1, **kwags):
        assert type(port) == int, "port address must be of type interger"
        s = socket.socket()
        s.bind((ip, port))
        s.listen(nclients)
        self.nclients = nclients
        self.s = s
        self.connections = []
        super().__init__(*args, **kwags)

    def run(self):
        s = self.s
        nclients = self.nclients
        for i in range(nclients):
            connection = s.accept()
            self.connections.append(connection)

    def recv(self, client, dsize=1024):
        assert type(client) == socket.socket, "wrong client object"
        msg = client.recv(dsize).decode()
        return msg
    
    def send(self, client, msg):
        assert type(client) == socket.socket, "wrong client object"
        msg = msg.encode("utf-8")
        client.send(msg)

s = server(ip="127.0.0.1", port=5001)
s.start()

while s.is_alive:
    for i in s.connections:
        print(s.recv(i[0]))
        s.send(i[0], "message received")