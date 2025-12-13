import tkinter as tk
from tkinter import ttk

class XOGameApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.minsize(400, 400)
        self.title("XO Game - Main Menu")
        self.geometry("800x600")
        
        self.configure(background='#2E2E2E')
        
        container = ttk.Frame(self, style='Container.TFrame')
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TFrame', background='#2E2E2E')
        style.configure('TLabel', background='#2E2E2E', foreground='white')
        style.configure('TButton', font=('Helvetica', 12), padding=10, background='#4CAF50', foreground='black')
        style.map('TButton', background=[('active', '#66BB6A')])
        style.configure('Container.TFrame', background='#2E2E2E')
        
        self.frames = {}
        
        page_classes = (MainMenuPage, OneVsOnePage)
        
        for F in page_classes:
            page_name = F.__name__
            frame = F(parent=container, controller=self)
            self.frames[page_name] = frame

            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("MainMenuPage")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()
        self.title(f"XO Game - {page_name.replace('Page', '')}")


class MainMenuPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        self.grid_rowconfigure((0, 4), weight=1)
        self.grid_columnconfigure((0, 2), weight=1)

        ttk.Label(self, text="Tic-Tac-Toe", font=("Helvetica", 36, "bold")).grid(row=1, column=1, pady=40)
        
        ttk.Button(self, text="1 vs 1 Player", width=25,
                   command=lambda: controller.show_frame("OneVsOnePage")).grid(row=2, column=1, pady=10)
        
        ttk.Button(self, text="Exit", width=25,
                   command=controller.quit).grid(row=3, column=1, pady=30)


class OneVsOnePage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        self.buttons = []
        self.board = [["" for _ in range(3)] for _ in range(3)] 
        self.player = "X"
        
        self.grid_rowconfigure((0, 6), weight=1)
        self.grid_columnconfigure((0, 2), weight=1)
        
        style = ttk.Style()
        style.configure(
            'Border.TFrame',
            borderwidth=3,
            relief="solid",
            bordercolor="#FFD700",
            background="#2E2E2E"
        )
        style.configure(
            'GameBoard.TButton',
            font=("Helvetica", 40, "bold"),
            padding=10,
            borderwidth=0,
            relief="flat",
            background="#444444",
            foreground='white'
        )
        style.map('GameBoard.TButton',
            background=[('active', '#555555')],
            foreground=[('disabled', 'red')]
        )
        
        ttk.Label(self, text="Mode: 1 vs 1 Game", font=("Helvetica", 24)).grid(row=1, column=1, pady=(20, 10))
        
        self.status_label = ttk.Label(
            self, 
            text=f"Player {self.player}'s turn",
            font=("Helvetica", 20, "bold"),
            foreground="#6495ED"
        )
        self.status_label.grid(row=2, column=1, pady=10)
        
        board_frame = ttk.Frame(self, style="Border.TFrame")
        board_frame.grid(row=3, column=1, sticky="nsew", padx=20, pady=20)
        
        self.grid_rowconfigure(3, weight=5) 
        self.grid_columnconfigure(1, weight=5)
        
        for i in range(3):
            board_frame.grid_rowconfigure(i, weight=1)
            board_frame.grid_columnconfigure(i, weight=1)
            
        for i in range(9):
            row = i // 3  
            col = i % 3 

            button = ttk.Button(
                board_frame,
                text="",
                style='GameBoard.TButton',
                command=lambda i=i : self.button_click(i),
            )

            button.grid(
                row=row,
                column=col,
                sticky="nsew",
                padx=1, 
                pady=1
            )
            
            self.buttons.append(button)
            
        ttk.Button(
            self, 
            text="Start New Game", 
            width=20, 
            command=self.New_game
        ).grid(row=4, column=1, pady=(15, 10))

        ttk.Button(self, text="< Back to Main Menu",
                   command=self.back_to_menu_action).grid(row=5, column=1, pady=20)

    def back_to_menu_action(self):
        self.New_game()
        self.controller.show_frame("MainMenuPage")

    def disable_all_buttons(self):
        for button in self.buttons:
            button.config(state="disabled")

    def New_game(self):
        self.board = [["" for _ in range(3)] for _ in range(3)]
        
        for button in self.buttons:
            button.config(text="", state="enabled")
            
        self.player = "X"
        
        self.status_label.config(
            text=f"Player {self.player}'s turn",
            foreground="#6495ED"
        )

    def check_winner(self):
        board = self.board 

        for i in range(3):
            if board[i][0] == board[i][1] == board[i][2] and board[i][0] != "":
                return board[i][0]

        for j in range(3):
            if board[0][j] == board[1][j] == board[2][j] and board[0][j] != "":
                return board[0][j]

        if board[0][0] == board[1][1] == board[2][2] and board[0][0] != "":
            return board[0][0]

        if board[0][2] == board[1][1] == board[2][0] and board[0][2] != "":
            return board[0][2]
        
        return None

    def button_click(self, index):
        row = index // 3
        col = index % 3
        
        if self.board[row][col] != "":
            return 

        self.board[row][col] = self.player
        self.buttons[index].config(text=self.player, state="disabled")
        
        winner = self.check_winner() 

        if winner:
            self.status_label.config(
                text=f"!!! Player {winner} WINS !!!", 
                foreground="red"
            )
            self.disable_all_buttons() 
            
        elif all(cell != "" for row in self.board for cell in row):
            self.status_label.config(
                text="CAT'S GAME! It's a DRAW!",
                foreground="orange"
            )
            self.disable_all_buttons()
            
        else:
            self.player = "O" if self.player == "X" else "X"
            self.status_label.config(
                text=f"Player {self.player}'s turn",
                foreground="#6495ED"
            )

if __name__ == "__main__":
    app = XOGameApp()
    app.mainloop()