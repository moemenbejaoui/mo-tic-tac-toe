# The Mo Tic-Tac-Toe V1 — The Classic Version

**Mo Tic-Tac-Toe V1** is a two-player desktop Tic-Tac-Toe game built with Python and Tkinter. This project marks my first practical step into game development and graphical user interface (GUI) design, focusing on clean architecture, responsive UI behavior, and proper application deployment.

---

## Project Goal & Context

This project represents my inaugural experience in the domain of game development and GUI design. The primary objective was to create a foundational, fully functional Tic-Tac-Toe (Two-Player) application. Through this process, I explored essential game development concepts such as core game logic, state management, UI responsiveness, and final application deployment.

---

## 🛠️ Technology Stack

**Language:** Python 3  
**Rationale:** Chosen for its readability, rapid development capabilities, and extensive library support.

**GUI Framework:** Tkinter / ttk  
**Rationale:** Used to build a clean, native, and cross-platform graphical interface. The ttk themed widgets provided modern styling.

**Deployment:** PyInstaller  
**Rationale:** Utilized to package the entire application—including the Python interpreter and Tkinter—into a single, standalone `.exe` file for easy distribution on Windows.

---

## ✨ Key Learnings & Features

- **Logic and State Management:** Implemented efficient checks for all win conditions (rows, columns, diagonals) and draw scenarios. Developed clean reset mechanisms for the internal game state, allowing smooth game restarts and navigation back to the main menu.
- **Responsive Design:** Designed the UI using weighted grid geometry management, enabling the 3×3 game board to scale proportionally with the main window size and maintain consistency across different screen resolutions.
- **User Interface:** Applied a high-contrast color scheme and distinct button styling to improve readability and user engagement.
- **Keyboard Shortcut:** Added a keyboard shortcut (`R`) to instantly reset the game board during gameplay.

---

##  How to Run the Game

### Option 1: Using the Standalone Executable (Recommended)

1. Download the `mo_tictactoe_v1.exe` file from the project’s releases section.
2. Double-click the file to launch the game.

*No Python installation is required.*

---

### Option 2: Running from Source Code

**Prerequisites:**  
- Python 3 installed

**Run:**
```bash
python main.py
## Future Plans (V2 & Beyond)

This project establishes the core architecture for the Mo Tic-Tac-Toe series. Planned future improvements include:

V2 — AI Opponent: Implementing a 1 vs Computer mode using the minimax algorithm for intelligent, strategic gameplay.

V3 — Scalability: Supporting custom board sizes (e.g., 5×5) and configurable win conditions similar to Connect Four.

V4 — Customization: Adding player-defined colors, themes, and UI personalization options.