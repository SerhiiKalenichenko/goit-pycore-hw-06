from collections import UserDict
import re


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    def __init__(self, value):
        value = str(value).strip()
        if not value:
            raise ValueError("Ім'я не може бути порожнім.")
        super().__init__(value)


class Phone(Field):
    _re10 = re.compile(r"^\d{10}$")

    def __init__(self, value):
        normalized = str(value).strip()
        if not self._re10.match(normalized):
            raise ValueError("Номер телефону має містити рівно 10 цифр.")
        super().__init__(normalized)

    def __eq__(self, other):
        if isinstance(other, Phone):
            return self.value == other.value
        if isinstance(other, str):
            return self.value == other.strip()
        return False

    def __hash__(self):
        return hash(self.value)


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        ph = phone if isinstance(phone, Phone) else Phone(phone)
        if ph not in self.phones:
            self.phones.append(ph)

    def remove_phone(self, phone):
        target = phone if isinstance(phone, Phone) else Phone(phone)
        for i, ph in enumerate(self.phones):
            if ph == target:
                self.phones.pop(i)
                return True
        return False

    def edit_phone(self, old_phone, new_phone):
        new_ph = new_phone if isinstance(new_phone, Phone) else Phone(new_phone)
        for i, ph in enumerate(self.phones):
            if ph == (old_phone if isinstance(old_phone, Phone) else str(old_phone).strip()):
                if new_ph in self.phones and self.phones[i] != new_ph:
                    self.phones.pop(i)
                else:
                    self.phones[i] = new_ph
                return True
        return False

    def find_phone(self, phone):
        target = phone if isinstance(phone, Phone) else str(phone).strip()
        for ph in self.phones:
            if ph == target:
                return ph
        return None

    def __str__(self):
        phones_str = "; ".join(p.value for p in self.phones) if self.phones else "—"
        return f"Contact name: {self.name.value}, phones: {phones_str}"


class AddressBook(UserDict):
    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(str(name).strip())

    def delete(self, name):
        key = str(name).strip()
        if key in self.data:
            del self.data[key]
            return True
        return False


if __name__ == "__main__":
    book = AddressBook()

    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")
    book.add_record(john_record)

    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    for name, record in book.data.items():
        print(record)

    john = book.find("John")
    if john:
        john.edit_phone("1234567890", "1112223333")
        print(john)
        found_phone = john.find_phone("5555555555")
        print(f"{john.name.value}: {found_phone}")

    book.delete("Jane")
