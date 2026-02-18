from collections import UserDict
import re
from colorama import init, Fore


def normalize_phone(phone_number: str) -> str:
    """Нормалізувати номер телефону та додати префікс +38.

    Args:
        phone_number: Телефонний номер з будь-якими символами

    Returns:
        Нормалізований номер у форматі +38XXXXXXXXXX

    Raises:
        ValueError: Якщо не вдалося виділити 10-значний номер
    """
    pattern = r'\d+'
    ph = ''.join(re.findall(pattern, phone_number))
    if len(ph) == 9:
        ph = '380' + ph
    if len(ph) == 10 and ph.startswith('0'):
        ph = '38' + ph
    if len(ph) != 12:
        raise ValueError(f'unable to extract phone number => {phone_number}')
    return f"+{ph}"


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        super().__init__(normalize_phone(value))

    def change_phone(self, value):
        self.value = normalize_phone(value)


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def __str__(self):
        init(autoreset=True)
        return f"Contact name: {Fore.BLUE}{self.name.value}{Fore.RESET}, phones: {Fore.GREEN}{'; '.join(p.value for p in self.phones)}{Fore.RESET}"

    def find_phone(self, phone: str) -> Phone | None:
        """
        Пошук телефону в записі.
        Args:
            phone: Номер телефону для пошуку
        Returns:
            Знайдений об'єкт Phone або None, якщо не знайдено
        """
        try:
            phone = normalize_phone(phone)
            for p in self.phones:
                if p.value == phone:
                    return p
        except:
            return None

    def add_phone(self, phone: str):
        """
        Додайте новий номер телефону до запису, якщо такого номеру не ще немає.
        Args:
            phone: Номер телефону для додавання
        """
        try:
            if self.find_phone(phone) is None:
                self.phones.append(Phone(phone))
        except:
            pass

    def edit_phone(self, current_phone: str, new_phone: str):
        """""
        Змінити існуючий номер телефону на новий.
        Args:
            current_phone: Поточний номер телефону для заміни
            new_phone: Новий номер телефону
        """
        try:
            p = self.find_phone(current_phone)
            if p:
                p.change_phone(new_phone)
        except:
            pass

    def remove_phone(self, phone: str):
        try:
            self.phones.remove(self.find_phone(phone))
        except:
            pass


class AddressBook(UserDict):
    def __init__(self):
        self.data = {}

    def add_record(self, record: Record):
        """Додайте запис до адресної книги.
        Args:
            record: Об'єкт Record для додавання
        Raises:
            IndexError: Якщо контакт з таким ім'ям вже існує
        """
        n = str.lower(record.name.value).strip()
        r = self.find(n)
        if r:
            raise IndexError(f"Contact '{record.name.value}' already exists.")
        self.data[n] = record

    def find(self, name: str) -> Record | None:
        """
        Знаходить запис за ім'ям.
        Args:
            name: Ім'я контакту для пошуку
        Returns:
            Знайдений об'єкт Record або None, якщо не знайдено
        """
        return self.data.get(str.lower(name).strip())

    def change_phone(self, name: str, current_phone: str, new_phone: str):
        """Змінює номер телефону для існуючого контакту.
        Args:
            name: Ім'я контакту для зміни
            current_phone: Поточний номер телефону для заміни
            new_phone: Новий номер телефону
        Raises:
            KeyError: Якщо контакт з таким ім'ям не знайдено
            ValueError: Якщо поточний номер телефону не знайдено в записі контакту
        """
        record = self.find(name)
        if not record:
            raise KeyError(f"Contact '{name}' not found.")
        if not record.find_phone(current_phone):
            raise ValueError(f"Phone '{current_phone}' not found for contact '{name}'.")
        record.edit_phone(current_phone, new_phone)

    def delete(self, name: str):
        """Видаляє запис з адресної книги за ім'ям.
        Args:
            name: Ім'я контакту для видалення
        Raises:
            KeyError: Якщо контакт з таким ім'ям не знайдено
        """
        self.data.pop(str.lower(name).strip())
