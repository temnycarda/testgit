import tkinter
import random

canvas=tkinter.Canvas(width=600, height=600)
canvas.pack()

def animace():
    global y
    canvas.delete("all")
    y=y+5
    if y>400:
        y=5
    canvas.create_oval(195,y-5,205,y+5, fill="black")
    canvas.after(500, animace)

def start(event):
    animace()

y=0
canvas.bind("<Button-1>", start)

canvas.mainloop()