"Makes the Course 1 chart images from overdose_table.csv. Run it from the folder that holds the table."
import pandas
import matplotlib
matplotlib.use("Agg")  # save the charts as image files instead of opening windows
import matplotlib.pyplot as plt
import matplotlib.ticker

# ---------------------------------------------------------------------------
# Settings. Every file name, title, unit and color the charts use is set here.
# ---------------------------------------------------------------------------
table_file_name = "overdose_table.csv"
word_for_a_suppressed_count = "suppressed"
word_for_an_unavailable_rate = "unavailable"

teaching_data_note = "Made-up teaching data"
deaths_title = "Overdose deaths"
crude_rate_title = "Crude rate (deaths per 100,000 residents)"
deaths_number_format = "{:.0f}"
crude_rate_number_format = "{:.1f}"

mark_color = "#257de0"
main_text_color = "#191919"
quiet_text_color = "#666666"
gridline_color = "#e7e7e7"
baseline_color = "#c2c2c2"

two_chart_figure_size = (9.0, 3.9)   # inches
one_chart_figure_size = (5.2, 3.9)   # inches
image_dots_per_inch = 150
bar_width_in_years = 0.22
headroom_above_tallest_value = 1.25

# ---------------------------------------------------------------------------
# Read the table and add the calculated column.
# ---------------------------------------------------------------------------
table = pandas.read_csv(table_file_name)
assert len(table) == 16, len(table)

# One deaths cell holds a word instead of a number, so pandas reads the column as text.
# Keep the published counts and turn them into numbers. The suppressed count becomes a missing value.
published_deaths = table["deaths"].where(table["deaths"] != word_for_a_suppressed_count)
table["deaths_number"] = pandas.to_numeric(published_deaths)

# The calculated column: deaths divided by population, times 100,000.
table["calculated_rate"] = table["deaths_number"] / table["population"] * 100000

# Check the calculated column against the crude_rate column stored in the table file.
published_rates = table["crude_rate"].where(table["crude_rate"] != word_for_an_unavailable_rate)
stored_rate = pandas.to_numeric(published_rates)
rows_with_a_count = table["deaths_number"].notna()
assert rows_with_a_count.sum() == 15, rows_with_a_count.sum()
assert (table.loc[rows_with_a_count, "calculated_rate"].round(1) == stored_rate[rows_with_a_count]).all()
assert stored_rate[~rows_with_a_count].isna().all()

county_names = list(table["county"].unique())
years_in_table = sorted(int(year) for year in table["year"].unique())
first_year = years_in_table[0]
last_year = years_in_table[-1]
print("counties:", county_names)
print("years:", years_in_table)


# ---------------------------------------------------------------------------
# Drawing helpers. Each one is used for several charts.
# ---------------------------------------------------------------------------
def style_chart(axes, chart_title, tallest_value):
    "Sets the title, the year axis, the zero baseline and the light gridlines of one chart"
    axes.set_title(chart_title, loc="left", fontsize=10.5, color=main_text_color, pad=10)
    axes.set_xlim(first_year - 0.5, last_year + 0.5)
    axes.set_xticks(years_in_table)
    axes.set_ylim(0, tallest_value * headroom_above_tallest_value)
    axes.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(nbins=6, steps=[1, 2, 5, 10], integer=True))  # round whole numbers
    axes.grid(axis="y", color=gridline_color, linewidth=0.8)
    axes.set_axisbelow(True)
    for side_name in ["top", "right", "left"]:
        axes.spines[side_name].set_visible(False)
    axes.spines["bottom"].set_color(baseline_color)
    axes.tick_params(colors=quiet_text_color, length=0, labelsize=9)


def label_first_and_last_values(axes, county_rows, column_name, number_format, word_for_missing):
    "Writes the first and last values above their marks, or the word for a missing value"
    tallest_value = county_rows[column_name].max()
    for row_position in [0, -1]:
        year = county_rows["year"].iloc[row_position]
        value = county_rows[column_name].iloc[row_position]
        if pandas.isna(value):
            axes.text(year, tallest_value * 0.05, word_for_missing, ha="center", fontsize=9, color=quiet_text_color, style="italic")
        else:
            axes.annotate(number_format.format(value), (year, value), textcoords="offset points", xytext=(0, 8),
                          ha="center", fontsize=9, color=main_text_color)


