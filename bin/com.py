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
        s = self.s
        msg = s.recv(client, dsize).decode()
        return msg
    
    def send(self, client, msg):
        msg = msg.encode("utf-8")
        client.send(msg)

s = server(ip="127.0.0.1", port="5000")
s.start()



