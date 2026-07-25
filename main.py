from datetime import datetime

input_date = input("Введіть дату (РРРР-ММ-ДД): ")

def get_days_from_today(date):
  
    try:
    
        input_date = datetime.strptime(date, "%Y-%m-%d").date()

        today = datetime.today().date()

        differnce = today - input_date

        return differnce.days

    except ValueError:
        return "Неправильний формат дати. Використовуйте формат РРРР-ММ-ДД."


print(get_days_from_today(input_date))