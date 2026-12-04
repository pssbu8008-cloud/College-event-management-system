# College Event Management System Using Python

> **Reconstructed implementation:** This is an AI-assisted reconstruction based on the features, CSV design, sample outputs, and execution guide in the team's project report. It is not claimed to be the original source file generated earlier.

A menu-driven Python program for managing college events, student registrations, attendance, and event summaries.

## Features

1. **View College Events** — displays event details, registered count, and remaining seats.
2. **Add a New Event** — validates a positive seat capacity and checks for an exact date/time-slot/venue clash.
3. **Register a Student** — checks the Event ID, available seats, and duplicate enrollment for the same event.
4. **View Registrations** — displays all registrations or filters by Event ID.
5. **Mark Attendance** — records `P` (Present) or `A` (Absent), re-prompts invalid input, and saves changes.
6. **Event Summary Report** — calculates seat occupancy, attendance percentages, the most popular event, and the highest attendance rate.
7. **Exit** — closes the menu.

## Requirements

- Python 3
- No third-party packages. The program uses Python's built-in `csv` module.

## Run

Open a terminal in this folder and run:

```bash
python college_event_manager.py
```

Or, on some systems:

```bash
python3 college_event_manager.py
```

The first run creates `events.csv` and `registrations.csv` with their column headers.

## CSV structure

`events.csv`:

```text
event_id,event_name,date,time_slot,venue,max_seats
```

`registrations.csv`:

```text
reg_id,event_id,student_name,enrollment_no,attendance
```

The two files are linked through `event_id`.

## Example workflow

1. Choose option 2 to add an event.
2. Choose option 3 to register a student.
3. Choose option 4 to view registrations.
4. Choose option 5 to mark attendance.
5. Choose option 6 to view the summary report.

Use fictional student details when testing or sharing sample data publicly.

## Team project and individual responsibility

The original report lists this as a collaborative team project. It assigns Parth (S26CSEU3051) the responsibilities of:

- `view_registrations()` — viewing all registrations or filtering by Event ID.
- `mark_attendance()` — recording Present/Absent status for students.
- Saving attendance updates to the CSV file.

This repository contains a reconstructed complete implementation of the report's documented project features. The responsibility above is reproduced from the report; it is not proof that every line in this reconstructed source was written by that team member.

## Implementation notes

- Event IDs begin at `E101`; registration IDs begin at `R1001`.
- Duplicate registration is checked using the same Event ID and enrollment number.
- Venue clashes are checked when date, time slot, and venue all match.
- Attendance rate is calculated as Present registrations divided by all registrations for that event. Unmarked and Absent registrations are not counted as Present.
- The original report's test table marked test cases as "Not yet executed". Run the program and verify the cases yourself before claiming testing is complete.

## Suggested manual checks

- First run creates both CSV files.
- A non-number or non-positive seat count is rejected.
- An event with the same date, time slot, and venue is rejected.
- An unknown Event ID cannot be registered for.
- Duplicate enrollment for the same event is rejected.
- An event at capacity rejects another registration.
- Attendance input other than P/A is rejected and requested again.
- Attendance changes remain saved after restarting the program.
- The report totals and percentages match the CSV records.
