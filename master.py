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
    
@exts.critical
def save(mes, loc):
	with open(loc, "w") as f:
		f.write(mes)
		
	return f"saved to: {saveto}"

def response():
    global client, cat, saveto, save
    while True:
        resp = recv()
        if saveto is not None:
            prompt = resp.split("\n")[-1]
            mes = resp.replace(prompt, "")
			
            r = save(mes, saveto)
            saveto = None
            print(f"{r}\n\n{prompt}> ", end="")
        	
        elif cat:
            print(f"\r{resp}> ", end="")
            cat = False

        elif "exit" in resp:
            slave.close()
            print(resp)
            shell.os._exit(0)

        else:
            print(f"{shell.format_terminal(resp)}> " , end="")

cat = False
saveto = None
def main():
    global cat, send, saveto
    t = threading.Thread(target=response)
    t.start()
    while True:
        cmd = input()

        if cmd[0] == "@":
            shell.os.system(cmd[1:])
            continue

        elif " @ " in cmd:
            saveto = cmd[cmd.index(" @ ")+3:]
            cmd = cmd[:cmd.index(" @ ")]

        elif "cat " in cmd:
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

