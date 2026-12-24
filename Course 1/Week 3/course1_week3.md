# Course 1, Week 3: The explorer and a missing number

NRT AI-Health Innovators. Generative AI and AI-Powered Applications.

> Teaching example. The counties and every number in this course are made up.

Name:

## What you need

- The AI Health Data Explorer is running. Part 2 of `course1_setup.md`, in the `Setup` folder, covers it.
- Part 1 of your project sheet, `course1_project.md`, in the `Project` folder, is filled in.
- This worksheet is open in a text editor. Type each answer after its colon. You turn in the finished worksheet.

If the explorer does not run on your laptop, work with a partner whose explorer runs.

## What the explorer does for you

In Weeks 1 and 2 you copied rows and definitions into a message by hand, and you looked at finished charts. The explorer does those steps.

Choose Alder, Overdose deaths and Bar in the panel on the left. Read the message box. Then press Send the message to the model.

- Which parts of the message did you paste by hand in Week 1?
- What the model said:
- What you checked, and against what:

## A missing number

| county | year | deaths | population | crude_rate |
|---|---|---|---|---|
| Cobalt | 2021 | 13 | 50000 | 26.0 |
| Cobalt | 2022 | 14 | 56000 | 25.0 |
| Cobalt | 2023 | 12 | 60000 | 20.0 |
| Cobalt | 2024 | suppressed | 62000 | unavailable |

The 2024 count is suppressed. `suppression_note.md`, in the `Common files` folder, explains why a count may be suppressed.

Choose Cobalt, Overdose deaths and Line. Under A suppressed count, choose Enter a zero. Then choose Keep the word suppressed. Watch the chart and the message box each time.

The two charts look like this side by side.

![Two line charts of overdose deaths in Cobalt County. The left chart falls from 12 in 2023 to 0 in 2024. The right chart stops at 12 in 2023 and marks 2024 as suppressed.](../Common%20files/chart_cobalt_zero_and_gap.png)

- What does the chart with the zero suggest happened in 2024?
- What does the other chart suggest?
- What changed in the message box?

## Run 1: a zero in place of the count

Choose Enter a zero. Press Send the message to the model.

- What the model said:

## Run 2: the table as it is

Choose Keep the word suppressed. Press Send the message to the model.

- What the model said:
- Did either answer state a count for 2024? Where could that number have come from?
- In Run 1 the model read its message correctly. What went wrong?

## Run 3: change the question

Keep the same choices. Change the first line of the message to the question in the box. Then send the message.

```
How did overdose deaths change in Cobalt from 2023 to 2024?
```

- What the model said:
- Is that a fair answer to the question? Why?

## Where did the error begin?

Each case ends with a wrong or unsupported answer. The cases were written for this exercise. For each case, name where the error began. The choices are the source data, the message, the calculation, and the generated explanation.

1. The table held a zero for Cobalt in 2024. The model said that deaths fell from 12 to 0.
   - Where the error began:
   - How you would catch it:
2. A student asked about Birch and pasted the Alder rows. The model described a rise from 20 to 30 deaths in Birch.
   - Where the error began:
   - How you would catch it:
3. The message held the correct Dune rows. The model said that deaths rose 2% from 2023 to 2024.
   - Where the error began:
   - How you would catch it:
4. The message held the correct Alder rows. Every number in the answer was right. The answer added that a new drug supply caused the increase.
   - Where the error began:
   - How you would catch it:

## Your project draft

Work with a partner. Show how you checked one number in Part 1 of your project. Then watch your partner's check.

- Your partner's name:
- The number your partner checked:
- Did the check convince you? Why?

Finish Part 2 of the project after today. Part 2 uses the explorer.

## Bridge to practice

`course1_explorer.py`, in the `Common files` folder, is the whole application. It reads the table, draws the chart, builds the message and calls the model.

We simplified two things. Our table is a fixed snapshot. It already holds corrected figures. Real counts are provisional at first, and they change as more reports come in. Our rates are crude. Many published rates are age adjusted, and a crude rate cannot be compared directly with an age-adjusted rate.

- Open the CDC county estimates. Are those rates crude or age adjusted? How can you tell?

Links:

- CDC provisional counts: https://www.cdc.gov/nchs/nvss/vsrr/drug-overdose-data.htm
- NCHS age adjustment: https://www.cdc.gov/nchs/hus/sources-definitions/age-adjustment.htm
- CDC county estimates: https://www.cdc.gov/nchs/data-visualization/drug-poisoning-mortality/index.htm
