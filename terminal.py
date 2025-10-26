import subprocess, shlex
#from queue import Queue
from concurrent.futures import ThreadPoolExecutor, TimeoutError
from datetime import datetime

class Terminal:
    def __init__(self):
        self.log_file = "amok-terminal.log"
        with open(self.log_file, "a") as f:
            f.write("========================================\n")
            f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - Terminal Log\n")
            f.write("========================================\n")
            f.write("\n")
    
    def log(self, command, stdout, stderr):
        with open(self.log_file, "a") as f:
            f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            f.write(f"Executing command: {command}\n")
            f.write(f"STDOUT: {stdout}\n")
            f.write(f"STDERR: {stderr}\n")
            f.write("========================================\n")
            f.write("\n")

    def execute(self, command, timeout=30):
        with ThreadPoolExecutor() as executor:
            try: 
                future = executor.submit(subprocess.run, shlex.split(command), capture_output=True, text=True, check=True)
                out = future.result(timeout=timeout)
                self.log(command, out.stdout, out.stderr)
                return out.stdout, out.stderr
            except TimeoutError:
                return None, f"Command {command} timed out after {timeout} seconds"
            except Exception as e:
                return None, f"Command {command} failed: {e}"