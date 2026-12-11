

def main():
    print("Welcome to Mr. Gallo's fantastic birth-o-meter!")
    print()
    print("All you have to do is enter your birthday, and it will tell you")
    print("the day of the week on which you were born.")
    print()
    print("Some automatic tests....")
    print(f"12 10 2003 => {weekday(12, 10, 2003)}")  # Wednesday, December 10, 2003
    print(f"2 13 1976 => {weekday(2, 13, 1976)}")  # Friday, February 13, 1976
    print(f"2 13 1977 => {weekday(2, 13, 1977)}")  # Sunday, February 13, 1977
    print(f"7 2 1974 => {weekday(7, 2, 1974)}")  # Tuesday, July 2, 1974
    print(f"1 15 2003 => {weekday(1, 15, 2003)}")  # Wednesday, January 15, 2003
    print(f"10 13 2000 => {weekday(10, 13, 2000)}")  # Friday, October 13, 2000

    print("Now it's your turn!  What's your birthday?")
    print("Birth date (mm dd yyyy): ")
    mm = int(input("mm: "))
    dd = int(input("dd: "))
    yyyy = int(input("yyyy: "))
    weekday_hello = weekday(mm, dd, yyyy)
    print(f"\nYou were born on {weekday_hello}")

def month_offset(month: int) -> int:
    offsets = [1, 4, 4, 0, 2, 5, 0, 3, 6, 1, 4, 6]
    if month < 1 or month > 12:
        return -1
    else:
        result = offsets[month - 1] # subtract one to align with zero first indexing
        return result

def month_name(month: int) -> str:
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    if month > 12 or month < 0:
        return "error"
    else:
        result = months[month - 1]
        return result

def weekday(mm: int, dd: int, yyyy: int) -> str:
    years_since_1900 = yyyy - 1900
    total = years_since_1900 // 4
    total += years_since_1900
    total += dd
    total -= 1
    total += month_offset(mm)
    if is_leap(yyyy):
        if mm == 1 or mm == 2:
            total -= 1
    remainder = total % 7

    day_name = weekday_name(remainder)

    date_string = f"{day_name}, {month_name(mm)} {dd}, {yyyy}"  # step 8

    return date_string


# paste your functions from month_name, weekday_name, and month_offset here

def weekday_name(weekday: int) -> str:
    weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    return weekdays[weekday - 1]


def is_leap(year: int) -> bool:
    # years which are evenly divisible by 4 are leap years,
    # but years divisible by 100 are not leap years,
    # though years divisible by 400 are leap years

    if year % 400 == 0:
        result = True
    elif year % 100 == 0:
        result = False
    elif year % 4 == 0:
        result = True
    else:
        result = False
    
    return result


if __name__ == "__main__":
    main()
