from functions import add_contacts, print_contacts, update_contact, delete_contact

def main():
    print("Developer: Jose Mon, IT")
    print("Full Contact Management System\n")

    contacts = add_contacts()

    print("\n--- Initial Contact List ---")
    print_contacts(contacts)

    while True:
        action = input("\nChoose an action: add / update / delete / show / quit: ").lower()
        if action == "add":
            contacts.update(add_contacts())  # Add new contacts
        elif action == "update":
            update_contact(contacts)
        elif action == "delete":
            delete_contact(contacts)
        elif action == "show":
            print_contacts(contacts)
        elif action == "quit":
            break
        else:
            print("Invalid option.")

    print("\n--- Final Contact List ---")
    print_contacts(contacts)

if __name__ == "__main__":
    main()
