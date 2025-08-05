import bin.com as com
import bin.shell as shell
import sys

try:
    ip, port = sys.argv[1:3]

except ValueError:
    ip = input("ip: ")
    port = input("port: ")

slave = com.client(ip, int(port))

def critical(func):
    def wrapper(*args, **kwags):
        try:
            result = func(*args, **kwags)
        except Exception as e:
            result = e
        return result
    return wrapper

@critical
def send(msg):
    slave.send(msg)

@critical
def recv(dsize=1024):
    slave.recv(dsize)

    