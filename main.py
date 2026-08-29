import threading
import time

from agent import Agent
from executor import ExecutorAgent
from cli import AmokCLI
from context_window import ContextWindow
from log import Log

SETTINGS = {
    "model": "deepseek-r1:14b",
    "name": "AmokGPT",
    "context_window_max_entries": 20,
    "action_log_length": 10
}

class AmokGPT:
    def __init__(self):
        self.name = SETTINGS["name"]
        self.model = SETTINGS["model"]
        self.log = Log(self.name)
        self.context_window = ContextWindow(self.name, SETTINGS["context_window_max_entries"])
        self.agent = Agent(self.context_window, self.name, self.model)
        self.executor = ExecutorAgent(self.context_window, self.name, self.model)
        self.cli = AmokCLI()
        self.action_log = []

    def run(self):
        # start cli thread
        cli_thread = threading.Thread(target=self.cli.run, daemon=False) # daemon=False required to cleanup cli
        cli_thread.start()
        self.cli.update_panel("objective", self.agent.goal)
        # start agent loop:
        try:
            self.agent_loop()
        except KeyboardInterrupt:
            print("exiting...")
        finally:
            self.cli.stop()
            cli_thread.join() # wait for cli thread to finish cleanup

    def update_terminal(self):
        terminal_string = ""
        for entry in self.context_window.get_entries():
            if entry["role"] == "command":
                terminal_string += "> "
            elif entry["role"] == "stdout":
                terminal_string += "STDOUT: \n"
            elif entry["role"] == "stderr":
                terminal_string += "STDERR: \n"
            else: continue
            terminal_string += entry["content"] + "\n"
        self.cli.update_panel("ai_terminal", terminal_string)

    def update_action_log(self, action_summary, length):
        self.action_log.append(action_summary)
        action_log_string = "\n".join(f"> {action}" for action in self.action_log[-length:])
        self.cli.update_panel("action_log", action_log_string)

    def agent_loop(self):
        try:
            while True:
                self.log.add_log_bar()

                thought = self.agent.create_thought()
                print(thought)
                self.log.add_log(f"Agent thought: \n{thought}")
                self.log.add_log_bar_simple()

                action_summary = self.agent.summarize_action(thought)
                self.update_action_log(action_summary, length=SETTINGS["action_log_length"])
                print(action_summary)
                self.log.add_log(f"Action summary: \n{action_summary}")
                self.log.add_log_bar_simple()

                executor_thought = self.executor.argue_for_commands()
                print(executor_thought)
                self.log.add_log(f"Executor thought: \n{executor_thought}")
                self.log.add_log_bar_simple()
                
                command_list = self.executor.create_command_list()
                print(command_list)
                self.log.add_log(f"Command list: \n{command_list}")
                self.log.add_log_bar_simple()

                self.executor.execute_commands(on_command_executed=self.update_terminal)
                time.sleep(0.1)
        except Exception as e:
            self.log.add_log(f"Error: {e}")

if __name__ == "__main__":
    Steve = AmokGPT()
    Steve.run()