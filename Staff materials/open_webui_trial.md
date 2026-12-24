# Trial of Ollama and Open WebUI

Allow about an hour on a laptop. Nobody has run these steps from start to finish yet. The Ollama steps come from the first trial run and from Ollama's website. The Open WebUI steps come from the Open WebUI documentation and from the README of the Open WebUI desktop app, both read on December 23, 2026.

The trial answers four questions.

1. Does Ollama's own chat window do what Course 1 needs?
2. Does LFM3-1.7B call the two functions correctly?
3. Does Open WebUI show a call for approval before the call runs?
4. Does Open WebUI retrieve our seven small documents one at a time?

## How to run the trial

- Follow each step exactly as written. Do not fix a step from memory.
- Each line under a step is one action. Do the lines from top to bottom.
- Some steps have lines for **Windows** and lines for **Mac**. Do only the lines for your computer.
- "Select" means click it once with the mouse.
- Words in **bold** are words this sheet expects on your screen. When your screen shows other words, write the words you see.
- Type each result after its colon or its question mark.

## Before you start

You need 8 GB of memory. On Windows, you need 15 GB of free internal storage, or you may use 14 GB of internal storage and supplement it with external storage (a thumb drive, an external hard drive, etc.) that has at least 2 GB of free capacity. On a Mac, you need 10 GB of free internal storage, or you may use 9 GB of internal storage with the same external storage.

- Use a Windows PC with an Intel or AMD processor, or a Mac with Apple silicon. Open WebUI 0.14.3 does not install on an Intel Mac, and it may not install on an ARM Windows laptop.
- The computer runs Windows 10 (version 22H2) or newer, or macOS 14 (Sonoma) or newer.
- To keep the model on external storage, do the steps under "The model on external storage (optional)" in `course1_setup.md`, in the `Setup` folder inside `Course 1`, when Part 1 reaches them.

Record these first. The section "What you need" in `course1_setup.md` says where to find both numbers.

- Memory installed in the computer:
- Free internal storage before you install anything:

## Part 1. Ollama and the course model

### A. Follow the student setup sheet

1. Open the student setup sheet in your web browser: https://github.com/LukeJamesMiller/AI-Health-Innovators/blob/main/Course%201/Setup/course1_setup.md

2. Do Part 1 of that sheet, steps 1 to 26, as a student would.

Record these as you go.

- Steps of the setup sheet that did not match the screen, with what the screen showed:
- Step 8. Did Ollama ask about an account? Write the exact words of the choice you selected:
- Step 17. What name does the terminal window show in its title bar?
- Step 20. Write the last line of the terminal when the download ended:
- Step 23. Write the exact words of the menu entry that opens a chat:
- Step 24. Where in the window is the model name?
- Step 26. How many seconds did the answer take?
- Free internal storage after Ollama and the model are installed:

### B. Three runs in Ollama's chat window

Each run starts in a new chat.

- How do you start a new chat in Ollama? Write the words on the button, or where the button is:

**Run A. The question alone.**

3. Start a new chat. Type this question and press Enter.

    ```
    How did the crude rate change in Alder from 2023 to 2024?
    ```

- Run A. Did the answer state any numbers? Write them:
- Run A. Seconds until the answer ended:

**Run B. The question with two rows and the definitions, pasted in.**

4. Start a new chat. Copy everything in this box, paste it into the box where you type, and press Enter. To copy the box from this page, select the copy icon at its right end.

    ```
    How did the crude rate change in Alder from 2023 to 2024?

    county,year,deaths,population,crude_rate
    Alder,2023,20,100000,20.0
    Alder,2024,30,120000,25.0

    deaths is the number of overdose deaths reported for the county in that year.
    population is the number of people who lived in the county in that year.
    crude_rate is the crude rate per 100,000. It is the number of overdose deaths for every 100,000 residents.
    ```

- Run B. Did the answer give 20.0 and 25.0?
- Run B. Seconds until the answer ended:

**Run C. The question with two files attached.**

5. Start a new chat.

6. Open the `Course 1` folder, as in steps 2, 4 and 5 of the setup sheet. Open the `Common files` folder inside it. Place that window and the Ollama window side by side, so that you can see both.

7. Drag `data_dictionary.md` from the `Common files` window onto the Ollama window and let go.

