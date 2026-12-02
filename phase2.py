""" CSC108 Phase 2:

ChatGPT was used while testing and debugging the program.
I tried to code by myself, and did all the writing, designing,
planning, and presenting of the project.

Made by Nurmuhammad Mirzaahmadov
Problem: How Uzbekistan's Economy Developed Between 1997
And 2025 In International Market?

Questions:
  How has the value of Uzbekistan’s exports evolved during the given period?
  How has Uzbekistan’s spending on imported goods and services changed?
  How much more or less foreign direct investment has Uzbekistan attracted?

Phase 1:
1. read_data - read and open csv file
2. calculate_investment_value - count investment value
3. calculate_export_value - calculate export value of domestic goods
4. calculate_import_value - calculate import value of services abroad
5. run_analysis - print a clear answer to questions

NEW Phase 2:
6. calculate_percentage_change - percentage change from starting value
7. rank_years - use insertion sort to rank year-value pairs from high to lowest

CHANGED:
5. run_analysis - display the three highest years and percentage changes

TRADE-OFF:
Finding only the highest value is faster.
Insertion sort takes more work but ranks every year, letting us
show the top three. With just 29 years, the extra work is small.

Annual values in current US dollars, without inflation adjustment.
Negative net inflows can be legitimate.
The original CSV is read only and is not modified.
"""

import csv
CSV_FILE = (
    "API_UZB_DS2_en_csv_v2_385286.csv"
)
INVESTMENT_CODE = "BX.KLT.DINV.CD.WD"
EXPORT_CODE = "NE.EXP.GNFS.CD"
IMPORT_CODE = "NE.IMP.GNFS.CD"


