def parse_input(user_input):
    parts = user_input.split()

    if len(parts) == 0:
        return "", []

    command = parts[0].lower()
    args = parts[1:]

    return command, args


def add_contact(args, contacts):
    if len(args) != 2:
        return "Invalid command."

    name = args[0]
    phone = args[1]

    contacts[name] = phone
    return "Contact added."


def change_contact(args, contacts):
    if len(args) != 2:
        return "Invalid command."

    name = args[0]
    phone = args[1]

    if name in contacts:
        contacts[name] = phone
        return "Contact updated."

    return "Contact not found."


def show_phone(args, contacts):
    if len(args) != 1:
        return "Invalid command."

    name = args[0]

    if name in contacts:
        return contacts[name]

    return "Contact not found."


def show_all(args, contacts):
    if len(args) != 0:
        return "Invalid command."

    if len(contacts) == 0:
        return "No contacts."

    text = ""

    for name in contacts:
        text += name + ": " + contacts[name] + "\n"

    return text.strip()


def handle_command(command, args, contacts):
    if command == "hello":
        if len(args) != 0:
            return "Invalid command."

        return "How can I help you?"

    if command == "add":
        return add_contact(args, contacts)

    if command == "change":
        return change_contact(args, contacts)

    if command == "phone":
        return show_phone(args, contacts)

    if command == "all":
        return show_all(args, contacts)

    return "Invalid command."


def main():
    contacts = {}

    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command == "close" or command == "exit":
            if len(args) == 0:
                print("Good bye!")
                break

            print("Invalid command.")
            continue

        print(handle_command(command, args, contacts))


if __name__ == "__main__":
    main()
