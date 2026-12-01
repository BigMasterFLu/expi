workshops = ("Game Design", "AI Chatbots", "Robotics")

registrations = {
    "maya": "Game Design",
    "jordan": "AI Chatbots",
    "alex": "Robotics",
    "sam": "Game Design",
    "taylor": "AI Chatbots"
}

checked_in = set()


def get_name():
    while True:
        name = input("Enter student name: ").strip().lower()
        if name:
            return name
        print("Error: name cannot be empty. Please try again.")


def view_workshops(options):
    for i, workshop in enumerate(options, start=1):
        print(f"{i}. {workshop}")


def choose_workshop(options):
    view_workshops(options)
    while True:
        choice = input("Enter workshop number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        print(f"Error: enter a number from 1 to {len(options)}.")


def look_up(regs):
    name = get_name()
    if name in regs:
        print(f"Workshop: {regs[name]}")
    else:
        print("Student not found")


def check_in(regs, arrived):
    name = get_name()
    if name not in regs:
        print("Student not found")
    elif name in arrived:
        print("This student is already checked in.")
    else:
        arrived.add(name)
        print(f"{name.title()} is checked in.")


def missing_students(regs, arrived):
    return set(regs.keys()) - arrived


def workshop_counts(regs, arrived, options):
    counts = {}
    for workshop in options:
        counts[workshop] = {"registered": 0, "checked_in": 0}
    for name, workshop in regs.items():
        counts[workshop]["registered"] += 1
        if name in arrived:
            counts[workshop]["checked_in"] += 1
    return counts


def attendance_report(regs, arrived, options):
    waiting = missing_students(regs, arrived)
    print("\n========== ATTENDANCE REPORT ==========\n")
    print(f"Registered students: {len(regs)}")
    print(f"Checked in: {len(arrived)}")
    if waiting:
        print(f"Still waiting for: {len(waiting)}\n")
        for name in sorted(waiting):
            print(f"- {name.title()}")
    else:
        print("\nEveryone is checked in!")

    counts = workshop_counts(regs, arrived, options)
    print("\n========== ATTENDANCE BY WORKSHOP ==========\n")
    for workshop in options:
        c = counts[workshop]
        print(f"{workshop} — {c['registered']} registered, {c['checked_in']} checked in")


def remove_one(arrived):
    if not arrived:
        print("There are no check-ins to remove.")
        return
    removed = arrived.pop()
    print(f"Removed check-in for {removed.title()}.")


def clear_all(arrived):
    while True:
        answer = input("Are you sure you want to clear all check-ins? (yes/no): ").strip().lower()
        if answer == "yes":
            arrived.clear()
            print("All check-ins have been cleared.")
            return
        if answer == "no":
            print("Reset canceled.")
            return
        print("Error: please enter yes or no.")


def register(regs, options):
    name = get_name()
    if name in regs:
        print("This student is already registered.")
        return
    workshop = choose_workshop(options)
    regs[name] = workshop
    print(f"{name.title()} is registered for {workshop}.")


def change_workshop(regs, options):
    name = get_name()
    if name not in regs:
        print("Student not found.")
        return
    print(f"Current workshop: {regs[name]}")
    workshop = choose_workshop(options)
    regs[name] = workshop
    print(f"{name.title()} is now in {workshop}.")


def workshop_check_ins(regs, arrived, options):
    workshop = choose_workshop(options)
    in_workshop = {name for name, w in regs.items() if w == workshop}
    present = in_workshop & arrived
    print(f"\n========== {workshop.upper()} CHECK-INS ==========\n")
    print(f"Checked in: {len(present)}")
    if not present:
        print(f"Nobody has checked in for {workshop} yet.")
    for name in sorted(present):
        print(f"- {name.title()}")


def show_menu():
    print("\n========== HACKATHON CHECK-IN ==========\n")
    print("1. View Workshops")
    print("2. Look Up a Registration")
    print("3. Check In a Student")
    print("4. View Attendance Report")
    print("5. Remove One Check-In")
    print("6. Clear All Check-Ins")
    print("7. Register a New Student")
    print("8. Change a Student's Workshop")
    print("9. View Check-Ins for One Workshop")
    print("10. Exit")


def main():
    while True:
        show_menu()
        choice = input("\nEnter your choice: ").strip()
        if choice == "1":
            view_workshops(workshops)
        elif choice == "2":
            look_up(registrations)
        elif choice == "3":
            check_in(registrations, checked_in)
        elif choice == "4":
            attendance_report(registrations, checked_in, workshops)
        elif choice == "5":
            remove_one(checked_in)
        elif choice == "6":
            clear_all(checked_in)
        elif choice == "7":
            register(registrations, workshops)
        elif choice == "8":
            change_workshop(registrations, workshops)
        elif choice == "9":
            workshop_check_ins(registrations, checked_in, workshops)
        elif choice == "10":
            print("Goodbye! Thanks for volunteering.")
            break
        else:
            print("Error: invalid choice. Please enter a number from 1 to 10.")


main()


# Reflection Questions
#
# 1. A tuple is a good, if not the best choice for the workshop names because they are fixed
#    options that should not change while the program runs, and a tuple can't
#    be modified. A list would be better if workshops needed to be
#    added, removed, or renamed during the event.
#
# 2. Registering a new student adds a new key (the student's name) with a value
#    (their workshop) to the dictionary. This makes it only one entry bigger. Moving an
#    existing student doesn't add a key. It instead just replaces the value stored
#    under that student's name with the new workshop making it simpler.
#
# 3. Option 4 (Attendance Report) uses set difference. The registered names minus
#    checked-in names gives the students who are registered but haven't arrived.
#    Option 9 (Check-Ins for One Workshop) uses set intersection. The students in
#    that workshop & checked-in students gives the ones who are in that workshop
#    AND have arrived.
#
# 4. .pop() removes and returns an arbitrary element from the set, which here is
#    a student's name. We check if the set is empty first because calling .pop()
#    on an empty set raises a KeyError and would crash the program.
#
# 5. After .clear(), the checked_in set is empty, so there are zero check-ins.
#    The registrations dictionary is not touched, so every student is still
#    registered and shows up under Still waiting for.