def read_data(filename: str, indicator_code: str) -> tuple:
    """
    Returns years and values for the given indicator.
    Skip missing years and empty values.

    >>> years, values = read_data(CSV_FILE, EXPORT_CODE)
    >>> len(years) == len(values)
    True
    >>> years[0], years[-1], len(values)
    (1997, 2025, 29)
    """
    years = []
    values = []
    selected_row = []

    with open(filename, "r", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        for i in range(4):
            next(reader)
        header = next(reader)
        for row in reader:
            if row[3] == indicator_code:
                selected_row = row
                break

    for i in range(4, len(header)):
        year = header[i]
        value = selected_row[i]
        if (year.isdigit() and 1997 <= int(year) <= 2025
                and value != ""):
            years.append(int(year))
            values.append(float(value))
    return years, values


def calculate_investment_value(years: list, investment_values: list,
                               start_year: int, end_year: int) -> tuple:
    """
    Returns the change in investment values between selected years.

    >>> calculate_investment_value([1997, 2025], [100.0, 500.0], 1997, 2025)
    (100.0, 500.0, 400.0)
    >>> calculate_investment_value([1997, 2000], [300.0, 200.0], 1997, 2000)
    (300.0, 200.0, -100.0)
    """
    start_index = years.index(start_year)
    end_index = years.index(end_year)
    start_value = investment_values[start_index]
    end_value = investment_values[end_index]
    change = end_value - start_value
    return start_value, end_value, change


def calculate_export_value(years: list, export_values: list, start_year: int,
                           end_year: int) -> tuple:
    """
    Returns starting, ending, and change in export values between selected years

    >>> calculate_export_value([1997, 2025], [100.0, 500.0], 1997, 2025)
    (100.0, 500.0, 400.0)
    >>> calculate_export_value([1997, 2000], [300.0, 200.0], 1997, 2000)
    (300.0, 200.0, -100.0)
    """
    start_index = years.index(start_year)
    end_index = years.index(end_year)
    start_value = export_values[start_index]
    end_value = export_values[end_index]
    change_exports = end_value - start_value
    return start_value, end_value, change_exports


def calculate_import_value(years: list, import_values: list,
                           start_year: int, end_year: int) -> tuple:
    """
    Returns starting, ending, and change in import values between selected years

    >>> calculate_import_value([1997, 2025], [10.0, 40.0], 1997, 2025)
    (10.0, 40.0, 30.0)
    >>> calculate_import_value([1997, 2025], [40.0, 10.0], 1997, 2025)
    (40.0, 10.0, -30.0)
    """
    start_index = years.index(start_year)
    end_index = years.index(end_year)
    start_value = import_values[start_index]
    end_value = import_values[end_index]
    change_imports = end_value - start_value
    return start_value, end_value, change_imports


# NEW PHASE 2
def calculate_percentage_change(start_value: float,
                                end_value: float) -> float | None:
    """Return percentage change from a positive start_value, otherwise None.

    >>> calculate_percentage_change(100.0, 500.0)
    400.0
    >>> round(calculate_percentage_change(300.0, 200.0), 2)
    -33.33
    >>> calculate_percentage_change(100.0, -20.0)
    -120.0
    >>> calculate_percentage_change(0.0, 100.0) is None
    True
    """
    if start_value <= 0:
        return None
    return (end_value - start_value) / start_value * 100


# NEW PHASE 2
def rank_years(years: list[int],
               values: list[float]) -> list[tuple[int, float]]:
    """Return new year-value pairs, highest value first, using insertion sort.

    >>> rank_years([1997, 1998, 1999], [10.0, 30.0, 20.0])
    [(1998, 30.0), (1999, 20.0), (1997, 10.0)]
    >>> rank_years([2025, 1997], [10.0, 10.0])
    [(1997, 10.0), (2025, 10.0)]
    >>> rank_years([], [])
    []
    """
    ranked = []
    for i in range(len(years)):
        ranked.append((years[i], values[i]))

    for i in range(1, len(ranked)):
        current = ranked[i]
        j = i - 1
        while j >= 0 and (ranked[j][1] < current[1]
                          or (ranked[j][1] == current[1]
                              and ranked[j][0] > current[0])):
            ranked[j + 1] = ranked[j]
            j -= 1
        ranked[j + 1] = current
    return ranked


# CHANGED PHASE 2
def run_analysis(filename: str, start_year: int, end_year: int) -> None:
    """
    Print all three findings, percentage differences, and annual rankings.
    """

    indicators = [('EXPORTS OF GOODS AND SERVICES', EXPORT_CODE),
                  ('IMPORTS OF GOODS AND SERVICES', IMPORT_CODE),
                  ('FOREIGN DIRECT INVESTMENT - NET INFLOWS', INVESTMENT_CODE)]

    print("UZBEKISTAN'S ECONOMY IN INTERNATIONAL MARKETS")
    print(f'Endpoint comparison: {start_year} to {end_year}')
    print('All amounts are annual values in current US dollars (USD).')

    for label, code in indicators:
        years, values = read_data(filename, code)
        if code == EXPORT_CODE:
            result = calculate_export_value(years, values, start_year, end_year)
        elif code == IMPORT_CODE:
            result = calculate_import_value(years, values, start_year, end_year)
        else:
            result = calculate_investment_value(
                years, values, start_year, end_year)

        percentage = calculate_percentage_change(result[0], result[1])
        ranked = rank_years(years, values)
        print('\n' + label)
        print(f'{start_year}: USD {result[0]:,.2f}')
        print(f'{end_year}: USD {result[1]:,.2f}')
        print(f'Dollar difference (end minus start): USD {result[2]:+,.2f}')
        if percentage is None:
            print('Percentage change: not reported for a nonpositive baseline.')
        else:
            print(f'Percentage change: {percentage:+.2f}%')
        print('Approximate endpoint bars (positive amounts only):')
        for year, value in [(start_year, result[0]), (end_year, result[1])]:
            if value > 0:
                print(year, ':', '\u2588' * max(1, int(value / 1_000_000_000)))
            else:
                print(year, ':', '(nonpositive; see the amount above)')
        print('Top three years, 1997-2025 (earlier year breaks ties):')
        for year, value in ranked[:3]:
            print(f'  {year}: USD {value:,.2f}')

    print('\nCleaning: skip blanks; keep actual zeros and negative net FDI.')
    print('Current-dollar changes include price and exchange-rate effects.')
    print('Rankings describe annual values; they do not establish causes.')


if __name__ == "__main__":
    import doctest
    doctest.testmod()
    run_analysis(CSV_FILE, 1997, 2025)
