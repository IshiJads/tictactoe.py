from tkinter import *
import tkinter as tk
GUI = Tk()
from tkinter import messagebox
GUI.config(background = "pink")
GUI.title("Practice")
GUI.geometry("700x900")

board = [""]*9
current_player = "X"

def check_winner():
    wins = [
(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)
    ]
    for a, b, c in wins:
        if board[a] == board[b] == board[c] !="":
            return board[a]
        
    return None


def on_click(i):
    global current_player
    if board[i]=="":
        board[i] = current_player
        buttons[i]["text"] = current_player
        buttons[i]["state"] = "disabled"
        winner = check_winner()
        if winner : 
            messagebox.showinfo("Game Over",f"Player {winner} wins!")
            for btn in buttons:
                btn["state"] = "disabled"
        elif "" not in board:
            messagebox.showinfo("Game Over",f"It's a draw.")
            for btn in buttons:
                btn["state"] = "disabled"
        if current_player == "X" : 
            current_player = "O"
        else:
            current_player = "X"
        turn.config(text=f"Player {current_player}'s turn")

turn=Label(GUI,text=f"Player {current_player}'s turn",bg="pink3",fg="LightPink4",font=("times",25,"bold"))
turn.place(x=250, y=50)

f = Frame(GUI)
f.pack(pady = 100)
buttons = []
for i in range (9):
    btn = tk.Button(f,text = "", width = 10, height = 6, highlightbackground="pink", fg = "pink", font=("times",25,"bold"), command = lambda i=i : on_click (i))
    btn.grid(row = i//3, column = i%3)
    buttons.append(btn)

reset = Button(GUI,text = "Reset Game")
reset.place(x = 250, y = 700)

GUI.mainloop()