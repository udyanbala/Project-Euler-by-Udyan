from datetime import date


def read_year(prompt: str) -> int:
    """Convert a given year string to an integer >= 1."""
    while True:
        raw_value = input(prompt).strip()
        try:
            year = int(raw_value)
        except ValueError:
            print(f"Invalid year: {raw_value}. Please enter a positive integer, e.g., 2027.")
            continue

        if year < 1:
            print(f"Invalid year: {year}. Please enter a positive integer, e.g., 2027.")
            continue

        return year


def calculate_range_stats(start_year: int, end_year: int) -> tuple[int, int]:
    """Return (total_months, sundays_on_first) from Jan start_year to Dec end_year."""
    total_years = end_year - start_year + 1
    total_months = total_years * 12

    sundays_on_first = 0
    for year in range(start_year, end_year + 1):
        for month in range(1, 13):
            if date(year, month, 1).weekday() == 6:
                sundays_on_first += 1

    return total_months, sundays_on_first


def main() -> None:
    print(
        "This program calculates the total number of months and how many Sundays "
        "fall on the first of the month between two given years."
    )
    start_year = read_year("Enter the start year: ")
    end_year = read_year("Enter the end year: ")

    if start_year > end_year:
        print(
            f"Swapping range to calculate from January {end_year} to December {start_year}."
        )
        start_year, end_year = end_year, start_year

    total_months, sundays_on_first = calculate_range_stats(start_year, end_year)
    print(f"Total months: {total_months}")
    print(f"Number of months with Sundays on the first of the month: {sundays_on_first}")


if __name__ == "__main__":
    main()
