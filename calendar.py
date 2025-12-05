import calendar

print("1. Show month calendar")
print("2. Show full year calendar")

choice = int(input("Enter choice: "))

if choice == 1:
    year = int(input("Enter year: "))
    month = int(input("Enter month: "))
    print(calendar.month(year, month))

elif choice == 2:
    year = int(input("Enter year: "))
    print(calendar.calendar(year))

else:
    print("Invalid choice")
