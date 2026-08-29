from call_llm import request
from context_window import ContextWindow
from prompts import system_prompt_executor, system_prompt_executor_list
from terminal import Terminal
#from log import Log
import json

class ExecutorAgent:
    def __init__(self, context_window, name, model="gemma3:12b"):
        self.context_window = context_window
        self.name = name
        #self.log = Log(self.name)
        self.terminal = Terminal(self.name)
        self.model = model
        self.system_prompt = system_prompt_executor
        self.command_list = {"commands": []} # LLM will use this format

    # decide on commands to execute
    def argue_for_commands(self):
        response = request(self.model, self.system_prompt, self.context_window.get_entries_string())
        self.context_window.add_entry({"role": "executor_agent", "content": response})
        return response # for logging purposes

    # create command list
    def create_command_list(self):
        is_valid = False
        while not is_valid:
            response = request(self.model, system_prompt_executor_list, self.context_window.get_entries_string())
            print(response)
            try:
                self.command_list = json.loads(response)
                if type(self.command_list) != list:
                    raise TypeError
                else:
                    is_valid = True
            except (json.decoder.JSONDecodeError, TypeError):
                print("Invalid JSON response from executor. Retrying...")
        self.context_window.add_entry({"role": "command_list", "content": response})
        return response # for logging purposes
    
    # execute commands, report on output
    def execute_commands(self, on_command_executed = None):
        for command in self.command_list:
            stdout, stderr = self.terminal.execute(command)
            if stdout is None: stdout = "None"
            if stderr is None: stderr = "None"
            self.terminal.log_command(command, stdout, stderr)
            self.context_window.add_entry({"role": "command", "content": command})
            self.context_window.add_entry({"role": "stdout", "content": stdout})
            self.context_window.add_entry({"role": "stderr", "content": stderr})
            
            if on_command_executed is not None:
                on_command_executed()