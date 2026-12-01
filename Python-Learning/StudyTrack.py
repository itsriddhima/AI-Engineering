
import json
import csv
from pathlib import Path
from datetime import datetime, timedelta


class StudyTracker:

    def __init__(self):
        self.file_path = Path(__file__).with_name("study_sessions.json")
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
            session_date = datetime.fromisoformat(session["date"])
            formatted_date = session_date.strftime("%d %b %Y, %I:%M %p")

            print(f"\nSession {index}")
            print("Subject:", session["subject"])
            print("Duration:", session["duration"], "minutes")
            print("Date:", formatted_date)

    def format_duration(self, total_minutes):
        hours = total_minutes // 60
        minutes = total_minutes % 60

        hour_label = "hour" if hours == 1 else "hours"
        minute_label = "minute" if minutes == 1 else "minutes"

        return f"{hours} {hour_label} and {minutes} {minute_label}"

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
            key = subject.casefold()

            if key in subject_totals:
                subject_totals[key]["duration"] += session["duration"]
            else:
                subject_totals[key] = {
                    "name": subject,
                    "duration": session["duration"]
                }

        print("\n========== SUBJECT ANALYTICS ==========")

        sorted_subjects = sorted(
            subject_totals.values(),
            key=lambda item: item["duration"],
            reverse=True
        )

        for details in sorted_subjects:
            print(
                details["name"],
                ":",
                self.format_duration(details["duration"])
            )

        top_subject = sorted_subjects[0]

        print("\nMost studied subject:", top_subject["name"])
        print("Time spent:", self.format_duration(top_subject["duration"]))

    def daily_summary(self):
        if not self.sessions:
            print("\nNo study data available.")
            return

        daily_totals = {}

        for session in self.sessions:
            session_date = datetime.fromisoformat(
                session["date"]
            ).date()

            daily_totals[session_date] = (
                daily_totals.get(session_date, 0) + session["duration"]
            )

        print("\n========== DAILY STUDY SUMMARY ==========")

        for day in sorted(daily_totals):
            print(
                day.strftime("%d %b %Y"),
                ":",
                self.format_duration(daily_totals[day])
            )

        active_days = len(daily_totals)
        total_minutes = sum(daily_totals.values())

        print("\nActive study days:", active_days)
        print(
            "Average per active day:",
            self.format_duration(round(total_minutes / active_days))
        )

    def weekly_analytics(self):
        if not self.sessions:
            print("\nNo study data available.")
            return

        today = datetime.now().date()
        week_start = today - timedelta(days=6)

        weekly_sessions = [
            session for session in self.sessions
            if week_start <= datetime.fromisoformat(session["date"]).date() <= today
        ]

        if not weekly_sessions:
            print("\nNo study sessions recorded in the last 7 days.")
            return

        weekly_total = sum(
            session["duration"] for session in weekly_sessions
        )

        subject_totals = {}

        for session in weekly_sessions:
            key = session["subject"].strip().casefold()
            subject_totals[key] = (
                subject_totals.get(key, 0) + session["duration"]
            )

        active_days = len({
            datetime.fromisoformat(session["date"]).date()
            for session in weekly_sessions
        })

        top_subject = max(subject_totals, key=subject_totals.get)

        print("\n========== LAST 7 DAYS ANALYTICS ==========")
        print(
            "Period:",
            week_start.strftime("%d %b"),
            "to",
            today.strftime("%d %b %Y")
        )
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

    def get_sessions_in_range(self, start_date, end_date):
        filtered_sessions = []

        for session in self.sessions:
            session_date = datetime.fromisoformat(
                session["date"]
            ).date()

            if start_date <= session_date <= end_date:
                filtered_sessions.append(session)

        return filtered_sessions

    def export_to_csv(self, sessions, filename):
        if not sessions:
            print("\nNo sessions available to export.")
            return

        export_path = Path(__file__).with_name(filename)

        with open(export_path, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)

            writer.writerow([
                "Subject",
                "Duration (minutes)",
                "Date",
                "Time"
            ])

            for session in sessions:
                session_date = datetime.fromisoformat(session["date"])

                writer.writerow([
                    session["subject"],
                    session["duration"],
                    session_date.strftime("%Y-%m-%d"),
                    session_date.strftime("%H:%M:%S")
                ])

        print("\nCSV exported successfully!")
        print("File location:", export_path)

    def export_all_sessions(self):
        self.export_to_csv(
            self.sessions,
            "study_export_all.csv"
        )

    def export_date_range(self, start_date, end_date):
        sessions = self.get_sessions_in_range(start_date, end_date)

        filename = (
            f"study_export_{start_date.isoformat()}_to_{end_date.isoformat()}.csv"
        )

        self.export_to_csv(sessions, filename)

    def custom_date_analytics(self, start_date, end_date):
        sessions = self.get_sessions_in_range(start_date, end_date)

        if not sessions:
            print("\nNo study sessions found in this date range.")
            return

        total_minutes = sum(
            session["duration"] for session in sessions
        )

        subject_totals = {}

        for session in sessions:
            subject = session["subject"].strip()
            key = subject.casefold()

            subject_totals[key] = subject_totals.get(key, 0) + session["duration"]

        active_days = len({
            datetime.fromisoformat(session["date"]).date()
            for session in sessions
        })

        top_subject = max(subject_totals, key=subject_totals.get)

        print("\n========== CUSTOM DATE ANALYTICS ==========")
        print("Period:", start_date, "to", end_date)
        print("Total sessions:", len(sessions))
        print("Total study time:", self.format_duration(total_minutes))
        print("Active study days:", active_days)
        print(
            "Average per active day:",
            self.format_duration(round(total_minutes / active_days))
        )

        print("\nSubject breakdown:")

        for subject, duration in sorted(
            subject_totals.items(),
            key=lambda item: item[1],
            reverse=True
        ):
            print(subject.title(), ":", self.format_duration(duration))

        print("\nMost studied subject:", top_subject.title())


def get_date_input(prompt):
    date_text = input(prompt).strip()

    try:
        return datetime.strptime(date_text, "%Y-%m-%d").date()
    except ValueError:
        print("Invalid date. Use YYYY-MM-DD format.")
        return None


def get_date_range():
    start_date = get_date_input("Enter start date (YYYY-MM-DD): ")

    if start_date is None:
        return None, None

    end_date = get_date_input("Enter end date (YYYY-MM-DD): ")

    if end_date is None:
        return None, None

    if start_date > end_date:
        print("Start date cannot be after end date.")
        return None, None

    return start_date, end_date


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
        print("7. Export All Sessions to CSV")
        print("8. Export Sessions by Date Range")
        print("9. Custom Date-Range Analytics")
        print("10. Exit")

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
                tracker.subject_analytics()

            elif choice == "5":
                tracker.daily_summary()

            elif choice == "6":
                tracker.weekly_analytics()

            elif choice == "7":
                tracker.export_all_sessions()

            elif choice == "8":
                start_date, end_date = get_date_range()

                if start_date is not None and end_date is not None:
                    tracker.export_date_range(start_date, end_date)

            elif choice == "9":
                start_date, end_date = get_date_range()

                if start_date is not None and end_date is not None:
                    tracker.custom_date_analytics(start_date, end_date)

            elif choice == "10":
                print("\nThank you for using StudyTrack!")
                break

            else:
                print("Invalid choice. Please select 1–10.")

        except ValueError:
            print("Invalid input. Please enter a valid number.")

        except (KeyError, TypeError):
            print("Study data contains an invalid record.")

        except OSError as error:
            print("File operation failed:", error)


if __name__ == "__main__":
    main()
