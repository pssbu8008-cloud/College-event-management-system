import csv

EVENTS_FILE = "events.csv"
REGISTRATIONS_FILE = "registrations.csv"
EVENT_HEADERS = ["event_id", "event_name", "date", "time_slot", "venue", "max_seats"]
REGISTRATION_HEADERS = ["reg_id", "event_id", "student_name", "enrollment_no", "attendance"]


def initialize_files():
    """Create CSV files with headers if they do not exist."""
    for filename, headers in ((EVENTS_FILE, EVENT_HEADERS), (REGISTRATIONS_FILE, REGISTRATION_HEADERS)):
        try:
            with open(filename, "r", newline="", encoding="utf-8"):
                pass
        except FileNotFoundError:
            with open(filename, "w", newline="", encoding="utf-8") as file:
                csv.writer(file).writerow(headers)


def load_events():
    """Read all event rows from events.csv."""
    with open(EVENTS_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)
        return [row for row in reader if row]


def load_registrations():
    """Read all registration rows from registrations.csv."""
    with open(REGISTRATIONS_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)
        return [row for row in reader if row]


def save_event(event_row):
    """Append one event to events.csv."""
    with open(EVENTS_FILE, "a", newline="", encoding="utf-8") as file:
        csv.writer(file).writerow(event_row)


def save_registration(registration_row):
    """Append one registration to registrations.csv."""
    with open(REGISTRATIONS_FILE, "a", newline="", encoding="utf-8") as file:
        csv.writer(file).writerow(registration_row)


