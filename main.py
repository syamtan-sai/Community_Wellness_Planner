
from data.sample_data import participants

from modules.sessions import SessionManager
from modules.registrations import RegistrationManager
from modules.cancellations import CancellationManager
from modules.reports import ReportManager
from modules.rewards import RewardManager


def display_menu():
    print("\n=== Community Wellness Session Planner ===")
    print("1. Publish a wellness session")
    print("2. View sessions")
    print("3. Register for a session")
    print("4. Mark attendance")
    print("5. Submit participant feedback")
    print("6. View session report")
    print("7. Cancel a session")
    print("8. Check participant rewards")
    print("9. View participant achievements")
    print("0. Exit")


def main():
    # Create manager objects
    session_manager = SessionManager()

    registration_manager = RegistrationManager(
        session_manager, participants
    )

    cancellation_manager = CancellationManager(
        session_manager, registration_manager
    )

    report_manager = ReportManager(
        session_manager, registration_manager
    )

    reward_manager = RewardManager(
        session_manager, participants
    )

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            session_manager.publish_session()

        elif choice == "2":
            session_manager.display_sessions()

        elif choice == "3":
            registration_manager.register_participant()

        elif choice == "4":
            registration_manager.mark_attendance()

        elif choice == "5":
            registration_manager.submit_feedback()

        elif choice == "6":
            report_manager.display_session_report()

        elif choice == "7":
            cancellation_manager.cancel_session()

        elif choice == "8":
            reward_manager.check_rewards()

        elif choice == "9":
            reward_manager.display_achievements()

        elif choice == "0":
            print("Thank you for using the Community Wellness Session Planner.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
