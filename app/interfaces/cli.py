from app.use_cases.get_student import GetStudentUseCase


def run_cli():
    use_case = GetStudentUseCase()
    print("=== Student Data Service (Redis Cache) ===")
    print("Type 'exit' to quit")

    while True:
        nim = input("Enter Student NIM: ").strip()
        if nim.lower() in ("exit", "quit"):
            print("Exiting. Goodbye!")
            break
        if not nim:
            print("Please enter a valid NIM.")
            continue

        result = use_case.execute(nim)
        if result["student"] is None:
            print("\nStudent not found in database.\n")
            continue

        if result["status"] == "hit":
            print("\nCache HIT (Redis)")
        else:
            print("\nCache MISS (Database)")

        student = result["student"]
        print("\nStudent Data")
        print("------------")
        print(f"NIM   : {student['nim']}")
        print(f"Name  : {student['name']}")
        print(f"Major : {student['major']}\n")
