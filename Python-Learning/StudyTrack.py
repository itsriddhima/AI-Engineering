
import json
from pathlib import Path
from datetime import datetime, timedelta


class StudyTracker:

    def __init__(self):
        self.file_path = Path(__file__).with_name(
            "study_sessions.json"
        )
        self.sessions = self.load_sessions()

    def load_sessions(self):
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

                if not isinstance(data, list):
                    print("Warning: Invalid study data format.")
                    return []

                return data

        except FileNotFoundError:
            return []

        except json.JSONDecodeError:
            print("Warning: Study data is corrupted.")
            return []

    def save_sessions(self):
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(self.sessions, file, indent=4)

    def add_session(self, subject, duration):
        session = {
            "subject": subject,
            "duration": duration,
            "date": datetime.now().isoformat(timespec="seconds")
        }

        self.sessions.append(session)
        self.save_sessions()

        print("\nStudy session saved successfully!")

    def view_sessions(self):
        if not self.sessions:
            print("\nNo study sessions recorded yet.")
            return

        print("\n========== STUDY HISTORY ==========")

        for index, session in enumerate(self.sessions, start=1):

            session_date = datetime.fromisoformat(
                session["date"]
            )

            formatted_date = session_date.strftime(
                "%d %b %Y, %I:%M %p"
            )

            print(f"\nSession {index}")
            print("Subject:", session["subject"])
            print("Duration:", session["duration"], "minutes")
            print("Date:", formatted_date)

    def format_duration(self, total_minutes):
        hours = total_minutes // 60
        minutes = total_minutes % 60

        return f"{hours} hours and {minutes} minutes"

    def total_study_time(self):
        total_minutes = sum(
            session["duration"] for session in self.sessions
        )

        print("\n========== STUDY SUMMARY ==========")
        print("Total sessions:", len(self.sessions))
        print("Total study time:", self.format_duration(total_minutes))

    def subject_analytics(self):
        if not self.sessions:
            print("\nNo study data available.")
            return

        subject_totals = {}

        for session in self.sessions:
            subject = session["subject"].strip()
            duration = session["duration"]

            # Treat Python and python as the same subject.
            subject_key = subject.casefold()

            if subject_key in subject_totals:
                subject_totals[subject_key]["duration"] += duration
            else:
                subject_totals[subject_key] = {
                    "name": subject,
                    "duration": duration
                }

        print("\n========== SUBJECT ANALYTICS ==========")

        for details in sorted(
            subject_totals.values(),
            key=lambda item: item["duration"],
            reverse=True
        ):
            print(
                details["name"],
                ":",
                self.format_duration(details["duration"])
            )

        top_subject = max(
            subject_totals.values(),
            key=lambda item: item["duration"]
        )

        print("\nMost studied subject:", top_subject["name"])
        print(
            "Time spent:",
            self.format_duration(top_subject["duration"])
        )

    def daily_summary(self):
        if not self.sessions:
            print("\nNo study data available.")
            return

        daily_totals = {}

        for session in self.sessions:
            session_date = datetime.fromisoformat(
                session["date"]
            ).date()

            duration = session["duration"]

            if session_date in daily_totals:
                daily_totals[session_date] += duration
            else:
                daily_totals[session_date] = duration

        print("\n========== DAILY STUDY SUMMARY ==========")

        for day in sorted(daily_totals):
            print(
                day.strftime("%d %b %Y"),
                ":",
                self.format_duration(daily_totals[day])
            )

        active_days = len(daily_totals)
        total_minutes = sum(daily_totals.values())

        average = total_minutes / active_days

        print("\nActive study days:", active_days)
        print(
            "Average per active day:",
            self.format_duration(round(average))
        )

    def weekly_analytics(self):
        if not self.sessions:
            print("\nNo study data available.")
            return

        today = datetime.now().date()
        week_start = today - timedelta(days=6)

        weekly_sessions = []

        for session in self.sessions:
            session_date = datetime.fromisoformat(
                session["date"]
            ).date()

            if week_start <= session_date <= today:
                weekly_sessions.append(session)

        if not weekly_sessions:
            print("\nNo study sessions recorded in the last 7 days.")
            return

        weekly_total = sum(
            session["duration"] for session in weekly_sessions
        )

        subject_totals = {}

        for session in weekly_sessions:
            subject = session["subject"].strip()
            key = subject.casefold()

            subject_totals[key] = subject_totals.get(key, 0) + session["duration"]

        active_days = len({
            datetime.fromisoformat(session["date"]).date()
            for session in weekly_sessions
        })

        top_subject = max(
            subject_totals,
            key=subject_totals.get
        )

        print("\n========== LAST 7 DAYS ANALYTICS ==========")
        print("Period:", week_start.strftime("%d %b"), "to",
              today.strftime("%d %b %Y"))
        print("Total sessions:", len(weekly_sessions))
        print("Total study time:", self.format_duration(weekly_total))
        print("Active study days:", active_days)
        print(
            "Average per calendar day:",
            self.format_duration(round(weekly_total / 7))
        )

        print("\nSubject breakdown:")

        for subject, duration in sorted(
            subject_totals.items(),
            key=lambda item: item[1],
            reverse=True
        ):
            print(subject.title(), ":", self.format_duration(duration))

        print("\nMost studied subject:", top_subject.title())


def main():

    tracker = StudyTracker()

    while True:

        print("\n========== STUDY TRACK ==========")
        print("1. Add Study Session")
        print("2. View Study History")
        print("3. View Total Study Time")
        print("4. Subject-wise Analytics")
        print("5. Daily Study Summary")
        print("6. Weekly Analytics")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()
        print("DEBUG INPUT:", repr(choice))

        try:

            if choice == "1":

                subject = input("Enter subject: ").strip()

                if not subject:
                    print("Subject cannot be empty.")
                    continue

                duration = int(
                    input("Enter study duration in minutes: ")
                )

                if duration <= 0:
                    print("Duration must be greater than zero.")
                    continue

                tracker.add_session(subject, duration)

            elif choice == "2":
                tracker.view_sessions()

            elif choice == "3":
                tracker.total_study_time()

            elif choice == "4":
                tracker.subject_analytics()

            elif choice == "5":
                tracker.daily_summary()

            elif choice == "6":
                tracker.weekly_analytics()

            elif choice == "7":
                print("\nThank you for using StudyTrack!")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError:
            print("Invalid input. Please enter a valid number.")

        except (KeyError, TypeError):
            print("Study data contains an invalid record.")


if __name__ == "__main__":
    main()