def draw_line_chart(axes, county_rows, column_name, chart_title, number_format, word_for_missing):
    "Draws one column for one county as a line with a dot for each year"
    axes.plot(county_rows["year"], county_rows[column_name], color=mark_color, linewidth=1.5,
              marker="o", markersize=7, markeredgecolor="white", markeredgewidth=1.5, clip_on=False)
    style_chart(axes, chart_title, county_rows[column_name].max())
    label_first_and_last_values(axes, county_rows, column_name, number_format, word_for_missing)


def draw_bar_chart(axes, county_rows, column_name, chart_title, number_format, word_for_missing):
    "Draws one column for one county as a thin bar for each year"
    axes.bar(county_rows["year"], county_rows[column_name], width=bar_width_in_years, color=mark_color)
    style_chart(axes, chart_title, county_rows[column_name].max())
    label_first_and_last_values(axes, county_rows, column_name, number_format, word_for_missing)


def save_chart_image(figure, figure_title, chart_file_name):
    "Adds the heading and the teaching-data note, then saves the image file"
    figure.suptitle(figure_title, x=0.06, y=0.97, ha="left", fontsize=13, color=main_text_color)
    figure.text(0.06, 0.865, teaching_data_note, fontsize=9.5, color=quiet_text_color)
    figure.tight_layout(rect=(0.02, 0, 0.98, 0.85))
    figure.savefig(chart_file_name, dpi=image_dots_per_inch)
    plt.close(figure)
    print("saved", chart_file_name)


# ---------------------------------------------------------------------------
# One image for each county: deaths on the left, crude rate on the right.
# ---------------------------------------------------------------------------
for county_name in county_names:
    county_rows = table[table["county"] == county_name]
    figure, (deaths_axes, rate_axes) = plt.subplots(1, 2, figsize=two_chart_figure_size)
    draw_line_chart(deaths_axes, county_rows, "deaths_number", deaths_title, deaths_number_format, word_for_a_suppressed_count)
    draw_line_chart(rate_axes, county_rows, "calculated_rate", crude_rate_title, crude_rate_number_format, word_for_an_unavailable_rate)
    save_chart_image(figure, f"{county_name} County, {first_year} to {last_year}", f"chart_{county_name.lower()}.png")

# ---------------------------------------------------------------------------
# Week 2: Dune as two separate bar charts, so one can be shown without the other.
# ---------------------------------------------------------------------------
dune_rows = table[table["county"] == "Dune"]

figure, deaths_axes = plt.subplots(figsize=one_chart_figure_size)
draw_bar_chart(deaths_axes, dune_rows, "deaths_number", deaths_title, deaths_number_format, word_for_a_suppressed_count)
save_chart_image(figure, f"Dune County, {first_year} to {last_year}", "chart_dune_deaths_bar.png")

figure, rate_axes = plt.subplots(figsize=one_chart_figure_size)
draw_bar_chart(rate_axes, dune_rows, "calculated_rate", crude_rate_title, crude_rate_number_format, word_for_an_unavailable_rate)
save_chart_image(figure, f"Dune County, {first_year} to {last_year}", "chart_dune_rate_bar.png")

# ---------------------------------------------------------------------------
# Week 3: Cobalt deaths drawn two ways. One line turns the missing count into a zero.
# ---------------------------------------------------------------------------
cobalt_rows = table[table["county"] == "Cobalt"]
cobalt_rows_with_a_zero = cobalt_rows.copy()
cobalt_rows_with_a_zero["deaths_number"] = cobalt_rows_with_a_zero["deaths_number"].fillna(0)

figure, (zero_axes, gap_axes) = plt.subplots(1, 2, figsize=two_chart_figure_size)
draw_line_chart(zero_axes, cobalt_rows_with_a_zero, "deaths_number", f"{last_year} entered as zero", deaths_number_format, word_for_a_suppressed_count)
draw_line_chart(gap_axes, cobalt_rows, "deaths_number", f"{last_year} left out", deaths_number_format, word_for_a_suppressed_count)
save_chart_image(figure, "Cobalt County overdose deaths, drawn two ways", "chart_cobalt_zero_and_gap.png")
