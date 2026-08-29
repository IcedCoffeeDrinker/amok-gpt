from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.live import Live
from rich.layout import Layout
import time
from queue import Queue

class AmokCLI:
    def __init__(self):
        self.update_queue = Queue()
        self.running = False
        self.console = Console()

        # Initialize layout
        self.layout = Layout()
        self.layout.split_column(
            Layout(name="top", ratio = 2),
            Layout(name="bottom", ratio = 1)
        )

        self.layout["top"].split_row(
            Layout(name="top_left", ratio = 1),
            Layout(name="top_right", ratio = 2)
        )

        self.layout["bottom"].split_row(
            Layout(name="bottom_left", ratio = 1),
            Layout(name="bottom_right", ratio = 2)
        )

        self.layout["bottom_left"].split_column(
            Layout(name="bottom_left_top", ratio = 1),
            Layout(name="bottom_left_bottom", ratio = 2)
        )


        # Initialize Panels
        self.panels = {
        "action_log" : Panel(Text("..."), title="Action Log", border_style="blue"),
        "ai_terminal" : Panel(Text("..."), title="AI Terminal", border_style="blue"),
        "objective" : Panel(Text("..."), title="Objective", border_style="blue"),
        "user_input" : Panel(Text("..."), title="User Input", border_style="blue"),
        "stats" : Panel(Text("..."), title="Stats", border_style="blue")
        }

        # Assign Panels to Layouts
        self.panel_mapping = {
            "action_log": "top_left",
            "ai_terminal": "top_right",
            "objective": "bottom_left_top",
            "user_input": "bottom_left_bottom",
            "stats": "bottom_right"
        }
        for panel, layout in self.panel_mapping.items():
            self.layout[layout].update(self.panels[panel])

    def update_panel(self, panel, content):
        self.update_queue.put((panel, content))
    
    def stop(self):
        self.running = False

    def run(self):
        self.running = True
        with Live(self.layout, refresh_per_second=4, screen = True) as live:
            try:
                while self.running:
                    while not self.update_queue.empty():
                        panel, content = self.update_queue.get()
                        old_panel = self.panels[panel]
                        self.panels[panel] = Panel(
                            Text(content),
                            title=old_panel.title,
                            border_style=old_panel.border_style
                        )
                        self.layout[self.panel_mapping[panel]].update(self.panels[panel])
                        #self.layout[self.panel_mapping[panel]].renderable.plain = content
                    live.update(self.layout)
                    time.sleep(0.1)
            except KeyboardInterrupt:
                    print("exiting...")
            finally:
                self.console.clear()
                self.console.show_cursor() 
                print("Cleared console and showed cursor")

if __name__ == "__main__":
    cli = AmokCLI()
    cli.run()