import subprocess as sb
import os
import functs as exts

@exts.critical
def run_command(cmd):
    if "cd " in cmd:
        directory = cmd[cmd.index("cd ")+3:]
        try:
            os.chdir(directory)
            result = f"\r{os.getcwd()}"
        
        except FileNotFoundError as e:
            result = f"\r{e}"
        
    else:
        r = sb.run(cmd.split(), stdout=True, text=True)

        if r.returncode == 0:
            result = f"\r{r.stdout}"
        
        else:
            result = f"\r{r.stderr}"

    return f"{result}\n\n{os.getcwd()}> "
 

print(run_command("pwd"))