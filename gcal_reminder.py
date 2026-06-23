import sublime
import sublime_plugin
import subprocess

# Update this to the absolute path where you saved reminder.py
SCRIPT = r"C:\path\to\sublime-gcal-reminder\reminder.py"

class GcalReminderCommand(sublime_plugin.TextCommand):
    def run(self, edit):
        sels = self.view.sel()
        text = " ".join(self.view.substr(s) for s in sels).strip()
        if not text:
            sublime.status_message("GCal Reminder: no text selected")
            return
        self.text = text
        self.view.window().show_input_panel(
            "Time (HH:MM, Enter for 09:00):", "",
            self.on_done, None, None
        )

    def on_done(self, time_str):
        time_str = time_str.strip() or "09:00"
        subprocess.Popen(["python", SCRIPT, self.text, time_str])
