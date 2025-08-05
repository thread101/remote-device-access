import subprocess as sb
import os
import functs as exts

@exts.critical
def run_command(cmd):
    if "cd " in cmd:
        directory = cmd[cmd.index("cd ")+3:]
        try:
            os.chdir(directory)
            return os.getcwd()
        
        except FileNotFoundError as e:
            return e
        
    else:
        result = sb.run(cmd.split(), stdout=True, text=True)

        if result.returncode == 0:
            return result.stdout
        
        return result.stderr
 

print(run_command("ls bin"))