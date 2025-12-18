# -*- coding: utf-8 -*-
import time
from calendar import isleap

def is_leap_year(year):
    """Determine if a year is a leap year."""
    return isleap(year)

def days_in_month(month, leap_year):
    """Return the number of days in a given month of a given year."""
    if month in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif month in [4, 6, 9, 11]:
        return 30
    elif month == 2:
        return 29 if leap_year else 28

def calculate_age_in_days(age, current_year, current_month, current_day):
    """Calculate the total number of days based on age and current date."""
    total_days = 0

    # Calculate days for complete years
    for year in range(current_year - age, current_year):
        total_days += 366 if is_leap_year(year) else 365

    # Calculate days for months in the current year up to the current month
    for month in range(1, current_month):
        total_days += days_in_month(month, is_leap_year(current_year))

    # Add days of the current month
    total_days += current_day

    return total_days

def main():
    # Get user input
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))

    # Get current date
    current_time = time.localtime()
    current_year = current_time.tm_year
    current_month = current_time.tm_mon
    current_day = current_time.tm_mday

    # Calculate total months and days
    total_months = age * 12 + current_month
    total_days = calculate_age_in_days(age, current_year, current_month, current_day)

    # Print results
    print(f"{name}'s age is {age} years or {total_months} months or {total_days} days")

if __name__ == "__main__":
    main()
