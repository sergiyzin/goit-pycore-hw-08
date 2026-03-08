from collections import UserDict
from datetime import date, timedelta
from .record import Record

class AddressBook(UserDict):
    def add_record(self, record: Record):
        #ключем буде ім'я контакту (рядок)
        self.data[record.name.value] = record

    def find(self, name: str):
        #повертаємо Record / None
        return self.data.get(name)

    def delete(self, name: str):
        #видаляємо запис, якщо такий є
        if name in self.data:
            del self.data[name]

    def get_upcoming_birthdays(self):
        today = date.today()
        end_date = today + timedelta(days=7)
        result = []

        for record in self.data.values():
            if record.birthday is None:
                continue

            bday = record.birthday.value  #тут date без року і день народження в поточному році
            this_year_bday = bday.replace(year=today.year)

            #якщо дн в цьому році вже минув, то переносимо на наступний
            if this_year_bday < today:
                this_year_bday = this_year_bday.replace(year=today.year + 1)

            #якщо день народження буде в наступні 7 днів
            if today <= this_year_bday <= end_date:
                #0 = Monday, 6 = Sunday
                weekday = this_year_bday.weekday()  
                congratulation_date = this_year_bday

                #якщо припадає на вихідні, то переносимо на понеділок
                #Saturday
                if weekday == 5:  
                    congratulation_date += timedelta(days=2)
                #Sunday
                elif weekday == 6:  
                    congratulation_date += timedelta(days=1)

                result.append(
                    f"{congratulation_date.strftime('%d.%m.%Y')}: {record.name.value}"
                )

        #можна повертати % список за датою
        result.sort()
        return result