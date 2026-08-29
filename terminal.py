import subprocess, shlex
#from queue import Queue
from concurrent.futures import ThreadPoolExecutor, TimeoutError
from datetime import datetime
from log import Log

class Terminal:
    def __init__(self, name):
        self.name = name
        self.log = Log(self.name)

    def log_command(self, command, stdout, stderr):
        log_entry = f"""
datetime: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
command: \n{command}\n\
stdout: \n{stdout}\n\n
stderr: \n{stderr}
========================================\n
        """
        self.log.add_log(log_entry)

    def execute(self, command, timeout=30):
        with ThreadPoolExecutor() as executor:
            try: 
                future = executor.submit(subprocess.run, shlex.split(command), capture_output=True, text=True, check=True)
                out = future.result(timeout=timeout)
                self.log_command(command, out.stdout, out.stderr)
                return out.stdout, out.stderr
            except TimeoutError:
                return None, f"Command {command} timed out after {timeout} seconds"
            except Exception as e:
                return None, f"Command {command} failed: {e}"