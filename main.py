from MyAssistant import MyPersonalAssistance as MPA
from MyAssistant import ABook

if __name__ == "__main__":
    # Створення нової адресної книги
    book = ABook.AddressBook()

    # Створення запису для John
    john_record = ABook.Record("John")
    john_record.add_phone("0123456789")
    john_record.add_phone("0555555555")

    # Додавання запису John до адресної книги
    book.add_record(john_record)

    # Створення та додавання нового запису для Jane
    jane_record = ABook.Record("Jane")
    jane_record.add_phone("0987654321")
    book.add_record(jane_record)

    # Виведення всіх записів у книзі
    for name, record in book.data.items():
        print(record)

    # Знаходження та редагування телефону для John
    john = book.find("John")
    john.edit_phone("0123456789", "0111222333")

    print(john)  # Виведення: Contact name: John, phones: 0111222333; 0555555555

    # Пошук конкретного телефону в записі John
    found_phone = john.find_phone("0555555555")
    print(f"{john.name}: {found_phone}")  # Виведення: 0555555555

    # Видалення запису Jane
    book.delete("Jane")

    # Виведення всіх записів у книзі, що залишилися після видалення
    for name, record in book.data.items():
        print(record)

    print("\n--- Running Assistant Bot ---\n")
    assistant = MPA.main()
