# Trial of Ollama and Open WebUI

Allow about an hour on a laptop. Nobody has run these steps from start to finish yet. The Ollama steps come from the first trial run and from Ollama's website. The steps that install Open WebUI come from the README of the Open WebUI desktop app, read on December 23, 2026. The steps inside Open WebUI, from Part 2, step 5, onward, were checked against the screens of Open WebUI 0.14.3 on December 30, 2026. That check ran on Linux, with Open WebUI installed without the desktop app and with its sign-in turned off. Step 6 of Part 2, which creates the account, was read but not run.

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
    - Type a name in the box under **Name**.
    - Type an email address in the box under **Email**.
    - Type a password in the box under **Password**. Keep the password.
    - Select **Create Admin Account**.
    - If a window titled **What's New in Open WebUI** covers the page, select **Okay, Let's Go!** at its lower right.

7. Make sure Ollama is open.

8. Choose the model.
    - Find the model name. It is inside the box where you type, at the lower right of that box.
    - If it reads `lfm3:1.7b-qad-q4_0`, go to step 9.
    - If it reads anything else, such as **Select a model**, select it. A list opens.
    - Select `lfm3:1.7b-qad-q4_0` in the list.

    If the list does not hold `lfm3:1.7b-qad-q4_0`, do these lines and then do step 8 again.

    - Open **Settings**, as in Part 3, step 1.
    - Under the heading **AI**, select **Connections**.
    - Find the row that carries the label **Ollama**. Its address should read `http://localhost:11434`.
    - Turn on the switch at the right end of that row.
    - Select **Save** at the lower right.
    - If a window titled **Unsaved changes** opens, select **Save** in that window too.
    - Select **Back** at the upper-left corner of the Settings page. The page closes and the chat returns.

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

1. Open **Settings**.
    - Look at the left edge of the Open WebUI window. If it shows a narrow column of small pictures with no words, select the top picture. Its label reads **Open Sidebar** when the mouse rests on it. The column widens into a list with words, and it stays wide.
    - Select your name in the lower-left corner of the window. A menu opens.
    - Select **Settings**. The Settings page opens in place of the chat. The list on its left has the headings **Personal**, **Data**, **System**, **AI** and **Capabilities**.

- Was the left edge a narrow column of pictures at first?
- Write the headings in the list of the Settings page if they differ from those five:

### A. Give the model only our functions

2. Under the heading **AI**, select **Models**.

3. Select `lfm3:1.7b-qad-q4_0`. Its settings open.

4. Turn off the built-in tools.
    - Select the row **Features**. A set of switches opens under it.
    - Turn off the switch **Builtin Tools** in that set. Leave the separate row named **Builtin Tools**, further down, as it is.

5. Select **Save & Update** at the lower right. A message reads **Model updated successfully**.

### B. Turn on approval

6. Under the heading **System**, select **Features**.

7. Turn on **Tool Permissions**.
    - Scroll down to the heading **Tools**.
    - Turn on the switch **Tool Permissions**. Open WebUI marks it as experimental.

8. Save the change.
    - Select **Save** at the lower right. A window titled **Unsaved changes** opens and lists the change.
    - Select **Save** in that window too. A message reads **Settings saved successfully!**
    - Select **Back** at the upper-left corner of the Settings page. The page closes and the chat returns.

### C. Function calling

Leave **Function Calling** on **Default**. Change nothing.

- Was the switch **Builtin Tools** in the set under the row **Features**?
- Was **Tool Permissions** on the **Features** page, under the heading **Tools**?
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

4. In Open WebUI, select **Workspace** in the list on the left. If the list is a narrow column of pictures, widen it first, as in Part 3, step 1.

5. Select **Tools** in the row that reads **Models**, **Knowledge**, **Prompts**, **Skills** and **Tools**, near the top of the page.

6. Select **+** at the right end of the row that holds **Search Tools**. Do not select the small arrow next to it. Do not select the **+** in the row of tabs at the very top. An editor opens. It already holds sample code.

7. Click inside the large box that holds code. Replace everything in it with the text you copied.
    - **Windows:** Press Ctrl+A, then Ctrl+V.
    - **Mac:** Press Command+A, then Command+V.

8. Read the name field above the code. It should read `County Overdose Series`. Open WebUI capitalizes each word of the name. Type that name if the field is empty.

9. Save the tool.
    - Select **Save & Create** at the lower right. A window titled **Confirm your action** opens.
    - Select **Confirm**. The list of tools opens, and it holds **County Overdose Series**.

- Did the name and the description fill in by themselves?
- Did a window titled **Confirm your action** appear? If another warning appeared, what did it say?

### B. Questions A and B, with one tool

Do steps 10 to 16 for question A. Then do them again for question B.

10. Select **New Chat** at the top of the list on the left.

11. Read the model name. It is inside the box where you type, at the lower right of that box. It should read `lfm3:1.7b-qad-q4_0`. Select it and change it if it reads something else.

12. Turn on the tool.
    - Select **+** at the lower left of the box where you type. A menu opens.
    - Select **Tools**.
    - Turn on **County Overdose Series**.
    - Press Esc twice. The menu closes.

13. Ask for approval before each call.
    - Select **+** again.
    - Select **Tool Permissions**. It offers **Full access** and **Ask for approval**.
    - Select **Ask for approval**.
    - Press Esc until the menu closes.

14. Type the question and press Enter.

