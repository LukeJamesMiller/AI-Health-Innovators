# Course 1, Week 1: What the model can see

NRT AI-Health Innovators. Generative AI and AI-Powered Applications.

> Teaching example. The counties and every number in this course are made up.

Name:

## What you need

- Ollama is open in its chat window, and the course model is selected. Part 1 of `course1_setup.md`, in the `Setup` folder, covers both.
- This worksheet is open in a text editor. Type each answer after its colon. You turn in the finished worksheet.

## The table

Four counties reported overdose deaths for 2021 through 2024. These are four of the sixteen rows. The full table is in `overdose_table.csv`, in the `Common files` folder.

| county | year | deaths | population | crude_rate |
|---|---|---|---|---|
| Alder | 2023 | 20 | 100000 | 20.0 |
| Alder | 2024 | 30 | 120000 | 25.0 |
| Birch | 2023 | 50 | 250000 | 20.0 |
| Birch | 2024 | 55 | 250000 | 22.0 |

## Warm-up: a question about a general idea

Start a new chat. Send this question and nothing else.

```
What is a crude rate?
```

- What the model said:
- The message held no definition. Where did the answer come from?

## Run 1: the question alone

Start a new chat. Send this question and nothing else.

```
How did the crude rate change in Alder from 2023 to 2024?
```

- What the model was given: only the question.
- What the model said:
- Did the answer state any numbers? Write them here:
- You can see the table. Could the model?

## Run 2: the question with the rows and the definitions

Start a new chat. Copy everything in the box and send it as one message.

```
How did the crude rate change in Alder from 2023 to 2024?

county,year,deaths,population,crude_rate
Alder,2023,20,100000,20.0
Alder,2024,30,120000,25.0

deaths is the number of overdose deaths reported for the county in that year.
population is the number of people who lived in the county in that year.
crude_rate is the crude rate per 100,000. It is the number of overdose deaths for every 100,000 residents.
```

- What the model was given: the question, two rows and three definitions.
- What the model said:
- What you checked, and against what:
- Suppose Run 1 had stated the same numbers. How would you know where they came from?

## Run 3: the same message three times

Send the Run 2 message three more times. Start a new chat each time.

- Did the three answers use the same words?
- Did the three answers give the same numbers?
- What does that tell you about checking an answer once?

## Change something: Birch

Start a new chat. Build the same kind of message for Birch. Use the two Birch rows from the table and the same three definitions.

- What you sent:
- What the model said:
- What you checked, and against what:

## Change something: years and units

Change your Birch message until the answer names both years and gives the unit. The unit is deaths per 100,000 residents.

- The message that worked:
- What the model said:

## Bridge to practice

Today you chose the rows and pasted them in. An application does that step for you. It finds the rows that match the question and adds them to the message before the model sees it.

The model draws on two things. One is what it learned in training. The other is what the message holds. Training taught it what a crude rate is. Training taught it nothing about Alder, because Alder is made up.

Real county numbers need more explanation than ours. Open the CDC county estimates and name two things you would need to know before you could explain one of the numbers.

- Two things you would need to know:

Links:

- Ollama quickstart: https://docs.ollama.com/quickstart
- CDC county estimates: https://www.cdc.gov/nchs/data-visualization/drug-poisoning-mortality/index.htm
