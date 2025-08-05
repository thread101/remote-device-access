import bin.com as com
import bin.shell as shell
import bin.functs as exts
import sys
import os

try:
    ip, port = sys.argv[1:3]

except ValueError:
    ip = input("ip: ")
    port = input("port: ")

slave = com.client(ip, int(port))

@exts.critical
def send(msg):
    slave.send(msg)

@exts.critical
def recv(dsize=1024):
    slave.recv(dsize)

