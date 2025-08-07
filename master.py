import bin.com as com
import bin.shell as shell
import bin.functs as exts
import threading
import sys

try:
    ip = sys.argv[1]

except IndexError:
    ip = input("ip: ")

port = 2233
slave = com.client(ip, port)

@exts.critical
def send(msg):
    slave.send(msg)

@exts.critical
def recv(dsize=1024):
    result = slave.recv(dsize)
    return result

def response():
    global client, cat
    while True:
        resp = recv()
        if cat:
            print(f"\r{resp}> ", end="")
            cat = False

        elif "exit" in resp:
            print(resp)
            shell.os._exit(0)

        else:
            print(f"{shell.format_terminal(resp)}> " , end="")

cat = False
def main():
    global cat, send
    t = threading.Thread(target=response)
    t.start()
    while True:
        cmd = input()

        if "cat " in cmd:
            cat = True

        r = send(cmd)
        if r not in [None, ""]:
            print(r)

try:
    while True:
        try:
            main()
        except Exception as e:
            print("runtime error:", e)

except Exception as e:
    print("\n", e)

finally:
    slave.close()
    print("\nconnection terminated")

