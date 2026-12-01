
import json
from pathlib import Path
from datetime import datetime


class StudyTracker:

    def __init__(self):
        self.file_path = Path(__file__).with_name(
            "study_sessions.json"
        )
        self.sessions = self.load_sessions()

    def load_sessions(self):
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                return json.load(file)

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

    def total_study_time(self):
        total_minutes = sum(
            session["duration"] for session in self.sessions
        )

        hours = total_minutes // 60
        minutes = total_minutes % 60

        print("\n========== STUDY SUMMARY ==========")
        print("Total sessions:", len(self.sessions))
        print("Total study time:", hours, "hours and", minutes, "minutes")


def main():

    tracker = StudyTracker()

    while True:

        print("\n========== STUDY TRACK ==========")
        print("1. Add Study Session")
        print("2. View Study History")
        print("3. View Total Study Time")
        print("4. Exit")

        choice = input("\nEnter your choice: ").strip()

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
                print("\nThank you for using StudyTrack!")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError:
            print("Invalid input. Please enter a valid number.")


if __name__ == "__main__":
    main()
