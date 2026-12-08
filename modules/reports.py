
class ReportManager:
    def __init__(self, session_manager, registration_manager):
        self.session_manager = session_manager
        self.registration_manager = registration_manager

    def display_session_report(self):
        try:
            session_id = int(input("Enter session ID: "))
        except ValueError:
            print("Session ID must be a number.")
            return

        sessions = self.session_manager.sessions

        if session_id not in sessions:
            print("Session not found.")
            return

        session = sessions[session_id]

        registered = self.registration_manager.registrations.get(session_id, [])
        feedback = self.registration_manager.feedback.get(session_id, [])

        total_registered = len(registered)
        total_attended = len(session.attended)

        percentage = (
            total_attended / total_registered * 100
            if total_registered else 0
        )

        average_rating = (
            sum(item["rating"] for item in feedback) / len(feedback)
            if feedback else 0
        )

        print("\n--- Session Report ---")
        print(f"Session: {session.title}")
        print(f"Venue: {session.venue}")
        print(f"Capacity: {session.capacity}")
        print(f"Registered: {total_registered}")
        print(f"Attended: {total_attended}")
        print(f"Attendance: {percentage:.1f}%")
        print(f"Feedback received: {len(feedback)}")
        print(f"Average rating: {average_rating:.1f}/5")

        if feedback:
            print("\nComments:")
            for item in feedback:
                print(f"- {item['comment']}")
        else:
            print("No feedback submitted.")
