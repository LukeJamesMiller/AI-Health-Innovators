"The AI Health Data Explorer for Course 1. course1_setup.md says how to start it."
import time
import pandas
import streamlit as st
import ollama

# ---------------------------------------------------------------------------
# Settings. The model name, the file names, the chart labels and the default question are set here.
# ---------------------------------------------------------------------------
model_name = "lfm3:1.7b-qad-q4_0"
table_file_name = "overdose_table.csv"
dictionary_file_name = "data_dictionary.md"
run_log_file_name = "course1_runs.txt"

word_for_a_suppressed_count = "suppressed"
word_for_an_unavailable_rate = "unavailable"

column_for_each_chart_choice = {"Overdose deaths": "deaths", "Crude rate": "crude_rate"}
axis_label_for_each_column = {"deaths": "Overdose deaths", "crude_rate": "Crude rate (deaths per 100,000 residents)"}
columns_with_a_definition = ["deaths", "population", "crude_rate"]
keep_the_word_choice = "Keep the word suppressed"
enter_a_zero_choice = "Enter a zero"
default_question = "Explain in two sentences what happened in {county} from {first_year} to {last_year}."

# ---------------------------------------------------------------------------
# Read the table. Every cell is read as text, exactly as the file has it.
# ---------------------------------------------------------------------------
table = pandas.read_csv(table_file_name, dtype=str)
assert len(table) == 16, len(table)
county_names = list(table["county"].unique())
first_year = table["year"].min()
last_year = table["year"].max()

# Python calculates the crude rate from deaths and population, and checks it against the crude_rate column in the file.
published_deaths = pandas.to_numeric(table["deaths"].where(table["deaths"] != word_for_a_suppressed_count))
calculated_rate = (published_deaths / pandas.to_numeric(table["population"]) * 100000).round(1)
published_rate = pandas.to_numeric(table["crude_rate"].where(table["crude_rate"] != word_for_an_unavailable_rate))
rows_with_a_count = published_deaths.notna()
assert rows_with_a_count.sum() == 15, rows_with_a_count.sum()
assert (calculated_rate[rows_with_a_count] == published_rate[rows_with_a_count]).all()

# Read the definitions from the data dictionary, so the message uses the same words as that document.
definition_of_each_column = {}
dictionary_text = open(dictionary_file_name, encoding="utf-8").read()
for paragraph in dictionary_text.split("\n\n"):
    for column_name in columns_with_a_definition:
        if paragraph.startswith(f"`{column_name}`"):
            definition_of_each_column[column_name] = paragraph.replace("`", "").strip()
assert len(definition_of_each_column) == len(columns_with_a_definition), definition_of_each_column.keys()

st.title("AI Health Data Explorer")
st.caption("Teaching example. The counties and every number are made up.")

# ---------------------------------------------------------------------------
# Your choices, in the panel on the left.
# ---------------------------------------------------------------------------
st.sidebar.header("Your choices")
county_name = st.sidebar.selectbox("County", county_names)
chart_choice = st.sidebar.radio("Column in the chart", list(column_for_each_chart_choice))
chart_type = st.sidebar.radio("Chart type", ["Bar", "Line"])
suppressed_count_choice = st.sidebar.radio("A suppressed count", [keep_the_word_choice, enter_a_zero_choice])
send_every_column = st.sidebar.checkbox("Send every column to the model")
chart_column = column_for_each_chart_choice[chart_choice]

# ---------------------------------------------------------------------------
# The rows for the county.
# ---------------------------------------------------------------------------
county_rows = table[table["county"] == county_name].copy()
if suppressed_count_choice == enter_a_zero_choice:
    # Write zeros over the two words. Week 3 shows what this does to the chart and to the model's answer.
    county_rows["deaths"] = county_rows["deaths"].replace(word_for_a_suppressed_count, "0")
    county_rows["crude_rate"] = county_rows["crude_rate"].replace(word_for_an_unavailable_rate, "0.0")

