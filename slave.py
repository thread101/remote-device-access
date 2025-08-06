import bin.com as com
import bin.functs as exts
import bin.shell as shell

ip = com.IP
print(f"ip: {ip}")
s = com.server(ip=ip, port=2233, nclients=1)
s.start()

@exts.critical
def send(client, msg):
    s.send(client, msg)

@exts.critical
def recv(client, dsize=1024):
    s.recv(client, dsize)

def main():
    global client, send, recv, is_terminated
    while True:
        cmd = recv(client)
        if "exit" in cmd:
            is_terminated = True
            send(client, "exit [0]")
            break

        else:
            result = shell.run_command(cmd)
            r = send(client, result)
            if r not in [None, ""]:
                print(r)

is_terminated = False
try:
    while s.clients == []:
        pass

    client = s.clients[0][0]
    print("connection established")
    while not is_terminated:
        try:
            main()
        except Exception as e:
            print("Error:", e)
            r = send(client, e)
            if r not in [None, ""]:
                print(r)


except KeyboardInterrupt:
    send(client, "exit [1]")

finally:
    s.clo
    print("connection terminated")