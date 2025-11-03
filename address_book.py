from collections import UserDict


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        v = str(value)
        if not (v.isdigit() and len(v) == 10):
            raise ValueError("Phone must have exactly 10 digits")
        super().__init__(v)


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

    def add_phone(self, phone):
        p = phone if isinstance(phone, Phone) else Phone(phone)
        self.phones.append(p)

    def remove_phone(self, phone):
        v = phone.value if isinstance(phone, Phone) else str(phone)
        for i, p in enumerate(self.phones):
            if p.value == v:
                self.phones.pop(i)
                return True
        return False

    def edit_phone(self, old_phone, new_phone):
        old_v = old_phone.value if isinstance(old_phone, Phone) else str(old_phone)
        new_p = new_phone if isinstance(new_phone, Phone) else Phone(new_phone)
        for i, p in enumerate(self.phones):
            if p.value == old_v:
                self.phones[i] = new_p
                return True
        return False

    def find_phone(self, phone):
        v = phone.value if isinstance(phone, Phone) else str(phone)
        for p in self.phones:
            if p.value == v:
                return p.value
        return None


class AddressBook(UserDict):
    def add_record(self, record: Record):
        self.data[record.name.value] = record

    def find(self, name: str):
        return self.data.get(name)

    def delete(self, name: str):
        if name in self.data:
            del self.data[name]
            return True
        return False
