"""
title: County overdose series
description: Looks up the made-up overdose table for one county and a range of years.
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


class Tools:
    async def get_series(self, county: str, start_year: int, end_year: int) -> str:
        """
        Get the rows of the overdose table for one county, for every year from start_year through end_year. Each row has the year, the overdose deaths, the population and the crude rate per 100,000 residents.
        :param county: The name of the county. It must be Alder, Birch, Cobalt or Dune.
        :param start_year: The first year to return. The table covers 2021 through 2024.
        :param end_year: The last year to return. The table covers 2021 through 2024.
        """
        # The model sometimes sends a year as text. Turn both years into whole numbers.
        start_year = int(start_year)
        end_year = int(end_year)

        table_lines = overdose_table_text.split("\n")
        header_line = table_lines[0]
        row_lines = table_lines[1:]

        # Collect the county names and the years that the table holds.
        county_names = []
        years_in_table = []
        for row_line in row_lines:
            row_county, row_year, row_deaths, row_population, row_crude_rate = row_line.split(",")
            if row_county not in county_names:
                county_names.append(row_county)
            if int(row_year) not in years_in_table:
                years_in_table.append(int(row_year))
        first_year_in_table = min(years_in_table)
        last_year_in_table = max(years_in_table)

        # Check the arguments. A wrong argument gets a plain message back, and no rows are returned.
        if county not in county_names:
            return f"No county is named {county}. The counties are {', '.join(county_names)}."
        if start_year > end_year:
            return f"start_year {start_year} is after end_year {end_year}."
        if start_year < first_year_in_table or end_year > last_year_in_table:
            return f"The table covers {first_year_in_table} through {last_year_in_table}. It has no rows for {start_year} through {end_year}."

        # Return the header and the matching rows, exactly as they appear in the table.
        matching_lines = [header_line]
        for row_line in row_lines:
            row_county, row_year, row_deaths, row_population, row_crude_rate = row_line.split(",")
            if row_county == county and start_year <= int(row_year) <= end_year:
                matching_lines.append(row_line)
        return "\n".join(matching_lines)
