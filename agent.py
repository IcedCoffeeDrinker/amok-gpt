from call_llm import request
from context_window import ContextWindow
from prompts import system_prompt_agent, system_prompt_agent_action_summary, objective

class Agent:
    def __init__(self, context_window, name, model="gemma3:12b"):
        self.context_window = context_window
        self.name = name
        self.model = model
        self.system_prompt = system_prompt_agent
        self.goal = objective

    def create_thought(self):
        try:
            context = self.context_window.get_entries_string() + '\n Your fundamental objective: ' + self.goal
            thought = request(self.model, self.system_prompt, context)
            self.context_window.add_entry({"role": "agent", "content": thought})
        except Exception as e:
            return "Error: " + str(e)
        return thought

    def summarize_action(self, thought):
        action_summary = request(self.model, system_prompt_agent_action_summary, thought)
        return action_summary