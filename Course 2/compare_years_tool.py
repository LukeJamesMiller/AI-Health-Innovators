"""
title: Compare two years
description: Compares two years for one county in the made-up overdose table.
version: 1.0
"""

# This file is a tool for Open WebUI. Paste all of it into Workspace > Tools.
# Open WebUI offers each function in the Tools class to the model.
# The model reads the text under the function name, so that text is written for the model.
# Open WebUI needs the type after each argument name (str, int) and the :param lines. Leave them in.

# A copy of overdose_table.csv. A tool cannot open files on your computer, so the table is written out here.
overdose_table_text = """county,year,deaths,population,crude_rate
Alder,2021,16,80000,20.0
Alder,2022,18,90000,20.0
Alder,2023,20,100000,20.0
Alder,2024,30,120000,25.0
Birch,2021,40,250000,16.0
Birch,2022,45,250000,18.0
Birch,2023,50,250000,20.0
Birch,2024,55,250000,22.0
Cobalt,2021,13,50000,26.0
Cobalt,2022,14,56000,25.0
Cobalt,2023,12,60000,20.0
Cobalt,2024,suppressed,62000,unavailable
Dune,2021,18,60000,30.0
Dune,2022,21,70000,30.0
Dune,2023,20,80000,25.0
Dune,2024,22,100000,22.0"""

measure_names = ["deaths", "crude_rate"]
words_for_a_missing_value = ["suppressed", "unavailable"]


class Tools:
    async def compare_years(self, county: str, first_year: int, second_year: int, measure: str) -> str:
        """
        Compare one county between two years. Returns the value for each year, the change, and the percent change. The measure is either deaths or crude_rate.
        :param county: The name of the county. It must be Alder, Birch, Cobalt or Dune.
        :param first_year: The earlier year. The table covers 2021 through 2024.
        :param second_year: The later year. The table covers 2021 through 2024.
        :param measure: What to compare. It must be deaths or crude_rate.
        """
        # The model sometimes sends a year as text. Turn both years into whole numbers.
        first_year = int(first_year)
        second_year = int(second_year)

        # Store each row under its county and year, so one row can be found directly.
        table_lines = overdose_table_text.split("\n")
        county_names = []
        years_in_table = []
        values_by_county_and_year = {}
        for row_line in table_lines[1:]:
            row_county, row_year, row_deaths, row_population, row_crude_rate = row_line.split(",")
            values_by_county_and_year[(row_county, int(row_year))] = {"deaths": row_deaths, "crude_rate": row_crude_rate}
            if row_county not in county_names:
                county_names.append(row_county)
            if int(row_year) not in years_in_table:
                years_in_table.append(int(row_year))
        first_year_in_table = min(years_in_table)
        last_year_in_table = max(years_in_table)

        # Check the arguments. A wrong argument gets a plain message back, and nothing is compared.
        if county not in county_names:
            return f"No county is named {county}. The counties are {', '.join(county_names)}."
        if measure not in measure_names:
            return f"The measure must be deaths or crude_rate. It was {measure}."
        if first_year >= second_year:
            return f"first_year {first_year} must be before second_year {second_year}."
        if first_year < first_year_in_table or second_year > last_year_in_table:
            return f"The table covers {first_year_in_table} through {last_year_in_table}. It has no rows for {first_year} and {second_year}."

        first_value_text = values_by_county_and_year[(county, first_year)][measure]
        second_value_text = values_by_county_and_year[(county, second_year)][measure]

        # A suppressed count or an unavailable rate cannot be compared.
        if first_value_text in words_for_a_missing_value:
            return f"The {measure} value for {county} in {first_year} is {first_value_text}, so the two years cannot be compared."
        if second_value_text in words_for_a_missing_value:
            return f"The {measure} value for {county} in {second_year} is {second_value_text}, so the two years cannot be compared."

        first_value = float(first_value_text)
        second_value = float(second_value_text)
        change = second_value - first_value
        percent_change = change / first_value * 100

        result_lines = [
            f"county: {county}",
            f"measure: {measure}",
            f"{first_year}: {first_value_text}",
            f"{second_year}: {second_value_text}",
            f"change: {round(change, 1)}",
            f"percent_change: {round(percent_change, 1)}",
        ]
        return "\n".join(result_lines)