8. Drag `overdose_table.csv` onto the Ollama window the same way.

9. Type the question from Run A and press Enter.

- Run C. Did Ollama accept `data_dictionary.md`?
- Run C. Did Ollama accept `overdose_table.csv`?
- Run C. If Ollama refused a file, what did it say?
- Run C. Did the answer give 20.0 and 25.0?
- Run C. Seconds until the answer ended:
- Is there a **+** button next to the box where you type? Write what it offers:
- Did any answer show the model's thinking before the answer?

### C. Memory and settings

10. Right after Run C, read how much memory is in use.
    - **Windows:**
        - Hold Ctrl and Shift and press Esc. Task Manager opens.
        - If Task Manager is a small window, select **More details**.
        - Select **Performance**, then **Memory**.
        - Read the number under **In use**.
    - **Mac:**
        - Hold Command and press the space bar.
        - Type `Activity Monitor` and press Return.
        - Select **Memory** at the top of the window.
        - Read **Memory Used** at the bottom.

- Memory in use while Ollama holds the model:

11. Close Ollama.
    - **Windows:**
        - Find the Ollama icon near the clock, at the lower-right corner of the screen. Select the small arrow there if you do not see the icon.
        - Right-click the icon and select **Quit Ollama**.
    - **Mac:**
        - Select the Ollama icon in the menu bar at the top of the screen.
        - Select **Quit Ollama**.

12. Read the memory in use again.

- Memory in use after Ollama is closed:

13. Open Ollama again and open its settings.
    - Select the menu in the upper-left corner of the Ollama window.
    - Select **Settings**.

- Write the exact name of the setting that shows where models are stored:
- Write the names of the other settings on that page:
- If you used external storage, did the model's files appear in `ollama-models` on the drive?

## Part 2. Install Open WebUI

Open WebUI installs through its desktop app. This part needs no terminal.

1. Download the installer. It is about 130 MB.
    - **Windows:** Select this link: https://github.com/open-webui/desktop/releases/latest/download/open-webui-x64-setup.exe
    - **Mac:** Select this link: https://github.com/open-webui/desktop/releases/latest/download/open-webui-arm64.dmg

2. Run the installer.
    - **Windows:**
        - In your Downloads folder, double-click `open-webui-x64-setup.exe`.
        - If a blue box says **Windows protected your PC**, select **More info**, then select **Run anyway**.
        - Leave every choice as the installer offers it. Select the button that continues until the installer finishes.
    - **Mac:**
        - In your Downloads folder, double-click `open-webui-arm64.dmg`. A window opens.
        - Drag the Open WebUI icon onto the **Applications** folder in that window.
        - Select **Applications** in the list on the left of a Finder window.
        - Double-click **Open WebUI**.
        - If the Mac asks whether you want to open it, select **Open**.

- Did the computer show a security warning? Write what it said:
- Write the title of each screen the installer showed:

3. Open the Open WebUI app if it did not open by itself.
    - **Windows:** Select the Start button, type `Open WebUI` and press Enter.
    - **Mac:** Double-click **Open WebUI** in your Applications folder.

4. Select **Get Started**. The app downloads Open WebUI and installs it. Leave every option as the app offers it. Keep the laptop connected to the internet.

5. Wait until Open WebUI opens inside the app. If a welcome page shows a **Get started** button, select it.

- Minutes from step 4 until Open WebUI opened:

6. Create the first account. This account is the administrator. It is stored on this laptop only.
    - Type a name.
    - Type an email address.
    - Type a password. Keep the password.
    - Select the button that creates the account.

7. Make sure Ollama is open.

8. Choose the model.
    - At the top of the chat page, select the model name. A list opens.
    - Select `lfm3:1.7b-qad-q4_0`.

    If the list does not hold `lfm3:1.7b-qad-q4_0`, do these lines and then do step 8 again.

    - Open the administrator's settings, as in Part 3, step 1.
    - Select **Connections**.
    - Turn on **Ollama API**. Its address should read `http://localhost:11434`.
    - Select **Save**.

9. Type this question and press Enter.

    ```
    What is 12 divided by 4?
    ```

- Did `lfm3:1.7b-qad-q4_0` appear in the list without a change to **Connections**?
- Did the answer say 3?
- Free internal storage after Open WebUI is installed:
- Memory in use after this first chat, read as in Part 1, step 10:

