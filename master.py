import bin.com as com
import bin.shell as shell
import bin.functs as exts
import sys
import os

try:
    ip = sys.argv[1]

except ValueError:
    ip = input("ip: ")

port = 2233
slave = com.client(ip, port)

@exts.critical
def send(msg):
    slave.send(msg)

@exts.critical
def recv(dsize=1024):
    slave.recv(dsize)

def main():
    while True:
    