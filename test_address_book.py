from addressbook.address_book import AddressBook
from addressbook.record import Record

def main():
    book = AddressBook()

    r1 = Record("Bill")
    r1.add_phone("0123456789")
    r1.add_birthday("01.01.2000")
    book.add_record(r1)

    print("All records in book:")
    for name, record in book.data.items():
        print(name, "->", record)

    print("\nUpcoming birthdays:")
    for item in book.get_upcoming_birthdays():
        print(item)

if __name__ == "__main__":
    main()
