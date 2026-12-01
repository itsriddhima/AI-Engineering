
import json
import csv
from pathlib import Path
from datetime import datetime, timedelta


class StudyTracker:

    DEFAULT_DAILY_GOAL = 180

    def __init__(self):
        self.file_path = Path(__file__).with_name("study_sessions.json")
        self.settings_path = Path(__file__).with_name("study_settings.json")

        self.sessions = self.load_sessions()
        self.settings = self.load_settings()

    # =========================
    # DATA STORAGE
    # =========================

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

    def load_settings(self):
        try:
            with open(self.settings_path, "r", encoding="utf-8") as file:
                data = json.load(file)

                if not isinstance(data, dict):
                    raise ValueError("Invalid settings format.")

                goal = data.get("daily_goal_minutes")

                if (
                    isinstance(goal, bool)
                    or not isinstance(goal, int)
                    or goal <= 0
                ):
                    raise ValueError("Invalid daily goal.")

                return data

        except FileNotFoundError:
            return {
                "daily_goal_minutes": self.DEFAULT_DAILY_GOAL
            }

        except (json.JSONDecodeError, ValueError):
            print("Warning: Invalid settings. Using default daily goal.")

            return {
                "daily_goal_minutes": self.DEFAULT_DAILY_GOAL
            }

    def save_settings(self):
        with open(self.settings_path, "w", encoding="utf-8") as file:
            json.dump(self.settings, file, indent=4)

    # =========================
    # STUDY SESSION MANAGEMENT
    # =========================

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

            formatted_date = session_date.strftime(
                "%d %b %Y, %I:%M %p"
            )

            print(f"\nSession {index}")
            print("Subject:", session["subject"])
            print("Duration:", session["duration"], "minutes")
            print("Date:", formatted_date)

    # =========================
    # TIME FORMATTING
    # =========================

    def format_duration(self, total_minutes):
        hours = total_minutes // 60
        minutes = total_minutes % 60

        hour_label = "hour" if hours == 1 else "hours"
        minute_label = "minute" if minutes == 1 else "minutes"

        return f"{hours} {hour_label} and {minutes} {minute_label}"

    # =========================
    # BASIC ANALYTICS
    # =========================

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

            subject_totals[key] = (
                subject_totals.get(key, 0) + session["duration"]
            )

        print("\n========== SUBJECT ANALYTICS ==========")

        sorted_subjects = sorted(
            subject_totals.items(),
            key=lambda item: item[1],
            reverse=True
        )

        for subject, duration in sorted_subjects:
            print(subject.title(), ":", self.format_duration(duration))

        top_subject = sorted_subjects[0]

        print("\nMost studied subject:", top_subject[0].title())
        print("Time spent:", self.format_duration(top_subject[1]))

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
            if week_start <= datetime.fromisoformat(
                session["date"]
            ).date() <= today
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

    # =========================
    # DATE-RANGE ANALYTICS
    # =========================

    def get_sessions_in_range(self, start_date, end_date):
        return [
            session for session in self.sessions
            if start_date <= datetime.fromisoformat(
                session["date"]
            ).date() <= end_date
        ]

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
            key = session["subject"].strip().casefold()

            subject_totals[key] = (
                subject_totals.get(key, 0) + session["duration"]
            )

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

    # =========================
    # CSV EXPORT
    # =========================

    def export_to_csv(self, sessions, filename):
        if not sessions:
            print("\nNo sessions available to export.")
            return

        export_path = Path(__file__).with_name(filename)

        with open(
            export_path,
            "w",
            newline="",
            encoding="utf-8-sig"
        ) as file:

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

    # =========================
    # DAILY STUDY GOALS
    # =========================

    def set_daily_goal(self, goal_minutes):
        self.settings["daily_goal_minutes"] = goal_minutes
        self.save_settings()

        print("\nDaily study goal updated successfully!")
        print("New target:", self.format_duration(goal_minutes))

    def get_today_study_time(self):
        today = datetime.now().date()

        total_minutes = sum(
            session["duration"]
            for session in self.sessions
            if datetime.fromisoformat(session["date"]).date() == today
        )

        return total_minutes

    def show_daily_goal_progress(self):
        goal = self.settings["daily_goal_minutes"]
        studied = self.get_today_study_time()

        remaining = max(0, goal - studied)
        percentage = round((studied / goal) * 100)

        progress_percentage = min(percentage, 100)

        print("\n========== DAILY GOAL PROGRESS ==========")
        print("Date:", datetime.now().strftime("%d %b %Y"))
        print("Daily target:", self.format_duration(goal))
        print("Time studied:", self.format_duration(studied))
        print("Time remaining:", self.format_duration(remaining))

        print("Goal completion:", f"{percentage}%")

        bar_length = 20
        filled_length = round(
            bar_length * progress_percentage / 100
        )

        progress_bar = (
            "#" * filled_length +
            "-" * (bar_length - filled_length)
        )

        print(f"[{progress_bar}]")

        if studied >= goal:
            print("\nDaily study goal achieved!")
        else:
            print("\nKeep going! Your target is not reached yet.")

    # =========================
    # STUDY STREAKS
    # =========================

    def get_study_dates(self):
        today = datetime.now().date()

        return {
            datetime.fromisoformat(session["date"]).date()
            for session in self.sessions
            if datetime.fromisoformat(session["date"]).date() <= today
        }

    def calculate_streaks(self):
        study_dates = self.get_study_dates()
        today = datetime.now().date()

        if not study_dates:
            return 0, 0

        sorted_dates = sorted(study_dates)

        longest_streak = 1
        current_run = 1

        for index in range(1, len(sorted_dates)):
            previous_date = sorted_dates[index - 1]
            current_date = sorted_dates[index]

            if current_date == previous_date + timedelta(days=1):
                current_run += 1
            else:
                current_run = 1

            longest_streak = max(longest_streak, current_run)

        last_study_date = sorted_dates[-1]

        if last_study_date < today - timedelta(days=1):
            current_streak = 0
        else:
            current_streak = 1
            check_date = last_study_date

            while check_date - timedelta(days=1) in study_dates:
                current_streak += 1
                check_date -= timedelta(days=1)

        return current_streak, longest_streak

    def show_study_streaks(self):
        current_streak, longest_streak = self.calculate_streaks()
        study_dates = self.get_study_dates()

        print("\n========== STUDY STREAKS ==========")
        print("Current streak:", current_streak, "days")
        print("Longest streak:", longest_streak, "days")
        print("Total active days:", len(study_dates))

        if current_streak == 0:
            print("\nNo active study streak. Start a new one today!")
        else:
            print("\nYour current study streak is active!")

    # =========================
    # MENU
    # =========================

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
        print("10. Set/Update Daily Study Goal")
        print("11. View Daily Goal Progress")
        print("12. View Study Streaks")
        print("13. Exit")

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
                goal = int(
                    input("Enter your daily study goal in minutes: ")
                )

                if goal <= 0:
                    print("Daily goal must be greater than zero.")
                    continue

                tracker.set_daily_goal(goal)

            elif choice == "11":
                tracker.show_daily_goal_progress()

            elif choice == "12":
                tracker.show_study_streaks()

            elif choice == "13":
                print("\nThank you for using StudyTrack!")
                break

            else:
                print("Invalid choice. Please select 1–13.")

        except ValueError:
            print("Invalid input. Please enter a valid number.")

        except (KeyError, TypeError):
            print("Study data contains an invalid record.")

        except OSError as error:
            print("File operation failed:", error)


if __name__ == "__main__":
    main()
