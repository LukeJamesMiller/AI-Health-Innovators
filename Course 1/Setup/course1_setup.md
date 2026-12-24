# Course 1 setup

NRT AI-Health Innovators. Generative AI and AI-Powered Applications.

> Draft. A staff member is testing these steps on a laptop. If a step does not match your screen, stop and tell your instructor the step number.

This sheet gets your computer ready for Course 1. Part 1 gets you ready for Week 1. Part 2 gets you ready for Week 3. Both parts need an internet connection.

## How to use this sheet

- Keep this page open in your web browser while you work.
- Do the steps in order. Do not skip a step.
- Each line under a step is one action. Do the lines from top to bottom.
- Some steps have lines for **Windows** and lines for **Mac**. Do only the lines for your computer.
- "Select" means click it once with the mouse.
- Words in **bold** are words you will see on your screen.
- Text in a gray box is text to type or copy exactly.
- Your computer may hide the last part of a file's name. `OllamaSetup.exe` may show as `OllamaSetup`.

## What you need

You need 8 GB of memory. On Windows, you need 10 GB of free internal storage, or you may use 9 GB of internal storage and supplement it with external storage (a thumb drive, an external hard drive, etc.) that has at least 2 GB of free capacity. On a Mac, you need 5 GB of free internal storage, or you may use 4 GB of internal storage with the same external storage.

- Your computer runs Windows 10 (version 22H2) or newer, or macOS 14 (Sonoma) or newer. A Chromebook, a tablet or a phone will not work.
- You are allowed to install programs on the computer. On a Mac, you know the computer's password.
- Your internet connection can handle the downloads. They total about 3.5 GB on Windows and about 1.5 GB on a Mac.
- No graphics card (GPU) is needed.

To check your memory and your free storage:

- **Windows:**
    - Select the Start button, type `about your pc` and press Enter.
    - Read the line **Installed RAM**. That number is your memory.
    - Select the Start button, type `storage settings` and press Enter.
    - Read the free space for the drive marked **(C:)**.
- **Mac:**
    - Select the Apple menu at the top-left corner of the screen.
    - Select **About This Mac**. Read the line **Memory**.
    - Select **More Info** and scroll to **Storage**. It shows how much storage is available.

## Part 1. Before Week 1: Ollama and the model

Part 1 takes about 30 minutes, plus the time your downloads take.

### A. Get the course files

1. Select this link: https://github.com/LukeJamesMiller/AI-Health-Innovators/archive/refs/heads/main.zip

    Your browser downloads a file named `AI-Health-Innovators-main.zip`.

2. Open your Downloads folder.
    - **Windows:**
        - Hold the Windows key and press E. The Windows key has the Windows logo on it. A File Explorer window opens.
        - Select **Downloads** in the list on the left.
    - **Mac:**
        - Select the Finder icon in the Dock. It is the blue face.
        - Select **Downloads** in the list on the left.

3. Unzip the file.
    - **Windows:**
        - Right-click `AI-Health-Innovators-main.zip`. Its icon has a zipper on it. Do not double-click it. Double-clicking only looks inside the file.
        - Select **Extract All...**.
        - Select **Extract**.
    - **Mac:**
        - If you see a folder named `AI-Health-Innovators-main` and no ZIP file, your Mac has already unzipped the file. Go to step 4.
        - Otherwise, double-click `AI-Health-Innovators-main.zip`.

4. Open the folder named `AI-Health-Innovators-main`. If the only thing inside is another folder with the same name, open that one too.

    You should now see seven folders and one file. One of the folders is named `Course 1`.

5. Open the `Course 1` folder. It holds six folders and one file. The folders are `Setup`, `Common files`, `Week 1`, `Week 2`, `Week 3` and `Project`. Leave every file where it is and do not rename anything.

### B. Install Ollama

Ollama is the program that runs the AI model on your computer.

6. Download the Ollama installer. The Windows file is about 2 GB. Wait until the download finishes.
    - **Windows:** Select this link: https://ollama.com/download/OllamaSetup.exe
    - **Mac:** Select this link: https://ollama.com/download/Ollama.dmg

7. Install Ollama.
    - **Windows:**
        - In your Downloads folder, double-click `OllamaSetup.exe`. *Be patient.  It may take a moment for the dialog to pop up.  If you double click multiple times, it will open multiple installers*
        - Select **Install**.
        - Wait until the installer finishes.
    - **Mac:**
        - In your Downloads folder, double-click `Ollama.dmg`. A window opens.
        - Drag the Ollama icon onto the **Applications** folder in that window.
        - Select **Applications** in the list on the left of a Finder window.
        - Double-click **Ollama**.
        - If the Mac asks whether you want to open it, select **Open**.

8. Ollama opens. If it asks you to sign in or to create an account, select **No thanks, I'll use Ollama locally**. This course needs no account.
    - **Windows:** If no Ollama window opens, select the Start button, type `Ollama` and press Enter.
    - **Mac:** If Ollama asks to install its command line tool, allow it. Type your Mac's password if it asks.

9. Leave Ollama open.

### C. Download the course model

