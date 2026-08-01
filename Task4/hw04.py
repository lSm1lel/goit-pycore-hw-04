def parse_input(user_input):
    command, *args = user_input.split()
    command = command.lower()
    return command, args


def add_contact(args, contacts):
    name = args[0]
    phone = args[1]
    contacts[name] = phone
    return "Contact added."


def change_contact(args, contacts):
    name = args[0]
    phone = args[1]

    if name in contacts:
        contacts[name] = phone
        return "Contact updated."

    return "Contact not found."


def show_phone(args, contacts):
    name = args[0]

    if name in contacts:
        return contacts[name]

    return "Contact not found."


def show_all(contacts):
    text = ""

    for name in contacts:
        text += name + ": " + contacts[name] + "\n"

    if text == "":
        return "No contacts."

    return text


def handle_command(command, args, contacts):
    if command == "hello":
        return "How can I help you?"

    if command == "add":
        return add_contact(args, contacts)

    if command == "change":
        return change_contact(args, contacts)

    if command == "phone":
        return show_phone(args, contacts)

    if command == "all":
        return show_all(contacts)

    return "Invalid command."


def main():
    contacts = {}

    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")

        command, args = parse_input(user_input)

        if command == "close" or command == "exit":
            print("Good bye!")
            break

        print(handle_command(command, args, contacts))


if __name__ == "__main__":
    main()