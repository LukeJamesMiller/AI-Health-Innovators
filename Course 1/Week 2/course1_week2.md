# Course 1, Week 2: Counts and rates

NRT AI-Health Innovators. Generative AI and AI-Powered Applications.

> Teaching example. The counties and every number in this course are made up.

Name:

## What you need

- Ollama is open in its chat window, and the course model is selected.
- The chart images are in the `Common files` folder.
- This worksheet is open in a text editor. Type each answer after its colon. You turn in the finished worksheet.

## Worked example: Alder

| county | year | deaths | population | crude_rate |
|---|---|---|---|---|
| Alder | 2023 | 20 | 100000 | 20.0 |
| Alder | 2024 | 30 | 120000 | 25.0 |

Deaths went from 20 to 30. That is a 50% increase.

The population grew too. The crude rate for 2024 is 30 / 120,000 × 100,000 = 25 deaths per 100,000 residents.

The crude rate went from 20 to 25. That is a 25% increase.

- Check the 2023 crude rate on a calculator. Write the calculation here:

## Run 1: ask the model for both changes

Start a new chat. Copy everything in the box and send it as one message.

```
By what percent did deaths change in Alder from 2023 to 2024? By what percent did the crude rate change?

county,year,deaths,population,crude_rate
Alder,2023,20,100000,20.0
Alder,2024,30,120000,25.0

deaths is the number of overdose deaths reported for the county in that year.
population is the number of people who lived in the county in that year.
crude_rate is the crude rate per 100,000. It is the number of overdose deaths for every 100,000 residents.
```

- What the model said:
- Compare the answer with the worked example. What matched, and what did not?

## Dune: one chart at a time

Look at this chart by itself.

![Bar chart of overdose deaths in Dune County for 2021 through 2024. The first bar is 18 and the last bar is 22.](../Common%20files/chart_dune_deaths_bar.png)

- In one sentence, what happened in Dune?

Now look at this chart by itself.

![Bar chart of the crude rate in Dune County for 2021 through 2024. The first bar is 30.0 and the last bar is 22.0.](../Common%20files/chart_dune_rate_bar.png)

- In one sentence, what happened in Dune?
- Both charts come from the same four rows. How would you explain the difference to someone who saw only one chart?

## Run 2: give the model the counts

Start a new chat. Copy everything in the box and send it as one message.

```
Explain in two sentences what happened in Dune from 2021 to 2024.

county,year,deaths
Dune,2021,18
Dune,2022,21
Dune,2023,20
Dune,2024,22

deaths is the number of overdose deaths reported for the county in that year.
```

- What the model said:

## Run 3: give the model the rates

Start a new chat. Copy everything in the box and send it as one message.

```
Explain in two sentences what happened in Dune from 2021 to 2024.

county,year,crude_rate
Dune,2021,30.0
Dune,2022,30.0
Dune,2023,25.0
Dune,2024,22.0

crude_rate is the crude rate per 100,000. It is the number of overdose deaths for every 100,000 residents.
```

- What the model said:

## Run 4: give the model every column

Start a new chat. Copy everything in the box and send it as one message.

```
Explain in two sentences what happened in Dune from 2021 to 2024.

county,year,deaths,population,crude_rate
Dune,2021,18,60000,30.0
Dune,2022,21,70000,30.0
Dune,2023,20,80000,25.0
Dune,2024,22,100000,22.0

deaths is the number of overdose deaths reported for the county in that year.
population is the number of people who lived in the county in that year.
crude_rate is the crude rate per 100,000. It is the number of overdose deaths for every 100,000 residents.
```

- What the model said:
- Runs 2, 3 and 4 asked the same question. Only the columns changed. Which answer would you give to someone who asks whether Dune is getting better or worse? Why?

## Run 5: ask for the percent changes

Start a new chat. Copy everything in the box and send it as one message.

```
By what percent did deaths change in Dune from 2023 to 2024? By what percent did the crude rate change?

county,year,deaths,population,crude_rate
Dune,2021,18,60000,30.0
Dune,2022,21,70000,30.0
Dune,2023,20,80000,25.0
Dune,2024,22,100000,22.0

deaths is the number of overdose deaths reported for the county in that year.
population is the number of people who lived in the county in that year.
crude_rate is the crude rate per 100,000. It is the number of overdose deaths for every 100,000 residents.
```

- What the model said:
- Work out both percent changes on a calculator. Write them here:
- Did the model's percent changes match yours?

## Bars and lines

This image shows the same Dune numbers as lines.

![Two line charts for Dune County, 2021 to 2024. Overdose deaths go from 18 to 22. The crude rate goes from 30.0 to 22.0.](../Common%20files/chart_dune.png)

- What does a line suggest that the bars do not?

## Who did what

Three workers took part today: Python, the model, and you. A Python program, `make_charts.py`, in the `Common files` folder, calculated the crude rates and drew the charts before class. Write Python, the model, or you after each task. Some tasks have two workers.

- Calculated the `crude_rate` column:
- Drew the charts:
- Wrote the two-sentence explanations:
- Worked out the percent changes in Run 5:
- Chose which columns went into each message:
- Decided which answer to give about Dune:
- Which of these tasks would you not hand to the model? Why?

## Before next week

- Finish Part 2 of `course1_setup.md`, in the `Setup` folder. It installs the AI Health Data Explorer, which Week 3 uses.
- Do Part 1 of `course1_project.md`, in the `Project` folder. Bring that draft to the Week 3 session.

## Bridge to practice

We gave you the `crude_rate` column and the finished charts. A Python program, `make_charts.py`, calculates the crude rates, checks them against the column, and draws the charts. One line in it does the calculation. The titles and the units come from a few lines near the top. Next week an application does this work while you watch.

Links:

- pandas derived columns: https://pandas.pydata.org/docs/getting_started/intro_tutorials/05_add_columns.html
- Streamlit line charts: https://docs.streamlit.io/develop/api-reference/charts/st.line_chart
