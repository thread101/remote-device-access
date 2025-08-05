import bin.com
import sys

try:
    ip, port = sys.argv[1:3]
    
except ValueError:
    ip = input("ip: ")
    port = input("port: ")

print(ip, port)