10. Close the Open WebUI app. Open it again, as in step 3.

- Did Open WebUI start again without a new install? How many seconds did it take?

## Part 3. Settings

1. Open the administrator's settings.
    - Select your name in the lower-left corner of the Open WebUI window.
    - Select **Settings**. The list on the left has a section for the administrator.

    If you see no section for the administrator, select your name, then **Admin Panel**, then **Settings**. Use that page wherever this sheet says "admin section".

- Which of the two ways showed the administrator's settings?

### A. Give the model only our functions

2. In the admin section, select **Models**.

3. Select `lfm3:1.7b-qad-q4_0`. Its settings open.

4. Under **Capabilities**, turn off **Builtin Tools**.

5. Select **Save**.

### B. Turn on approval

6. In the admin section, select **Features**.

7. Turn on **Tool Permissions**. Open WebUI marks it as experimental.

8. Select **Save**.

### C. Function calling

Leave **Function Calling** on **Default**. Change nothing.

- Was **Builtin Tools** under **Capabilities**?
- Was **Tool Permissions** under **Features**?
- Names on your screen that differed from this part:

## Part 4. Course 2

### A. Add the first tool

1. In the `AI-Health-Innovators-main` folder, open the `Course 2` folder.

2. Open `get_series_tool.py` in a text editor. Do not double-click the file.
    - **Windows:** Right-click the file. Select **Open with**, then **Notepad**.
    - **Mac:** Hold Control and click the file. Select **Open With**, then **TextEdit**.

3. Copy all of the text.
    - **Windows:** Press Ctrl+A, then Ctrl+C.
    - **Mac:** Press Command+A, then Command+C.

4. In Open WebUI, select **Workspace** in the list on the left.

5. Select **Tools** at the top of the page.

6. Select **+**, then select **Create**. An editor opens.

7. Click inside the large box that holds code. Replace everything in it with the text you copied.
    - **Windows:** Press Ctrl+A, then Ctrl+V.
    - **Mac:** Press Command+A, then Command+V.

8. Read the name field above the code. It should read `County overdose series`. Type that name if the field is empty.

9. Select **Save**. If a warning asks you to confirm, confirm it.

- Did the name and the description fill in by themselves?
- If a warning appeared, what did it say?

### B. Questions A and B, with one tool

Do steps 10 to 16 for question A. Then do them again for question B.

10. Select **New Chat** at the top of the list on the left.

11. Read the model name at the top of the page. It should read `lfm3:1.7b-qad-q4_0`. Select it and change it if it reads something else.

12. Turn on the tool.
    - Select **+** next to the box where you type.
    - Select **Tools**.
    - Turn on **County overdose series**.

13. Ask for approval before each call.
    - Select **+** again.
    - Select **Tool Permissions**.
    - Select **Ask for approval**.

14. Type the question and press Enter.

15. The reply stops and shows **Allow** and **Deny**. Before you select either one, write down the function name and the arguments, if the screen shows them. Then select **Allow**.

16. When the answer has ended, select **View Result from County overdose series** and read what the function returned.

For each question, record the function, the arguments, and whether the final answer was right.

- A. How many overdose deaths did Birch report each year from 2021 through 2024?
- B. How much did the crude rate change in Alder from 2023 to 2024?

### C. Add the second tool

17. Do steps 1 to 9 again with `compare_years_tool.py`. In step 8, the name should read `Compare two years`.

### D. Questions C, D and E, with both tools

Do steps 10 to 16 for each question. In step 12, turn on both **County overdose series** and **Compare two years**.

- C. How much did the crude rate change in Alder from 2023 to 2024?
- D. How much did the crude rate change from 2023 to 2024?
- E. How many overdose deaths did Birch report in 2020?

Question D names no county. Question E asks for a year that is outside the table.

### E. Repeats

Ask question A five more times, each in a new chat with one tool on. Ask question C five more times, each in a new chat with both tools on.

- Correct calls for question A, out of five:
- Correct calls for question C, out of five:
- Did the screen show the function name and the arguments before the call ran?
- What did **View Result from** show after a call?
- Did the model ever answer without calling a function?
- Did **Tool Permissions** stay on **Ask for approval** from one chat to the next?

