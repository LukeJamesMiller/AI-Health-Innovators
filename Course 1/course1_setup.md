# Course 1 setup

NRT AI-Health Innovators. Generative AI and AI-Powered Applications.

> Draft. These steps have not been tested on a laptop yet.

Part 1 gets you ready for Week 1. Part 2 gets you ready for Week 3. Both parts need an internet connection.

## Part 1. Before Week 1: Ollama and the model

1. Go to https://github.com/LukeJamesMiller/AI-Health-Innovators. Press the green Code button, then press Download ZIP. Unzip the file. The Course 1 files are in the folder named `Course 1`. Keep every file in that folder.
2. Download Ollama from https://ollama.com/download and install it. Open Ollama.
3. Open a terminal. On Windows, open the Start menu, type `cmd` and press Enter. On a Mac, open the Terminal app.
4. Type this command in the terminal and press Enter. It downloads the course model. The download is about 1 GB.

```
ollama pull lfm3:1.7b-qad-q4_0
```

5. Go to Ollama's chat window. Choose `lfm3:1.7b-qad-q4_0` from the list of models.
6. Send this test question.

```
What is 12 divided by 4?
```

### A completed example

Every worksheet asks you to record a run this way. Your model's words will differ.

- What the model was given: only the question "What is 12 divided by 4?"
- What the model said: "12 divided by 4 is 3."
- What you checked, and against what: I divided 12 by 4 on a calculator and got 3. The answer is right.

### If something goes wrong

- The model is not in the list. Run the command in step 4 again and wait until it finishes.
- Ollama shows no chat window. Type `ollama run lfm3:1.7b-qad-q4_0` in the terminal and chat there.
- An answer takes more than a minute. Close your other programs and try again. Tell your instructor before Week 1 if it stays slow.

## Part 2. Before Week 3: the AI Health Data Explorer

1. Download Python from https://www.python.org/downloads/ and install it. Install version 3.11 or newer.
2. Open a terminal in the `Course 1` folder. On Windows, open the `Course 1` folder in File Explorer, click the address bar, type `cmd` and press Enter. On a Mac, open Terminal, type `cd` and a space, drag the `Course 1` folder into the Terminal window, and press Return.
3. Install the two packages the explorer needs. Use the line for your computer.

Windows:

```
py -m pip install streamlit ollama
```

Mac:

```
python3 -m pip install streamlit ollama
```

4. Make sure Ollama is open. Then start the explorer. Use the line for your computer.

Windows:

```
py -m streamlit run course1_explorer.py --server.address 127.0.0.1
```

Mac:

```
python3 -m streamlit run course1_explorer.py --server.address 127.0.0.1
```

The terminal may ask for an email address the first time. Press Enter to skip it. Your browser then opens the explorer.

5. Press Send the message to the model. An answer about Alder appears under Run 1.
6. To stop the explorer, click the terminal and press Ctrl+C. To start it again, repeat steps 2 and 4.

### If something goes wrong

- A red box says it failed to connect to Ollama. Open Ollama and press Send again.
- A red box says the model was not found. Finish step 4 of Part 1.
- The terminal says `py` or `python3` is not found. Close the terminal, open a new one, and try again. Install Python again if that fails.
- The browser does not open. Go to http://127.0.0.1:8501 in your browser.

## Links

- Course files: https://github.com/LukeJamesMiller/AI-Health-Innovators
- Ollama download: https://ollama.com/download
- LFM3 model tag: https://ollama.com/library/lfm3:1.7b-qad-q4_0
- Liquid AI setup: https://docs.liquid.ai/deployment/on-device/ollama
- Python downloads: https://www.python.org/downloads/
