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
    result = s.recv(client, dsize)
    return result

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

from time import sleep
is_terminated = False

try:
    while s.clients == []:
        pass

    client = s.clients[0][0]
    send(client, shell.os.getcwd())
    print("connection established")
    while not is_terminated:
        try:
            main()
        except Exception as e:
            print("Error:", e)
            r = send(client, f"Runtime Error: {e}\n\n{shell.os.getcwd()}")
            if r not in [None, ""]:
                print(r)

except KeyboardInterrupt:
    r = send(client, "exit [1]")
    if r not in [None, ""]:
        print(r)

finally:
    s.close(client)
    s.end()
    print("connection terminated")
    sleep(3)
    shell.os.system("clear")
