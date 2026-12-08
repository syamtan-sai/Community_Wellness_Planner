
class RegistrationManager:
    def __init__(self, session_manager, participants):
        self.session_manager = session_manager
        self.participants = participants
        self.registrations = {}
        self.feedback = {}

    def register_participant(self):
        try:
            session_id = int(input("Enter session ID: "))
            participant_id = int(input("Enter participant ID: "))
        except ValueError:
            print("IDs must be numbers.")
            return

        sessions = self.session_manager.sessions

        if session_id not in sessions:
            print("Session not found.")
            return

        if participant_id not in self.participants:
            print("Participant not found.")
            return

        registered = self.registrations.setdefault(session_id, [])
        session = sessions[session_id]

        if participant_id in registered:
            print("Participant already registered.")
        elif len(registered) >= session.capacity:
            print("Session capacity reached.")
        else:
            registered.append(participant_id)
            print(f"{self.participants[participant_id]} registered successfully.")

    def mark_attendance(self):
        try:
            session_id = int(input("Enter session ID: "))
            participant_id = int(input("Enter participant ID: "))
        except ValueError:
            print("IDs must be numbers.")
            return

        sessions = self.session_manager.sessions

        if session_id not in sessions:
            print("Session not found.")
            return

        if participant_id not in self.registrations.get(session_id, []):
            print("Participant is not registered.")
            return

        session = sessions[session_id]

        if participant_id in session.attended:
            print("Attendance already marked.")
            return

        session.attended.append(participant_id)
        print("Attendance marked successfully.")

    def submit_feedback(self):
        try:
            session_id = int(input("Enter session ID: "))
            participant_id = int(input("Enter participant ID: "))
            rating = int(input("Rating (1-5): "))
        except ValueError:
            print("IDs and rating must be numbers.")
            return

        if session_id not in self.session_manager.sessions:
            print("Session not found.")
            return

        if participant_id not in self.registrations.get(session_id, []):
            print("Only registered participants can give feedback.")
            return

        if rating < 1 or rating > 5:
            print("Rating must be between 1 and 5.")
            return

        entries = self.feedback.setdefault(session_id, [])

        if any(item["participant_id"] == participant_id for item in entries):
            print("Feedback already submitted.")
            return

        comment = input("Enter comment: ").strip() or "None"

        entries.append({
            "participant_id": participant_id,
            "rating": rating,
            "comment": comment
        })

        print("Feedback submitted successfully.")
