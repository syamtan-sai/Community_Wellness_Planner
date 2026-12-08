
class Session:
    def __init__(self, session_id, title, date, time, venue, capacity):
        self.session_id = session_id
        self.title = title
        self.date = date
        self.time = time
        self.venue = venue
        self.capacity = capacity
        self.attended = []

    def display(self):
        print(f"\nID: {self.session_id}")
        print(f"Title: {self.title}")
        print(f"Date: {self.date} | Time: {self.time}")
        print(f"Venue: {self.venue}")
        print(f"Capacity: {self.capacity}")


class SessionManager:
    def __init__(self):
        self.sessions = {}

    def publish_session(self):
        title = input("Session title: ").strip()
        date = input("Date (YYYY-MM-DD): ").strip()
        time = input("Time: ").strip()
        venue = input("Venue: ").strip()

        try:
            capacity = int(input("Venue capacity: "))
        except ValueError:
            print("Capacity must be a number.")
            return

        if not title or not date or not time or not venue or capacity <= 0:
            print("Please enter valid details.")
            return

        session_id = max(self.sessions, default=100) + 1

        self.sessions[session_id] = Session(
            session_id, title, date, time, venue, capacity
        )

        print(f"Session published successfully. ID: {session_id}")

    def display_sessions(self):
        if not self.sessions:
            print("No sessions available.")
            return

        print("\n--- Published Sessions ---")

        for session in self.sessions.values():
            session.display()