The course model is named `lfm3:1.7b-qad-q4_0`. You find it on Ollama's website, copy one command, and paste the command into a terminal. A terminal is a window where you type commands. The same steps work for any other model.

If you will keep the model on external storage, do the steps under "The model on external storage (optional)" before step 10.

10. Open a new tab in your web browser. To open a tab, press Ctrl+T on Windows or Command+T on a Mac. Type `ollama.com` in the address bar at the top and press Enter. Do not sign in.

11. At the top of the page, select **Models**. If you do not see **Models**, select the button with three lines at the top right of the page, then select **Models**.

12. Select the box that reads **Search models**, type `lfm3` and press Enter.

13. Select the model named exactly `lfm3`. It is first in the list. Skip every name that has a dash or a slash in it, such as `lfm3-omni`.

14. On the `lfm3` page, scroll down past the heading **Applications** to the heading **Models**. Select **View all tags** at the right end of that line.

15. In the list, select `lfm3:1.7b-qad-q4_0`.

16. Near the top of the page, under the model's name, a box shows this command.

    ```
    ollama run lfm3:1.7b-qad-q4_0
    ```

    Select the icon at the right end of that box. It looks like two overlapping squares. It copies the command.

17. Open a terminal.
    - **Windows:**
        - Hold the Windows key and press X.
        - Let go of both keys.
        - Press I. A window with a dark or blue background opens.
    - **Mac:**
        - Hold Command and press the space bar.
        - Type `Terminal` and press Return. A window opens.

18. Paste the command into the terminal.
    - **Windows:** Press Ctrl+V.
    - **Mac:** Press Command+V.

    The last line in the terminal now ends with `ollama run lfm3:1.7b-qad-q4_0`.

19. Press Enter. The download starts. It is about 1 GB. Lines that begin with `pulling` show the progress.

20. Wait until the last line begins with `>>>`. The download is done, and the model is running inside the terminal.

21. Type `/bye` and press Enter. Then close the terminal window.

### D. Ask the model a question in Ollama

22. Go back to the Ollama window.

23. Open a chat. Skip this step if the window already shows a box for typing a message.
    - Select the menu in the upper-left corner of the Ollama window.
    - Select **Chat**.

24. Choose the model.
    - Next to the box where you type, select the model name. A list opens.
    - Select `lfm3:1.7b-qad-q4_0`. If the list is long, type `lfm3` in the list's search field.
    - Do not choose a model that has a cloud icon. A cloud model does not run on your computer.

25. Select the box where you type. Type this question and press Enter.

    ```
    What is 12 divided by 4?
    ```

26. Read the answer. It should say 3. The first answer can be slow, because the model has to load.

Your computer is ready for Week 1.

### A completed example

Every worksheet asks you to record a run this way. Your model's words will differ.

- What the model was given: only the question "What is 12 divided by 4?"
- What the model said: "12 divided by 4 is 3."
- What you checked, and against what: I divided 12 by 4 on a calculator and got 3. The answer is right.

### If something goes wrong in Part 1

- **Your browser asks whether to keep a downloaded file.** Select **Keep**. Every link in this sheet goes to Ollama, to Python or to the course files.
- **Nothing opens when you press the Windows key and X, then I.** Right-click the Start button. Select **Terminal** or **Windows PowerShell**.
- **The line you pasted is not the command.** You copied something else. Press the Backspace key until the line is empty. Then do steps 16 and 18 again.
- **The terminal says `ollama` is not recognized, or `command not found`.** Close the terminal. Make sure Ollama is open, as in step 8. Then do steps 17 to 19 again. On a Mac, close Ollama and open it again first, and allow it to install its command line tool.
- **The download stops with an error.** Press the Up arrow key, then press Enter. The same command runs again, and the download continues.
- **`lfm3:1.7b-qad-q4_0` is not in Ollama's list of models.** The command you copied was for a different version. Do steps 10 to 21 again. In step 15, select the line that ends in `1.7b-qad-q4_0`.
- **Ollama asks you to sign in when you send a message.** You chose a cloud model. Do step 24 again and choose `lfm3:1.7b-qad-q4_0`.
- **An answer takes more than a minute.** Close your other programs and ask again. Tell your instructor before Week 1 if it stays slow.

### The model on external storage (optional)

Do these steps after step 9 and before step 10. They tell Ollama to keep its models on your external drive.

1. Plug in the drive.

2. Make a folder named `ollama-models` on the drive.
    - **Windows:**
        - Hold the Windows key and press E.
        - Select the drive in the list on the left.
        - Right-click an empty part of the window.
        - Select **New**, then **Folder**.
        - Type `ollama-models` and press Enter.
    - **Mac:**
        - Select the Finder icon in the Dock.
        - Select the drive in the list on the left.
        - Select **File** at the top of the screen, then **New Folder**.
        - Type `ollama-models` and press Return.

3. Open Ollama's settings.
    - Select the menu in the upper-left corner of the Ollama window.
    - Select **Settings**.

4. Find the setting that shows where models are stored. It shows the location of a folder. Change it to the `ollama-models` folder on your drive. Ask your instructor if you cannot find the setting.

