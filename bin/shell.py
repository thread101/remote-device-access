import subprocess as sb
import os
import functs as exts

@exts.critical
def run(cmd):
    if "cd " in cmd:
        directory = cmd[cmd.index("cd ")+3:]
        try:
            os.chdir(directory)
            return os.getcwd()
        
        except FileNotFoundError as e:
            return e
        
    else:
        a = cmd.split()
        result = sb.run(a, stdout=True, text=True)
        if result.returncode == 0:
            return result.stdout
        else:
            return result.stderr
 

print(run("cd remote-access"))