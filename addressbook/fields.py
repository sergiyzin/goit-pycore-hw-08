from datetime import datetime

class Field:
    def __init__(self, value):
        #зберігаємо значення поля
        self.value = value

    def __str__(self):
        #повертаємо рядкове представлення значення
        return str(self.value)

class Name(Field):
    #успадковуємо Field 
    pass

class Phone(Field):
    def __init__(self, value):
        #перевіряємо номер телефону перед збереженням
        self._validate(value)
        super().__init__(value)

    @staticmethod
    def _validate(value):
        #перевіряємо, що це рядок саме з 10 цифр
        if not isinstance(value, str):
            raise ValueError("Phone must be a string")
        if not value.isdigit():
            raise ValueError("Phone must contain only digits")
        if len(value) != 10:
            raise ValueError("Phone must be exactly 10 digits")

class Birthday(Field):
    def __init__(self, value: str):
        #перевіряємо та перетворюємо у date
        try:
            dt = datetime.strptime(value, "%d.%m.%Y")
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")
        super().__init__(dt.date())
