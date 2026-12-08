
class RewardManager:
    def __init__(self, session_manager, participants):
        self.session_manager = session_manager
        self.participants = participants
        self.achievements = {}

        self.awards = {
            1: "Bronze - First Step Award",
            3: "Silver - Consistency Award",
            5: "Gold - Wellness Champion Award",
            10: "Platinum - Wellness Legend Award"
        }

    def calculate_attendance(self, participant_id):
        count = 0

        for session in self.session_manager.sessions.values():
            if participant_id in session.attended:
                count += 1

        return count

    def get_award(self, count):
        award = None

        for required, name in sorted(self.awards.items()):
            if count >= required:
                award = name

        return award

    def send_email_notification(self, name, award):
        print("\n--- Email Notification Stub ---")
        print(f"To: {name}")
        print("Subject: Achievement Unlocked!")
        print(f"Congratulations {name}!")
        print(f"You have earned: {award}")
        print("Email functionality is not implemented.")

    def check_rewards(self):
        if not self.session_manager.sessions:
            print("No sessions available.")
            return

        print("\n--- Wellness Achievement Checker ---")

        for participant_id, name in self.participants.items():
            count = self.calculate_attendance(participant_id)
            award = self.get_award(count)
            previous = self.achievements.get(participant_id)

            if award and award != previous:
                self.achievements[participant_id] = award
                print(f"\n{name} has earned: {award}")
                self.send_email_notification(name, award)

            elif award:
                print(f"{name}: {award} (Already awarded)")

            else:
                print(f"{name}: {count} session(s) attended.")

    def display_achievements(self):
        print("\n--- Participant Achievements ---")

        if not self.achievements:
            print("No achievements earned yet.")
            return

        for participant_id, award in self.achievements.items():
            name = self.participants[participant_id]
            print(f"{name}: {award}")
