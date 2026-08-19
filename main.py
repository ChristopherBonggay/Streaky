import rumps
import subprocess
from datetime import datetime, timedelta


class Streaky(rumps.App):
    def __init__(self):
        super(Streaky, self).__init__(
            name="Streaky",
            icon="streaky_icon_white.svg",
            quit_button=None
        )

        self.menu = [
            rumps.MenuItem("Log Streak"),
            None,
            rumps.MenuItem("Open Calendar")
        ]

    def log_streak_to_calendar(self):
        now = datetime.now()
        start = now.strftime("%B %d, %Y %I:%M:%S %p")
        end_dt = now + timedelta(minutes=30)
        end = end_dt.strftime("%B %d, %Y %I:%M:%S %p")

        script = f'''
          tell application "Calendar"
            tell calendar "Work"
              make new event with properties {{summary:"🔥", start date:date "{start}", end date:date "{end}"}}
            end tell
          end tell
        '''
        result = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
        if result.returncode != 0:
            print("AppleScript error:", result.stderr)
        return result.returncode == 0

    @rumps.clicked("Log Streak")
    def addStreak(self, _):
        success = self.log_streak_to_calendar()
        if success:
            rumps.notification("Streaky", "Streak logged successfully!", "", icon="streaky_icon.png")
        else:
            rumps.notification("Streaky", "Couldn't log streak", "Check calendar name/permissions", icon="streaky_icon.png")

    @rumps.clicked("Open Calendar")
    def openCalendar(self, _):
        subprocess.Popen(["open", "-a", "Calendar"])


if __name__ == "__main__":
    Streaky().run()