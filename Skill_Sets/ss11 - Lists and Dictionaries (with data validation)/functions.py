def is_valid_email(email):
    return "@" in email and "." in email

def add_contacts():
    contacts = {}
    while True:
        email = input("Enter email (-1 to stop): ").strip()
        if email == "-1":
            break
        if not is_valid_email(email):
            print("Invalid email format. Try again.")
            continue
        if email in contacts:
            print("Email already exists. Use update option.")
            continue
        first = input("Enter first name: ").strip()
        last = input("Enter last name: ").strip()
        phone = input("Enter phone number: ").strip()
        contacts[email] = {
            'first': first,
            'last': last,
            'phone': phone
        }
    return contacts

def print_contacts(contacts):
    if not contacts:
        print("No contacts to display.")
    for email, info in contacts.items():
        print(f"{info['first']} {info['last']} ({email}), phone: {info['phone']}")

def update_contact(contacts):
    email = input("Enter email to update: ").strip()
    if email in contacts:
        print("Leave any field blank to keep current value.")
        new_first = input(f"New first name (current: {contacts[email]['first']}): ").strip()
        new_last = input(f"New last name (current: {contacts[email]['last']}): ").strip()
        new_phone = input(f"New phone (current: {contacts[email]['phone']}): ").strip()

        if new_first:
            contacts[email]['first'] = new_first
        if new_last:
            contacts[email]['last'] = new_last
        if new_phone:
            contacts[email]['phone'] = new_phone
        print("Contact updated.")
    else:
        print("Contact not found.")

def delete_contact(contacts):
    email = input("Enter email to delete: ").strip()
    if email in contacts:
        del contacts[email]
        print("Contact deleted.")
    else:
        print("Contact not found.")
