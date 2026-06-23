# sublime-gcal-reminder

Highlight a task in Sublime Text, hit a shortcut, type a time — done. A pre-filled Google Calendar event opens in your browser ready to save in one click.

No Google Cloud project, no credentials, no pip install.

---

## How it works

The Sublime plugin captures your selected text, asks for a time via an input panel, and calls a small Python script that builds a Google Calendar event-creation URL and opens it in your browser. You land on the event creation page with the title and time already filled in — just click **Save**.

---

## Prerequisites

- Python 3
- Sublime Text 4
- A Google Calendar account accessible in your browser

---

## Setup

### 1. Clone the repo

```
git clone https://github.com/jousefwaggad/sublime-gcal-reminder.git
```

### 2. Set your timezone

Open `reminder.py` and update line 5:

```python
TIMEZONE = "Europe/Berlin"  # change to your timezone
```

Full list of valid timezone strings: https://en.wikipedia.org/wiki/List_of_tz_database_time_zones

### 3. Install the Sublime plugin

Copy these two files to your Sublime Text user packages folder:

| File | Destination |
|------|-------------|
| `gcal_reminder.py` | `%APPDATA%\Sublime Text\Packages\User\` |
| `gcal_reminder.sublime-commands` | `%APPDATA%\Sublime Text\Packages\User\` |

Then open `gcal_reminder.py` in that folder and update the `SCRIPT` path to wherever you cloned the repo:

```python
SCRIPT = r"C:\path\to\sublime-gcal-reminder\reminder.py"
```

Restart Sublime Text.

---

## Usage

### From Sublime Text

1. Highlight a task description in any file
2. Open the command palette: `Ctrl+Shift+P`
3. Run **GCal: Add Reminder for Tomorrow**
4. Type a time (`14:00`) or press Enter for the default (09:00)
5. Your browser opens with the event pre-filled — click **Save**

**Optional keybinding** — add to Preferences → Key Bindings:

```json
{ "keys": ["ctrl+shift+r"], "command": "gcal_reminder" }
```

### From the terminal

```bash
python reminder.py "submit report"          # tomorrow at 09:00
python reminder.py "submit report" 14:00    # tomorrow at 14:00
```

---

## Known limitation

Google Calendar always defaults new events to **Busy**. There is no URL parameter to override this. If you want the event to show you as Free, change the "Show as" dropdown to **Free** in the event dialog before clicking Save.

---

## Why no Google Cloud / OAuth?

This tool was built specifically to avoid needing a Google Cloud project (which may require IT approval in managed Google Workspace environments). The URL approach requires nothing beyond a browser session.
