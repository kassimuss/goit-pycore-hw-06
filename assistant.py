from address_book import AddressBook, Record, Phone


def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError:
            return "Contact not found."
        except ValueError:
            return "Phone must have exactly 10 digits."
        except IndexError:
            return "Give me name and phone please."
    return inner


def parse_input(user_input: str):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


@input_error
def add_contact(args, book: AddressBook):
    name, phone = args
    record = book.find(name)
    if not record:
        record = Record(name)
        book.add_record(record)
    record.add_phone(Phone(phone))
    return "Contact added."


@input_error
def change_contact(args, book: AddressBook):
    name, new_phone = args
    record = book.find(name)
    if not record:
        raise KeyError
    if record.phones:
        record.edit_phone(record.phones[0].value, Phone(new_phone))
    else:
        record.add_phone(Phone(new_phone))
    return "Contact updated."


@input_error
def show_phone(args, book: AddressBook):
    name, = args
    record = book.find(name)
    if not record:
        raise KeyError
    return "; ".join(p.value for p in record.phones) if record.phones else ""


@input_error
def show_all(book: AddressBook):
    if not book.data:
        return ""
    return "\n".join(str(r) for r in book.data.values())


def main():
    book = AddressBook()
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)
        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, book))
        elif command == "change":
            print(change_contact(args, book))
        elif command == "phone":
            print(show_phone(args, book))
        elif command == "all":
            print(show_all(book))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