def save_all_registrations(registrations):
    """Rewrite registrations.csv with updated records."""
    with open(REGISTRATIONS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(REGISTRATION_HEADERS)
        writer.writerows(registrations)


def next_id(rows, id_column, prefix, first_number):
    """Generate the next ID by finding the largest existing numeric suffix."""
    highest = first_number - 1
    for row in rows:
        if len(row) > id_column and row[id_column].startswith(prefix):
            suffix = row[id_column][len(prefix):]
            if suffix.isdigit():
                highest = max(highest, int(suffix))
    return f"{prefix}{highest + 1}"


def event_registration_counts(registrations):
    counts = {}
    for row in registrations:
        if len(row) >= 2:
            counts[row[1]] = counts.get(row[1], 0) + 1
    return counts


def view_events():
    events, registrations = load_events(), load_registrations()
    counts = event_registration_counts(registrations)
    if not events:
        print("\nNo events have been added yet.")
        return
    print("\n--- Available College Events ---")
    print(f"{'ID':<8} {'Event Name':<24} {'Date':<12} {'Time Slot':<22} {'Venue':<18} {'Capacity':>8} {'Reg.':>6} {'Left':>6}")
    print("-" * 112)
    for event in events:
        event_id, name, date, time_slot, venue, capacity_text = event
        capacity = int(capacity_text)
        registered = counts.get(event_id, 0)
        print(f"{event_id:<8} {name[:23]:<24} {date:<12} {time_slot[:21]:<22} {venue[:17]:<18} {capacity:>8} {registered:>6} {max(capacity-registered, 0):>6}")


def add_event():
    print("\n--- Add a New College Event ---")
    name = input("Enter Event Name: ").strip()
    date = input("Enter Date (YYYY-MM-DD): ").strip()
    time_slot = input("Enter Time Slot (e.g., 10:00 AM - 12:00 PM): ").strip()
    venue = input("Enter Venue: ").strip()
    if not all((name, date, time_slot, venue)):
        print("Error: Event name, date, time slot and venue cannot be empty.")
        return
    try:
        max_seats = int(input("Enter Maximum Seats: ").strip())
        if max_seats <= 0:
            raise ValueError
    except ValueError:
        print("Invalid seat count. Please enter a positive whole number.")
        return
    events = load_events()
    for event in events:
        if (event[2].casefold() == date.casefold() and
            event[3].casefold() == time_slot.casefold() and
            event[4].casefold() == venue.casefold()):
            print(f"Conflict Detected! '{event[1]}' ({event[0]}) is already scheduled at {venue} on {date} during {time_slot}.")
            print("Event was NOT added.")
            return
    event_id = next_id(events, 0, "E", 101)
    save_event([event_id, name, date, time_slot, venue, str(max_seats)])
    print(f"Success! Event added with Event ID: {event_id}")


def register_student():
    print("\n--- Register a Student for an Event ---")
    event_id = input("Enter Event ID to register for: ").strip().upper()
    events, registrations = load_events(), load_registrations()
    event = next((item for item in events if item[0].upper() == event_id), None)
    if event is None:
        print("Event ID was not found.")
        return
    counts = event_registration_counts(registrations)
    if counts.get(event_id, 0) >= int(event[5]):
        print("This event is full. Registration cannot be completed.")
        return
    student_name = input("Enter Student Full Name: ").strip()
    enrollment_no = input("Enter Enrollment Number: ").strip().upper()
    if not student_name or not enrollment_no:
        print("Student name and enrollment number cannot be empty.")
        return
    for row in registrations:
        if len(row) >= 4 and row[1].upper() == event_id and row[3].upper() == enrollment_no:
            print("This student is already registered for this event.")
            return
    reg_id = next_id(registrations, 0, "R", 1001)
    save_registration([reg_id, event_id, student_name, enrollment_no, "Not Marked"])
    print(f"Success! {student_name} ({enrollment_no}) registered for '{event[1]}'.")
    print(f"Registration ID: {reg_id}")


def view_registrations():
    registrations = load_registrations()
    if not registrations:
        print("\nNo student registrations have been recorded yet.")
        return
    event_filter = input("Enter an Event ID to filter, or press Enter to view all: ").strip().upper()
    matching = [row for row in registrations if not event_filter or (len(row) >= 5 and row[1].upper() == event_filter)]
    if not matching:
        print("No registrations found for that Event ID.")
        return
    print("\n--- Student Registrations ---")
    print(f"{'Reg ID':<10} {'Event ID':<10} {'Student Name':<25} {'Enrollment No.':<20} {'Attendance':<12}")
    print("-" * 82)
    for row in matching:
        print(f"{row[0]:<10} {row[1]:<10} {row[2][:24]:<25} {row[3]:<20} {row[4]:<12}")


def mark_attendance():
    print("\n--- Mark Attendance ---")
    event_id = input("Enter Event ID: ").strip().upper()
    events, registrations = load_events(), load_registrations()
    event = next((item for item in events if item[0].upper() == event_id), None)
    if event is None:
        print("Event ID was not found.")
        return
    indexes = [i for i, row in enumerate(registrations) if len(row) >= 5 and row[1].upper() == event_id]
    if not indexes:
        print("There are no registrations for this event.")
        return
    print(f"\nMarking attendance for: {event[1]} ({event_id})")
    print("Enter 'P' for Present or 'A' for Absent.")
    for number, index in enumerate(indexes, start=1):
        row = registrations[index]
        while True:
            status = input(f"{number}. {row[2]} ({row[3]}) [Current: {row[4]}]: ").strip().upper()
            if status in ("P", "A"):
                registrations[index][4] = "Present" if status == "P" else "Absent"
                break
            print("Invalid input. Please enter P or A.")
    save_all_registrations(registrations)
    print("Attendance updated and saved to registrations.csv!")


def generate_event_report():
    events, registrations = load_events(), load_registrations()
    if not events:
        print("\nNo events are available for the summary report.")
        return
    reg_counts, present_counts = {}, {}
    total_present = 0
    for row in registrations:
        if len(row) < 5:
            continue
        event_id = row[1]
        reg_counts[event_id] = reg_counts.get(event_id, 0) + 1
        if row[4].strip().casefold() == "present":
            present_counts[event_id] = present_counts.get(event_id, 0) + 1
            total_present += 1
    total_registrations = len(registrations)
    overall_rate = total_present / total_registrations * 100 if total_registrations else 0
    print("\n" + "=" * 76)
    print("                    COLLEGE EVENT SUMMARY REPORT")
    print("=" * 76)
    print(f"Total Events Scheduled      : {len(events)}")
    print(f"Total Student Registrations : {total_registrations}")
    print(f"Total Marked Present        : {total_present}")
    print(f"Overall Attendance Rate     : {overall_rate:.2f}%")
    print("-" * 76)
    print(f"{'ID':<8} {'Event Name':<24} {'Reg/Cap':<10} {'Occupancy %':<13} {'Present':<9} {'Att. %':<9}")
    print("-" * 76)
    popular, best_turnout = None, None
    max_regs, max_rate = -1, -1.0
    for event in events:
        event_id, name, date, time_slot, venue, cap_text = event
        capacity = int(cap_text)
        registered, present = reg_counts.get(event_id, 0), present_counts.get(event_id, 0)
        occupancy = registered / capacity * 100 if capacity else 0
        attendance_rate = present / registered * 100 if registered else 0
        print(f"{event_id:<8} {name[:23]:<24} {registered}/{capacity:<8} {occupancy:<12.2f} {present:<9} {attendance_rate:<9.2f}")
        if registered > max_regs:
            max_regs, popular = registered, event
        if registered > 0 and attendance_rate > max_rate:
            max_rate, best_turnout = attendance_rate, event
    print("-" * 76)
    if popular:
        print(f"Most Popular Event          : {popular[1]} ({max_regs} registrations)")
    if best_turnout:
        print(f"Highest Attendance Rate     : {best_turnout[1]} ({max_rate:.2f}%)")
    else:
        print("Highest Attendance Rate     : No registrations yet")
    print("=" * 76)
    print("Note: Attendance % = Present registrations / all registrations for that event.")


def main():
    initialize_files()
    while True:
        print("\n" + "=" * 50)
        print("       COLLEGE EVENT MANAGEMENT SYSTEM")
        print("=" * 50)
        print("1. View Available College Events")
        print("2. Add a New Event")
        print("3. Register a Student for an Event")
        print("4. View Registrations")
        print("5. Mark Attendance")
        print("6. Generate Event Summary Report")
        print("7. Exit")
        print("-" * 50)
        choice = input("Enter your choice (1-7): ").strip()
        if choice == "1":
            view_events()
        elif choice == "2":
            add_event()
        elif choice == "3":
            register_student()
        elif choice == "4":
            view_registrations()
        elif choice == "5":
            mark_attendance()
        elif choice == "6":
            generate_event_report()
        elif choice == "7":
            print("Thank you for using the College Event Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
