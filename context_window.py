import json
import datetime
import os


class ContextWindow:
    '''
    Context Window object that stores the context of previous events, commands, and llm_outputs.
    '''
    def __init__(self, name, max_entries=20):
        self.name = name
        self.max_entries = max_entries
        self.context_window_file = f"context_window_{self.name}.json"
        if not os.path.exists(self.context_window_file):
            with open(self.context_window_file, "w") as f:
                json.dump([], f)
        
    def add_entry(self, entry):
        with open(self.context_window_file, "r") as f:
            data = json.load(f)
            data.append(entry)
            if len(data) > self.max_entries:
                data.pop(0)
        with open(self.context_window_file, "w") as f:
            json.dump(data, f)

    def get_entries(self):
        with open(self.context_window_file, "r") as f:
            data = json.load(f)
            return data
    
    def get_entries_string(self):
        entries = self.get_entries()
        entries_string = ""
        for entry in entries:
            entries_string += f"{entry['role']}: \n{entry['content']}\n\n"
        return entries_string