st.subheader(f"{county_name} County, {first_year} to {last_year}")
st.dataframe(county_rows, hide_index=True)

# ---------------------------------------------------------------------------
# The chart. A word that is still in the column becomes a missing value, and the chart leaves that year out.
# ---------------------------------------------------------------------------
words_that_are_not_numbers = [word_for_a_suppressed_count, word_for_an_unavailable_rate]
cells_that_hold_numbers = county_rows[chart_column].where(~county_rows[chart_column].isin(words_that_are_not_numbers))
chart_rows = pandas.DataFrame({"year": county_rows["year"], "value": pandas.to_numeric(cells_that_hold_numbers)})
if chart_type == "Bar":
    st.bar_chart(chart_rows, x="year", y="value", x_label="Year", y_label=axis_label_for_each_column[chart_column])
else:
    st.line_chart(chart_rows, x="year", y="value", x_label="Year", y_label=axis_label_for_each_column[chart_column])

# Say which years the chart left out, so a missing year is not mistaken for a year with no deaths.
for row_position in range(len(county_rows)):
    cell_text = county_rows[chart_column].iloc[row_position]
    if cell_text in words_that_are_not_numbers:
        st.caption(f"The chart leaves out {county_rows['year'].iloc[row_position]}. The table holds the word {cell_text} there.")

# ---------------------------------------------------------------------------
# The message. It holds a question, the rows, and the definition of each column in those rows.
# ---------------------------------------------------------------------------
if send_every_column:
    message_columns = ["county", "year", "deaths", "population", "crude_rate"]
else:
    message_columns = ["county", "year", chart_column]
question = default_question.format(county=county_name, first_year=first_year, last_year=last_year)
rows_as_text = county_rows[message_columns].to_csv(index=False, lineterminator="\n").strip()
definition_lines = []
for column_name in message_columns:
    if column_name in definition_of_each_column:
        definition_lines.append(definition_of_each_column[column_name])
built_message = question + "\n\n" + rows_as_text + "\n\n" + "\n".join(definition_lines)

# Each set of choices gets its own message box, so an edit stays with the choices it was made for.
message_box_name = f"message for {county_name}, {chart_column}, {suppressed_count_choice}, every column {send_every_column}"
message_text = st.text_area("The message. You can edit it. The model gets exactly this text.",
                            value=built_message, height=330, key=message_box_name)

# ---------------------------------------------------------------------------
# Send the message to the model, and keep every run.
# ---------------------------------------------------------------------------
if "runs" not in st.session_state:
    st.session_state["runs"] = []

if st.button("Send the message to the model"):
    start_time = time.time()
    with st.spinner("The model is writing its answer."):
        response = ollama.chat(model=model_name, messages=[{"role": "user", "content": message_text}])
    seconds_taken = round(time.time() - start_time)
    st.session_state["runs"].append({
        "county": county_name,
        "chart column": chart_column,
        "chart type": chart_type,
        "suppressed count": suppressed_count_choice,
        "message": message_text,
        "answer": response["message"]["content"],
        "seconds": seconds_taken,
    })

# Show the runs, newest first, and offer them as one text file.
runs = st.session_state["runs"]
run_log_lines = []
for run_number in range(len(runs), 0, -1):
    run = runs[run_number - 1]
    settings_line = (f"{run['county']}, {run['chart column']}, {run['chart type']} chart, "
                     f"suppressed count: {run['suppressed count']}, {run['seconds']} seconds")
    st.subheader(f"Run {run_number}")
    st.caption(settings_line)
    st.markdown("**Sent to the model**")
    st.code(run["message"], language=None, wrap_lines=True)
    st.markdown("**The model said**")
    st.write(run["answer"])
    run_log_lines += [f"Run {run_number}", settings_line, "", "Sent to the model:", run["message"], "",
                      "The model said:", run["answer"], "", ""]

if len(runs) > 0:
    st.download_button("Save every run as a text file", "\n".join(run_log_lines), file_name=run_log_file_name)
