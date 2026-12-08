
class CancellationManager:
    def __init__(self, session_manager, registration_manager):
        self.session_manager = session_manager
        self.registration_manager = registration_manager

    def cancel_session(self):
        try:
            session_id = int(input("Enter session ID to cancel: "))
        except ValueError:
            print("Session ID must be a number.")
            return

        sessions = self.session_manager.sessions

        if session_id not in sessions:
            print("Session not found.")
            return

        session = sessions[session_id]

        print(f"\nSession: {session.title}")
        print(f"Date: {session.date}")
        print(f"Venue: {session.venue}")

        confirmation = input("Confirm cancellation? (yes/no): ").strip().lower()

        if confirmation != "yes":
            print("Cancellation aborted.")
            return

        del sessions[session_id]

        self.registration_manager.registrations.pop(session_id, None)
        self.registration_manager.feedback.pop(session_id, None)

        print("Session cancelled successfully.")
        print("Associated registrations and feedback removed.")
