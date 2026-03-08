from addressbook.record import Record

def main():
    #1.cтворюємо контакт
    r = Record("Bill")
    print("After create:", r)

    #2.додаємо валідний номер телефону
    r.add_phone("0123456789")
    print("After add phone:", r)

    #3.додаємо дн
    r.add_birthday("01.01.2000")
    print("After add birthday:", r)

    #4.міняємо номер телефону
    r.edit_phone("0123456789", "1234567890")
    print("After edit phone:", r)

    #5.пробуємо видалити номер телефону
    r.remove_phone("1234567890")
    print("After remove phone:", r)

    #6.невалідна дата -> має кинути ValueError
    try:
        r.add_birthday("32.13.2000")
    except ValueError as e:
        print("Invalid birthday test OK:", e)

if __name__ == "__main__":
    main()
