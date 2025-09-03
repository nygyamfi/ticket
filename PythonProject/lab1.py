def get_attendee_info():
    print("Welcome to attendee registration!")
    name = input("Enter your name: ").strip().upper()

    while True:
        try:
            age = int(input("Enter your age: "))
            break
        except ValueError:
            print("Invalid age. Please enter a valid age.")

    while True:
        ticket_type = input("Enter ticket type (VIP/Regular): ").strip().upper()
        if ticket_type in ["VIP", "REGULAR"]:
            break
        else:
            print("Invalid ticket type. Please enter either 'VIP' or 'Regular'.")
    storage = {
        "Name": name,
        "Age": age,
        "Ticket Type": ticket_type
    }
    return storage

def assign_zone(age, ticket_type):
    if age < 18 and ticket_type == "REGULAR":
        seat = "Youth Zone"
    elif age >= 18 and ticket_type == "REGULAR":
        seat = "Standard Zone"
    else:
        seat = "VIP Zone"
    return seat

attendees = []

def store_attendee(data):
    attendees.append(data)

def print_summary():
    print("Your attendee registration information:")
    for person in attendees:
        seat = assign_zone(person["Age"], person["Ticket Type"])
        print(f"{person['Name']} ({person['Age']} yrs) - {person['Ticket Type']} → {seat}")


def zone_summary():
    vip_count = 0
    youth_count = 0
    standard_count = 0

    for person in attendees:
        seat = assign_zone(person["Age"], person["Ticket Type"])
        if seat == "VIP Zone":
            vip_count += 1
        elif seat == "Youth Zone":
            youth_count += 1
        elif seat == "Standard Zone":
            standard_count += 1

    print(f"Total VIP attendees: {vip_count}")
    print(f"Total Youth attendees: {youth_count}")
    print(f"Total Standard attendees: {standard_count}")

def average_age():
    if not attendees:
        return 0
    total_age = sum(person["Age"] for person in attendees)
    return total_age / len(attendees)

def print_detailed_summary():
    print("--- Event Summary ---")
    zone_summary()
    avg = average_age()
    print(f"Average age of attendees: {avg:.1f}")

def main():
    while True:
        attendee = get_attendee_info()
        if attendee:
            store_attendee(attendee)
        more = input("Add another attendee? (yes/no): ").strip().lower()
        if more != "yes":
            break
    print_summary()
    print_detailed_summary()


main()