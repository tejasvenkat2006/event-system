import mysql.connector

# CONNECT DATABASE
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="S@ndy107",
    database="event_db"
)

cursor = db.cursor()

# FUNCTIONS

def add_participant():
    name = input("Enter Name: ")
    email = input("Enter Email: ")
    phone = input("Enter Phone: ")

    query = "INSERT INTO participants (name, email, phone) VALUES (%s, %s, %s)"
    cursor.execute(query, (name, email, phone))
    db.commit()
    print("Participant added successfully!\n")


def add_event():
    name = input("Enter Event Name: ")
    date = input("Enter Date (YYYY-MM-DD): ")
    location = input("Enter Location: ")

    query = "INSERT INTO events (name, date, location) VALUES (%s, %s, %s)"
    cursor.execute(query, (name, date, location))
    db.commit()
    print("Event added successfully!\n")


def register():
    pid = input("Enter Participant ID: ")
    eid = input("Enter Event ID: ")

    query = "INSERT INTO registrations (participant_id, event_id) VALUES (%s, %s)"
    cursor.execute(query, (pid, eid))
    db.commit()
    print("Registration successful!\n")


def add_payment():
    pid = input("Enter Participant ID: ")
    amount = input("Enter Amount: ")
    date = input("Enter Payment Date (YYYY-MM-DD): ")

    query = "INSERT INTO payments (participant_id, amount, payment_date) VALUES (%s, %s, %s)"
    cursor.execute(query, (pid, amount, date))
    db.commit()
    print("Payment recorded!\n")


def view_participants():
    cursor.execute("SELECT * FROM participants ORDER BY id DESC LIMIT 1")
    row = cursor.fetchone()

    print("\nLatest Participant:")
    print("----------------------------------")
    print(row)


def view_events():
    cursor.execute("SELECT * FROM events ORDER BY id DESC LIMIT 1")
    row = cursor.fetchone()

    print("\nLatest Event:")
    print("----------------------------------")
    print(f"ID: {row[0]}")
    print(f"Name: {row[1]}")
    print(f"Date: {row[2]}")
    print(f"Location: {row[3]}")


def view_registrations():
    cursor.execute("""
    SELECT p.name, e.name
    FROM registrations r
    JOIN participants p ON r.participant_id = p.id
    JOIN events e ON r.event_id = e.id
    ORDER BY r.id DESC LIMIT 1
    """)

    row = cursor.fetchone()

    print("\nLatest Registration:")
    print("----------------------------------")
    print(f"Participant: {row[0]}")
    print(f"Event: {row[1]}")


# MAIN MENU
while True:
    print("\n===== EVENT MANAGEMENT SYSTEM =====")
    print("1. Add Participant")
    print("2. Add Event")
    print("3. Register for Event")
    print("4. Add Payment")
    print("5. View Participants")
    print("6. View Events")
    print("7. View Registrations")
    print("8. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        add_participant()
    elif choice == '2':
        add_event()
    elif choice == '3':
        register()
    elif choice == '4':
        add_payment()
    elif choice == '5':
        view_participants()
    elif choice == '6':
        view_events()
    elif choice == '7':
        view_registrations()
    elif choice == '8':
        print("Exiting program...")
        break
    else:
        print("Invalid choice!")