import sqlite3
from datetime import date, datetime

def makeTable():
    conn = sqlite3.connect("my_database.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assignments(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT NOT NULL,
            assignment_name TEXT NOT NULL,
            due_date TEXT NOT NULL,
            grade INTEGER,
            completed INTEGER DEFAULT 0
        )
    """)
    conn.commit()
    return conn, cursor


def get_non_empty_input(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty!")


def add_assignment(conn, cursor):
    subject = get_non_empty_input("Enter Subject: ")
    assignment_name = get_non_empty_input("Enter Assignment Name: ")
    while True:
        due_date = input("Enter due date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid format! Please use YYYY-MM-DD (e.g., 2026-12-05).")

    cursor.execute(
        "INSERT INTO assignments (subject, assignment_name, due_date) VALUES (?, ?, ?)",
        (subject, assignment_name, due_date),
    )
    conn.commit()
    print("Assignment added!")


def view_assignments(cursor):
    cursor.execute(
        "SELECT id, subject, assignment_name, due_date FROM assignments WHERE completed = 0 ORDER BY due_date ASC"
    )
    rows = cursor.fetchall()
    if not rows:
        print("No assignments!")
        return False

    today = date.today().isoformat()
    print("\nAssignments:")
    for row in rows:
        status = " [OVERDUE]" if row[3] < today else ""
        print(
            f"ID: {row[0]} | Subject: {row[1]} | Assignment: {row[2]} | Due: {row[3]}{status}"
        )
    return True


def remove_assignment(conn, cursor):
    if not view_assignments(cursor):
        return
    try:
        remove = int(input("\nEnter the id of which assignment you want to remove: "))
        cursor.execute("DELETE FROM assignments WHERE id = ?", (remove,))
        if cursor.rowcount == 0:
            print("No assignment found with that ID.")
        else:
            conn.commit()
            print("Assignment removed!")
    except ValueError:
        print("Please enter a valid ID.")


def complete_assignment(conn, cursor):
    if not view_assignments(cursor):
        return
    try:
        complete_id = int(
            input("\nEnter the id of which assignment you want to complete: ")
        )
        grade_input = input("Enter grade (or enter skip to skip): ").strip()
        grade = (
            None
            if grade_input.lower() == "skip" or not grade_input
            else int(grade_input)
        )

        cursor.execute(
            "UPDATE assignments SET completed = 1, grade = ? WHERE id = ? AND completed = 0",
            (grade, complete_id),
        )
        if cursor.rowcount == 0:
            print("No active assignment found with that ID.")
        else:
            conn.commit()
            print("Assignment marked as completed!")
    except ValueError:
        print("Enter a valid grade or id!")

def view_grade(cursor):
    grades = []
    cursor.execute(
        "SELECT grade FROM assignments WHERE completed = 1"
    )
    rows = cursor.fetchall()
    for row in rows:
        if row[0] is not None:
            grades.append(row[0])
    if grades:
        average_grade = average = sum(grades) / len(grades)
        print(f"Average grade {average_grade}")
    else:
        print("No valid grades")
 
def reset(conn, cursor):
    reset_choice = input("Are you sure you want to reset everything?(yes / no): ").strip().lower()
    if reset_choice == "yes":
        cursor.execute("DELETE FROM assignments")
        cursor.execute("DELETE FROM sqlite_sequence WHERE name='assignments'")
        conn.commit()
        print("All assignments cleared!")
    else:
        print("Reset canceled!")

def main(conn, cursor):
    print("The assignment tracker | By: Cyber")
    while True:
        print("\n1. Add | 2. View | 3. Remove | 4. Complete | 5. Grade average | 6. Reset all | 7. Exit")
        try:
            choice = int(input("Select an option (integers only!): "))
            if choice == 1:
                add_assignment(conn, cursor)
            elif choice == 2:
                view_assignments(cursor)
            elif choice == 3:
                remove_assignment(conn, cursor)
            elif choice == 4:
                complete_assignment(conn, cursor)
            elif choice == 5:
                view_grade(cursor)
            elif choice == 6:
                reset(conn, cursor)
            elif choice == 7:
                break
            
            else:
                print("Please enter a number between 1 and 5.")
        except ValueError:
            print("Please enter a valid integer!")
    conn.close()


if __name__ == "__main__":
    conn, cursor = makeTable()
    main(conn, cursor)