5. Close Ollama and open it again.
    - **Windows:**
        - Find the Ollama icon near the clock, at the lower-right corner of the screen. Select the small arrow there if you do not see the icon.
        - Right-click the icon and select **Quit Ollama**.
        - Select the Start button, type `Ollama` and press Enter.
    - **Mac:**
        - Select the Ollama icon in the menu bar at the top of the screen.
        - Select **Quit Ollama**.
        - Open **Ollama** from your Applications folder.

Keep the drive plugged in whenever you use Ollama.

## Part 2. Before Week 3: Python and the AI Health Data Explorer

The AI Health Data Explorer is a program in the `Common files` folder, inside your `Course 1` folder. It is written in Python, so your computer needs Python to run it. You do not write any Python. Part 2 takes about 20 minutes.

### A. Install Python

1. Download the Python installer.
    - **Windows:** Select this link: https://www.python.org/ftp/python/3.14.11/python-3.14.11-amd64.exe
    - **Mac:** Select this link: https://www.python.org/ftp/python/3.14.11/python-3.14.11-macos11.pkg

2. Install Python.
    - **Windows:**
        - In your Downloads folder, double-click `python-3.14.11-amd64.exe`.
        - At the bottom of the window, select the box next to **Add python.exe to PATH**, so that the box shows a check mark.
        - Select **Install Now**.
        - If Windows asks whether to allow the app to make changes, select **Yes**.
        - When the window says **Setup was successful**, select **Close**.
    - **Mac:**
        - In your Downloads folder, double-click `python-3.14.11-macos11.pkg`.
        - Select **Continue** on each screen.
        - Select **Agree** when it asks.
        - Select **Install**.
        - Type your Mac's password and select **Install Software**.
        - When the window says **The installation was successful**, select **Close**.

### B. Start the explorer

3. Open a terminal in your `Common files` folder.
    - **Windows:**
        - Open your `Course 1` folder in File Explorer. Part 1, steps 2, 4 and 5 show the way.
        - Open the `Common files` folder inside it.
        - Click the empty space at the right end of the address bar at the top of the window. The folder's location turns into highlighted text.
        - Type `powershell` and press Enter. A window with a dark or blue background opens. Its last line ends with `Common files>`.
    - **Mac:**
        - Open your `Course 1` folder in Finder, so that you can see the `Common files` folder. Part 1, steps 2, 4 and 5 show the way.
        - Open a terminal, as in Part 1, step 17.
        - Type `cd` and then one space. Do not press Return yet.
        - Drag the `Common files` folder from the Finder window onto the terminal window.
        - Press Return.

4. Install the two packages that the explorer needs. Copy the line for your computer, paste it into the terminal and press Enter.

    **Windows:**

    ```
    py -m pip install streamlit ollama
    ```

    **Mac:**

    ```
    python3 -m pip install streamlit ollama
    ```

    - To copy a line from this page, select the copy icon at the right end of its gray box.
    - To paste, press Ctrl+V on Windows or Command+V on a Mac.
    - Many lines scroll by. Yellow warning lines are fine.
    - Wait until the lines stop and the last line ends with `Common files>` on Windows or with `%` on a Mac. This takes a few minutes.

5. Make sure Ollama is open, as in Part 1, step 8.

6. Start the explorer. Copy the line for your computer, paste it into the terminal and press Enter.

    **Windows:**

    ```
    py -m streamlit run course1_explorer.py --server.address 127.0.0.1
    ```

    **Mac:**

    ```
    python3 -m streamlit run course1_explorer.py --server.address 127.0.0.1
    ```

    The first time, the terminal asks for an email address. Type nothing and press Enter.

7. Your web browser opens a page titled **AI Health Data Explorer**. Leave the terminal window open while you use the page.

8. On the page, select **Send the message to the model**. An answer about Alder appears under **Run 1**.

9. Stop the explorer when you are done.
    - Select the terminal window.
    - Hold Ctrl and press C. On a Mac, the key is Control, not Command.
    - Close the terminal window.

To start the explorer again later, do steps 3, 5 and 6.

### If something goes wrong in Part 2

- **Windows says `py` is not recognized.** Close the terminal. Do step 2 again, then step 3.
- **The Mac asks to install the command line developer tools.** Select **Cancel**. Do step 2 again. Then close the terminal and do step 3 again.
- **The terminal says that `course1_explorer.py` does not exist.** The terminal is not in your `Common files` folder. Close it and do step 3 again.
- **A red box on the page says it failed to connect to Ollama.** Open Ollama. Then select **Send the message to the model** again.
- **A red box on the page says the model was not found.** Do Part 1, section C.
- **The browser does not open.** Open your web browser, type `http://127.0.0.1:8501` in the address bar and press Enter.
- **The Mac asks whether Python may accept incoming network connections.** Select **Deny**. The explorer still works.

## Links

- Course files: https://github.com/LukeJamesMiller/AI-Health-Innovators
- Ollama download: https://ollama.com/download
- LFM3 model tag: https://ollama.com/library/lfm3:1.7b-qad-q4_0
- Liquid AI setup: https://docs.liquid.ai/deployment/on-device/ollama
- Python downloads: https://www.python.org/downloads/
