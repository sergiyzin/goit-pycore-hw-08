import pickle
from addressbook import AddressBook, Record

def save_data(book, filename="addressbook.pkl"):
    with open(filename, "wb") as f:
        pickle.dump(book, f)

def load_data(filename="addressbook.pkl"):
    try:
        with open(filename, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return AddressBook()  #нова адресна книга, якщо файл не знайдено

def input_error(func): 
#func - це будь-яка функція-обробник;

    def inner(*args, **kwargs):
        try:
            #Виконуємо оригінальну функцію
            return func(*args, **kwargs)
        except KeyError:
            #Якщо в словнику немає ключа (ім'я контакту)
            return "Contact not found."
        except ValueError:
            #Якщо не вистачає аргументів, або є зайві
            return "Give me name and phone please."
        except IndexError:
            #Якщо список аргументів пустий, а ми беремо щось звідти
            return "Enter user name."
    return inner


def parse_input(user_input):
    #Розбираємо рядок на команду і список аргументів + розбиваємо по пробілам
    parts = user_input.split()
    if not parts:
        #Якщо юзер натискає Enter
        return "", []
    cmd = parts[0].strip().lower()  #перше слово, це команда в нижньому регістру. І решта слів - це аргументи
    args = parts[1:] 
    return cmd, args


@input_error
def add_contact(args, book):
    # add name phone, ми додаємо новий контакт. Перевіряємо, щоб ми отримали два аргументи
    if len(args) != 2:
        # якщо не отримали, то кидаємо ValueError -> його зловить декоратор
        raise ValueError

    name, phone = args

    # пробуємо знайти існуючий запис у книзі
    record = book.find(name)

    if record is None:
        # Якщо такого імені ще немає - створюємо новий Record
        record = Record(name)
        # і додаємо запис до книги контактів
        book.add_record(record)

    # додаємо телефон до запису (спрацює валідація на 10 цифр)
    record.add_phone(phone)

    return "Contact added."


@input_error
#contacts -> book
def change_contact(args, book):
    #change name phone і змінюємо номер, якщо такий контакт дійсно існує
    #!= 2 -> 3
    if len(args) != 3:
        raise ValueError
    name, old_phone, new_phone = args
    record = book.find(name)
    if record is None:
        raise KeyError

    record.edit_phone(old_phone, new_phone)
    return "Contact updated."

    #old part def change_contact
    #name, phone = args
    #if name not in contacts:
    #    Якщо імені цього немає в словнику, то кидаємо KeyError
    #    raise KeyError
    #contacts[name] = phone


@input_error
#contacts -> book
def show_phone(args, book):
    #phone name і показуємо номер контакту
    if len(args) != 1:
        #Наприклад, взагалі, нічого не передали / передали 2 слова
        raise IndexError
    name = args[0]

    record = book.find(name)
    if record is None:
        raise KeyError
    
    #повертаємо всі телефони одним рядком
    phones_str = "; ".join(str(p) for p in record.phones)
    return phones_str if phones_str else "No phones."
    
    #old
    #if name not in contacts:
    #    raise KeyError
    #return contacts[name]


@input_error
#contacts -> book
def show_all(book):
    #all = показуємо всі контакти
    #contacts -> book
    if not book:
        return "No contacts."
    lines = []
    #book успадковує UserDict, тому ітерування по book.items()
    #phone -> record
    for name, record in book.items():
    #record -> це об'єкт Record, у нього є __str__
    #lines.append(f"{name}: {phone}")
        lines.append(str(record))
    #Склеюємо всі рядки в один текст через перенос рядку
    return "\n".join(lines)

@input_error
def add_birthday(args, book):
    if len(args) != 2:
        raise ValueError
    name, bday_str = args
    record = book.find(name)
    if record is None:
        record = Record(name)
        book.add_record(record)
    record.add_birthday(bday_str)
    return "Birthday added."


@input_error
def show_birthday(args, book):
    if len(args) != 1:
        raise ValueError
    name = args[0]
    record = book.find(name)
    if record is None or record.birthday is None:
        return "Birthday not found."
    return record.birthday.value.strftime("%d.%m.%Y")

@input_error
def birthdays(args, book):
    result = book.get_upcoming_birthdays()
    if not result:
        return "No upcoming birthdays."
    return "\n".join(result)

def main():
    #Головна функція -> тут живе словник контактів
    #contacts = {} -> вже замість словника використовуємо AddressBook
    #book = AddressBook()
    book = load_data()
    print("Welcome to the assistant bot!")

    #Цикл очікування команд
    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        #Команди для виходу
        if command in ["close", "exit"]:
            print("Good bye!")
            #перед виходом зберігаємо книгу
            save_data(book)
            break

        #Команда без аргументів
        elif command == "hello":
            print("How can I help you?")

        #Викликаємо наші handler-и. Всі вони загорнуті в декоратор input_error.
        elif command == "add":
            #contacts -> book
            print(add_contact(args, book))
        #тимчасово закоментовуємо, будемо переписувати вже потім, щоб перевірити add
        elif command == "change":
            print(change_contact(args, book))

        elif command == "phone":
            print(show_phone(args, book))

        elif command == "all":
            #show_all не потребує args, тільки contacts -> book
            print(show_all(book))

        elif command == "add-birthday":
            print(add_birthday(args, book))

        elif command == "show-birthday":
            print(show_birthday(args, book))

        elif command == "birthdays":
            print(birthdays(args, book))

        else:
            #Якщо команда не є відомою нам
            print("Invalid command.")


if __name__ == "__main__":
    main()