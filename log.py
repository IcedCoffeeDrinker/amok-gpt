import time
import os

class Log:
    def __init__(self, name):
        self.name = name
        self.log_file = f"amok_{self.name}.log"
        if not os.path.exists(self.log_file):
            with open(self.log_file, "w") as f:
                f.write("")
    
    def add_log(self, log):
        with open(self.log_file, "a") as f:
            f.write(log + "\n")
    
    def add_log_bar(self):
        self.add_log(f"""
========================================\n
{time.strftime('%Y-%m-%d %H:%M:%S')} - {self.name} Log\n
========================================\n
            """)
    def add_log_bar_simple(self):
        self.add_log("""
========================================\n
        """)
    def get_log(self):
        with open(self.log_file, "r") as f:
            return f.read()