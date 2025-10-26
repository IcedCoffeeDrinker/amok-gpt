import threading
import time

from agent import Agent
from executor import ExecutorAgent
from cli import AmokCLI
from context_window import ContextWindow


class AmokGPT:
    def __init__(self):
        self.context_window = ContextWindow("test1")
        self.agent = Agent(self.context_window)
        self.executor = ExecutorAgent(self.context_window)
        self.cli = AmokCLI()
        self.action_log = []
    
    def run(self):
        # start cli thread
        cli_thread = threading.Thread(target=self.cli.run, daemon=False) # daemon=False required to cleanup cli
        cli_thread.start()
        # start agent loop:
        try:
            self.agent_loop()
        except KeyboardInterrupt:
            self.cli.stop()
            print("exiting...")

    def update_terminal(self):
        terminal_string = ""
        for entry in self.context_window.get_entries():
            if entry["role"] == "command":
                terminal_string += "> "
            elif entry["role"] == "stdout":
                terminal_string += "STDOUT: \n"
            elif entry["role"] == "stderr":
                terminal_string += "STDERR: \n"
            terminal_string += entry["content"] + "\n"
        self.cli.update_panel("terminal", terminal_string)

    def update_action_log(self, action_summary, length):
        self.action_log.append(action_summary)
        action_log_string = "\n".join(self.action_log[-length:])
        self.cli.update_panel("action_log", action_log_string)

    def agent_loop(self):
        while True:
            print("Agent is thinking...")
            thought = self.agent.create_thought()
            print(thought)

            action_summary = self.agent.summarize_action(thought)
            self.update_action_log(action_summary, length=10)
            print(action_summary)

            self.executor.argue_for_commands()
            print("Executor is arguing for commands...")
            self.executor.create_command_list()
            print("Executor is creating command list...")
            self.executor.execute_commands()
            print("Executor is executing commands...")
            self.update_terminal()
            print("Terminal updated...")
            time.sleep(0.1)
    

if __name__ == "__main__":
    Steve = AmokGPT()
    Steve.run()