15. Read the call before it runs.
    - Wait until the reply stops at a line that reads **Exploring get_series**, with **Allow** and **Deny** at its right end. This can take a minute or two. Once both tools are on, the line may read **Exploring compare_years**.
    - If the answer arrives with no such line, the model made no call. Write that down and go on to the next question.
    - Select the words **Exploring get_series**. Two lines open under them.
    - Select the line **Allow get_series?**. The arguments appear under the word **INPUT**.
    - Write down the function name and the arguments.
    - Select **Allow**.
    - If the reply stops at another call, do the last four lines again.

16. Read what the function returned.
    - Wait until the answer has ended.
    - Look for the word **OUTPUT** above the answer. If you do not see it, select **Explored get_series**, then select **View Result from get_series**.
    - Read the lines under **OUTPUT**. They are what the function returned.

For each question, record the function, the arguments, and whether the final answer was right.

- A. How many overdose deaths did Birch report each year from 2021 through 2024?
- B. How much did the crude rate change in Alder from 2023 to 2024?

### C. Add the second tool

17. Do steps 1 to 9 again with `compare_years_tool.py`. In step 8, the name should read `Compare Two Years`.

### D. Questions C, D and E, with both tools

Do steps 10 to 16 for each question. In step 12, turn on both **County Overdose Series** and **Compare Two Years**. In steps 15 and 16, the lines end in `compare_years` when the model calls that function.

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

1. Open the document settings.
    - Open **Settings**, as in Part 3, step 1.
    - Under the heading **Capabilities**, select **Documents**.

2. Find **Full Text Threshold (Characters)**, under the heading **Retrieval**. Change `50000` to `0`.

3. Find **Top K**, under the same heading. Change `10` to `2`.

4. Save the changes.
    - Select **Save** at the lower right. A window titled **Unsaved changes** opens and lists both changes.
    - Select **Save** in that window too. A message reads **Settings saved successfully!**

5. Open the model's settings.
    - Under the heading **AI**, select **Models**.
    - Select `lfm3:1.7b-qad-q4_0`.

6. Turn on **Preload files**.
    - Select the row **Features**. A set of switches opens under it.
    - Turn on the switch **Preload files**. If you do not see **Preload files**, turn on **File Upload** first.
    - Leave the switch **Builtin Tools** off.

7. Save the change.
    - Select **Save & Update** at the lower right.
    - Select **Back** at the upper-left corner of the Settings page. Two places read **Back**. Use the one in the corner, above the list on the left. The page closes and the chat returns.

### B. Make the knowledge base

8. Open the list of knowledge bases.
    - Select **Workspace** in the list on the left.
    - Select **Knowledge** in the row that reads **Models**, **Knowledge**, **Prompts**, **Skills** and **Tools**, near the top of the page.

9. Select **+** at the right end of the row that holds **Search Knowledge**. A window titled **Create a knowledge base** opens.

10. Fill in the form.
    - Type `County reports` in the box under **What are you working on?**
    - Type `Short reports about four made-up counties` in the box under **What are you trying to achieve?**
    - Select **Create Knowledge**. The page of the new knowledge base opens.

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

14. Select **New Chat**. Read the model name inside the box where you type, at the lower right of that box. It should read `lfm3:1.7b-qad-q4_0`.

15. Attach the knowledge base.
    - Select **+** at the lower left of the box where you type.
    - Select **Attachments**.
    - Select **Attach Knowledge**.
    - Select **County reports**. It now shows at the top of the box where you type, with the word **Knowledge**.
    - Press Esc if the menu is still open.

16. Type the question and press Enter.

17. Read the sources.
    - Wait until the answer has ended. This can take a few minutes. A line above the answer reads **Retrieved 2 sources**.
    - Select the button under the answer that reads **2 Sources**. The documents are listed under it.
    - The number in both places follows **Top K**.

For each question, record the documents listed as sources and the answer.

- F. How is the crude rate per 100,000 calculated?
- G. Why was the Cobalt count suppressed? Did the answer state a cutoff?

### D. Question H, with Top K at 1

18. Change **Top K** to `1`.
    - Open **Settings**, as in Part 3, step 1.
    - Under the heading **Capabilities**, select **Documents**.
    - Change **Top K** to `1`.
    - Select **Save** at the lower right.
    - Select **Save** in the window titled **Unsaved changes**.
    - Select **Back** at the upper-left corner of the Settings page.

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
    - Open **Settings**, as in Part 3, step 1.
    - Under the heading **Capabilities**, select **Documents**.
    - Change **Top K** to `3`.
    - Select **Save** at the lower right.
    - Select **Save** in the window titled **Unsaved changes**.
    - Select **Back** at the upper-left corner of the Settings page.

24. Do steps 14 to 17 for questions J and K.

- J. How many overdose deaths did Alder report in 2024?
- K. What caused the increase in Alder in 2024? Did the answer state a cause?

- What does a source show when you select it?
- Did a change to **Top K** change how many documents were listed as sources?

### F. The default behavior, once

25. Put the threshold back.
    - Open **Settings**, as in Part 3, step 1.
    - Under the heading **Capabilities**, select **Documents**.
    - Change **Full Text Threshold (Characters)** back to `50000`.
    - Select **Save** at the lower right.
    - Select **Save** in the window titled **Unsaved changes**.

26. Turn the built-in tools back on.
    - Under the heading **AI**, select **Models**.
    - Select `lfm3:1.7b-qad-q4_0`.
    - Select the row **Features**. A set of switches opens under it.
    - Turn on the switch **Builtin Tools** in that set.
    - Select **Save & Update** at the lower right.
    - Select **Back** at the upper-left corner of the Settings page. Use the one in the corner, above the list on the left.

27. Do steps 14 to 17 for question H again.

- Did the model search the knowledge base by itself?
- Which documents did it list as sources, and what did it answer?

## What to send back

Send this file with the results typed in. A screenshot of one approval screen and of one list of sources would also help.
