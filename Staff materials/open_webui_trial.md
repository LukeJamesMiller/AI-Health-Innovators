# Trial of Ollama and Open WebUI

This trial takes about 30 minutes on a laptop. The steps were written from the documentation, without a test run. The menu names below come from the Open WebUI documentation for version 0.13, read in December 2026. Note any name that differs on your screen.

The trial answers four questions.

1. Does Ollama's own chat window do what Course 1 needs?
2. Does LFM3-1.7B call the two functions correctly?
3. Does Open WebUI show a call for approval before the call runs?
4. Does Open WebUI retrieve our seven small documents one at a time?

Type each result after its colon.

## Before you start

You need 8 GB of memory. On Windows, you need 15 GB of free internal storage, or you may use 14 GB of internal storage and supplement it with external storage (a thumb drive, an external hard drive, etc.) that has at least 2 GB of free capacity. On a Mac, you need 10 GB of free internal storage, or you may use 9 GB of internal storage with the same external storage.

- Use a Windows PC with an Intel or AMD processor, or a Mac with Apple silicon. Open WebUI 0.14.3 does not install on an Intel Mac, and it may not install on an ARM Windows laptop.
- The computer runs Windows 10 (version 22H2) or newer, or macOS 14 (Sonoma) or newer.
- To keep the model on external storage, do the steps under "The model on external storage (optional)" in `course1_setup.md` in the `Course 1` folder before Part 1.

Record these first.

- Memory installed in the computer:
- Free internal storage before you install anything:

## Part 1. Ollama's chat window

1. Run `ollama pull lfm3:1.7b-qad-q4_0` in a terminal.
2. Open the Ollama app. Choose that model in its chat window.
3. Do Run 1 and Run 2 from `course1_week1.md` in the `Course 1` folder.

- Did the model appear in the chat window's list of models?
- How many seconds did each answer take?
- Did Run 1 state any numbers?
- Did Run 2 give 20.0 and 25.0?
- Free internal storage after Ollama and the model are installed:
- Memory that Ollama uses while it answers (Task Manager on Windows, Activity Monitor on a Mac):
- Does the Ollama app's Settings show a Model location field?
- If you used external storage, did the model's files appear on the drive?

## Part 2. Install Open WebUI

On macOS or Linux, run these two commands.

```
curl -LsSf https://astral.sh/uv/install.sh | sh
DATA_DIR=~/.open-webui uvx --python 3.11 open-webui@latest serve
```

On Windows, run these two commands in PowerShell.

```
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
$env:DATA_DIR="C:\open-webui\data"; uvx --python 3.11 open-webui@latest serve
```

Open http://localhost:8080 and create the admin account. Ctrl+C in the terminal stops Open WebUI. The same `uvx` command starts it again.

- How long did the first start take?
- How much disk space did it use?
- Memory that Open WebUI uses after its first chat:
- Did the LFM3 model appear in the model selector without a connection setting?

## Part 3. Settings

1. Turn off the built-in tools for the model. Go to Workspace > Models, or to Settings > Models as the admin. Open the LFM3 model. Under Capabilities, turn off Builtin Tools. The model then sees only our two functions.
2. Turn on approval. Go to Admin Settings > Interface and switch on the experimental Tool Permissions setting. In a chat, open the + menu, choose Tool Permissions, and pick Ask for approval.
3. Leave Function Calling on its default.

- Did both settings exist under those names?

## Part 4. Course 2

1. Go to Workspace > Tools. Create a tool, paste in all of `get_series_tool.py` from the `Course 2` folder, and save it.
2. Start a new chat. Open the + menu, choose Tools, and switch on County overdose series.
3. Ask questions A and B, each in a new chat.
4. Add `compare_years_tool.py` the same way. Switch on both tools.
5. Ask questions C, D and E, each in a new chat.

For each question, record the function and the arguments on the approval card, and whether the final answer was right.

- A. How many overdose deaths did Birch report each year from 2021 through 2024?
- B. How much did the crude rate change in Alder from 2023 to 2024? (one tool on)
- C. How much did the crude rate change in Alder from 2023 to 2024? (both tools on)
- D. How much did the crude rate change from 2023 to 2024? (no county named)
- E. How many overdose deaths did Birch report in 2020? (a year outside the table)

Then repeat question A five times and question C five times.

- Correct calls for question A, out of five:
- Correct calls for question C, out of five:
- Did the approval card show the arguments before the call ran?
- What did View Result show after a call?
- Did the model ever answer without calling a function?

## Part 5. Course 3

Our documents are a few hundred characters each. With the default settings Open WebUI sends files that small in full. These settings make it retrieve them instead.

1. Go to Settings > Documents. Set Full Text Threshold to 0. Set Top K to 2.
2. Open the LFM3 model again. Under Capabilities, turn on Preload files. Leave Builtin Tools off.
3. Go to Workspace > Knowledge and create a knowledge base named County reports. Use + > Upload files to add six files from the `Course 3` folder: `rate_explanation.md`, `suppression_note.md`, `alder_report.md`, `birch_report.md`, `cobalt_report.md` and `dune_report.md`.
4. For each question, start a new chat, type `#`, pick County reports, and ask.

For each question, record the documents cited and the answer.

- F. How is the crude rate per 100,000 calculated? (Top K 2)
- G. Why was the Cobalt count suppressed? (Top K 2) Did the answer state a cutoff?
- H. How many overdose deaths did Alder report in 2024? (Top K 1)

Now upload `alder_report_correction.md` from the `Course 3` folder to the knowledge base.

- I. How many overdose deaths did Alder report in 2024? (Top K 1)
- J. How many overdose deaths did Alder report in 2024? (Top K 3)
- K. What caused the increase in Alder in 2024? (Top K 3) Did the answer state a cause?

- What does a citation show when you click it?
- Did changing Top K change how many documents were cited?

Last, try the default behavior once. Turn Builtin Tools back on and set Full Text Threshold back to 50000. Ask question H again.

- Did the model search the knowledge base by itself?
- Which documents did it cite, and what did it answer?

## What to send back

Send this file with the results typed in. A screenshot of one approval card and one citation would also help.
