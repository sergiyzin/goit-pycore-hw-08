from .fields import Name, Phone, Birthday

class Record:
    def __init__(self, name: str):
        #зберігаємо ім'я як об'єкт Name
        self.name = Name(name)
        #список телефонів (об'єкти Phone)
        self.phones = []
        #додаємо ДН: об'єкт Birthday / None
        self.birthday = None

    def add_phone(self, phone: str):
        #створюємо Phone, якщо не валідний, то буде: ValueError
        phone_obj = Phone(phone)
        self.phones.append(phone_obj)

    def find_phone(self, phone: str):
        #шукаємо телефон у списку
        for phone_obj in self.phones:
            if phone_obj.value == phone:
                return phone_obj
        return None

    def remove_phone(self, phone: str):
        #видаляємо телефон, якщо знайшли
        phone_obj = self.find_phone(phone)
        if phone_obj:
            self.phones.remove(phone_obj)

    def edit_phone(self, old_phone: str, new_phone: str):
        #знаходимо старий номер
        phone_obj = self.find_phone(old_phone)
        if not phone_obj:
            raise ValueError("Phone not found")
        #перевіряємо новий номер
        new_phone_obj = Phone(new_phone)
        #оновлюємо значення
        phone_obj.value = new_phone_obj.value

    def add_birthday(self, value: str):
        #створюємо Birthday, а, якщо формат не валідний,то ValueError
        self.birthday = Birthday(value)

    def __str__(self):
        #повертаємо ім'я, всі телефони та день народження
        phones_str = "; ".join(str(p) for p in self.phones)
        bday_str = (
            self.birthday.value.strftime("%d.%m.%Y")
            if self.birthday
            else "N/A"
            )
        return (
            f"Contact name: {self.name.value}, "
            f"phones: {phones_str}, birthday: {bday_str}"
        )