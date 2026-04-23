a = int(input())
years = a/365
remaining_days = a%365
weeks = remaining_days/7
days = remaining_days%7
print(int(years))
print(int(weeks))
print(int(days))