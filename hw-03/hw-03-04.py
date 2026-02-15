from datetime import datetime, timedelta

users = [
    {"name": "John Doe", "birthday": "2024.02.29"},
    {"name": "Jane Smith", "birthday": "1990.02.16"}
]

def get_upcoming_birthdays(users):

    today = datetime.today().date()
    greeting_list = []


    for user in users:
       
        birthday_this_year = datetime.strptime(user["birthday"],"%Y.%m.%d").date()
       
        try:
            birthday_this_year = birthday_this_year.replace(year=today.year)
        except ValueError:
            birthday_this_year = birthday_this_year.replace(year=today.year, day=28)
       
        if birthday_this_year < today:
          birthday_this_year = birthday_this_year.replace(year=today.year+1)
          
        days_until_birthday = (birthday_this_year - today).days

        if 0 <= days_until_birthday <= 7:
          
             if birthday_this_year.weekday() == 6:
                 greeting_date = birthday_this_year + timedelta(days=1)
          
             elif birthday_this_year.weekday() == 5:
                 greeting_date = birthday_this_year + timedelta(days=2)
             else:
                 greeting_date = birthday_this_year
        
             greeting_list.append({
                 "name": user["name"],
                 "congratulation_date": greeting_date.strftime("%Y.%m.%d")
             })
    
    return greeting_list

upcoming_birthdays = get_upcoming_birthdays(users)
print("Список привітань на цьому тижні:", upcoming_birthdays)
