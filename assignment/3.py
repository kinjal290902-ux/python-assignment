from datetime import date
dob = date(2004, 5, 15)
today = date.today()
difference = today - dob
print("Age in days:", difference.days)
years = difference.days // 365
months = (difference.days % 365) // 30
days = (difference.days % 365) % 30
print(f"Your Age: {years} years, {months} months, {days} days")