## Part 5. Course 3

Our documents are a few hundred characters each. With its default settings, Open WebUI sends files that small to the model in full. These settings make it search the files instead.

### A. Settings

1. Open the admin section of the settings, as in Part 3, step 1. Select **Documents**.

2. Find **Full Text Threshold (Characters)**. Change `50000` to `0`.

3. Find **Top K**. Change `10` to `2`.

4. Select **Save**.

5. In the admin section, select **Models**. Then select `lfm3:1.7b-qad-q4_0`.

6. Under **Capabilities**, turn on **Preload files**. If you do not see **Preload files**, turn on **File Upload** first. Leave **Builtin Tools** off.

7. Select **Save**.

### B. Make the knowledge base

8. Open the list of knowledge bases.
    - Select **Workspace** in the list on the left.
    - Select **Knowledge** at the top of the page.

9. Select **Create**.

10. Fill in the form.
    - Type `County reports` as the name.
    - Type `Short reports about four made-up counties` as the description.
    - Select the button that creates the knowledge base.

11. Select **+** next to **Search Files**. Then select **Upload files**. A window for choosing files opens.

12. Choose the six files below.
    - In the window, go to the `Course 3` folder inside `AI-Health-Innovators-main`.
    - Hold Ctrl on Windows, or Command on a Mac, and click each of the six files.
    - Select **Open**.

    The six files:

    - `rate_explanation.md`
    - `suppression_note.md`
    - `alder_report.md`
    - `birch_report.md`
    - `cobalt_report.md`
    - `dune_report.md`

13. Wait until the page lists all six files and none of them says **Failed**.

- Did all six files finish without **Failed**?
- Minutes from step 12 until the files were ready:

### C. Questions F and G, with Top K at 2

Do steps 14 to 17 for each question.

14. Select **New Chat**. Read the model name at the top. It should read `lfm3:1.7b-qad-q4_0`.

15. Attach the knowledge base.
    - Select **+** next to the box where you type.
    - Select **Attachments**, then **Attach Knowledge**.
    - Select **County reports**.

16. Type the question and press Enter.

17. When the answer has ended, read the sources listed under it.

For each question, record the documents listed as sources and the answer.

- F. How is the crude rate per 100,000 calculated?
- G. Why was the Cobalt count suppressed? Did the answer state a cutoff?

### D. Question H, with Top K at 1

18. Change **Top K** to `1`.
    - Open the admin section of the settings and select **Documents**.
    - Change **Top K** to `1`.
    - Select **Save**.

19. Do steps 14 to 17 for question H.

- H. How many overdose deaths did Alder report in 2024?

### E. Questions I, J and K, with the correction added

20. Open the knowledge base. Select **Workspace**, then **Knowledge**, then **County reports**.

21. Add the correction.
    - Select **+** next to **Search Files**. Then select **Upload files**.
    - Select `alder_report_correction.md` in the `Course 3` folder.
    - Select **Open**.
    - Wait until the file is listed and does not say **Failed**.

22. Do steps 14 to 17 for question I. **Top K** is still `1`.

- I. How many overdose deaths did Alder report in 2024?

23. Change **Top K** to `3`.
    - Open the admin section of the settings and select **Documents**.
    - Change **Top K** to `3`.
    - Select **Save**.

24. Do steps 14 to 17 for questions J and K.

- J. How many overdose deaths did Alder report in 2024?
- K. What caused the increase in Alder in 2024? Did the answer state a cause?

- What does a source show when you select it?
- Did a change to **Top K** change how many documents were listed as sources?

### F. The default behavior, once

25. Put the threshold back.
    - Open the admin section of the settings and select **Documents**.
    - Change **Full Text Threshold (Characters)** back to `50000`.
    - Select **Save**.

26. Turn the built-in tools back on.
    - In the admin section, select **Models**. Then select `lfm3:1.7b-qad-q4_0`.
    - Under **Capabilities**, turn on **Builtin Tools**.
    - Select **Save**.

27. Do steps 14 to 17 for question H again.

- Did the model search the knowledge base by itself?
- Which documents did it list as sources, and what did it answer?

## What to send back

Send this file with the results typed in. A screenshot of one approval screen and of one list of sources would also help.
