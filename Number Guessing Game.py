# -*- coding: utf-8 -*-
"""
Created on Sat Aug 15 09:40:10 2026

@author: mdasi
"""
count=1
def c1():
    global count
    global a,b,c,e
    a=int(entry1.get())
    b=int(entry2.get())
    c=int(entry3.get())
    e=random.randrange(a,b+1)
    frame1.grid_remove()
    frame2.grid(column=1,row=0)
    text1="Number of attempt left=",c
    label6.config(text=text1)
    if count==1:
        messagebox.showinfo("Instructions","You need to guess a number between your given range(including the extremes) in your given numbers of attempts.Enjoy the game.")
    count+=1
def c2():
    global d,c
    d=int(entry4.get())
    c-=1
    if c>-1:
        if d>e:
            messagebox.showinfo("Incorrect!","Your guess is high.")
        elif d<e:
            messagebox.showinfo("Incorrect!","Your guess is low.")
        else:
            messagebox.showinfo("Correct","Your guess is Correct.")
            label7.config(text="You Won!")
            button6.grid(column=1,row=7)
            label7.grid(column=1,row=6)
            
            c+=1
        text1="Number of attempt left=",c
        label6.config(text=text1)
    else:
        messagebox.showerror("Error","Maximum attempt reached!")
        text1="The correct number is:",e
        label6.config(text="Number of attempt Exceeded!")
        label7.config(text=text1)
        label7.grid(column=1,row=6)
def c3():
    frame2.grid_remove()
    frame1.grid(column=1,row=0)
    label7.grid_forget()
def c5():
        frame2.grid_remove()
        frame1.grid(column=1,row=0)
        label7.grid_forget()
def c4():
    app.destroy()
import tkinter
import random
from tkinter import messagebox
app=tkinter.Tk()
app.title("Number Guessing Game")
app.resizable(False,False)
frame1=tkinter.Frame(app,bg="pink")
frame1.grid(column=1,row=0)
frame2=tkinter.Frame(app,bg="pink")
label1=tkinter.Label(frame1,text="Welcome to the game!",bg="black",font=("impact",15),fg="white")
label1.grid(column=1,row=0)
label2=tkinter.Label(frame1,text="Enter the range here:",bg="Yellow")
label2.grid(column=1,row=1)
label4=tkinter.Label(frame1,text="Enter the number of chances here:",bg="Yellow")
label4.grid(column=1,row=5)
label3=tkinter.Label(frame1,text="to",bg="Yellow")
label3.grid(column=1,row=3)
entry1=tkinter.Entry(frame1,width=10,bd=5,bg="skyblue")
entry1.grid(column=1,row=2)
entry2=tkinter.Entry(frame1,width=10,bd=5,bg="skyblue")
entry2.grid(column=1,row=4)
entry3=tkinter.Entry(frame1,width=10,bd=5,bg="skyblue")
entry3.grid(column=1,row=6)
button1=tkinter.Button(frame1,text="Start",bg="red",font=("impact",15),fg="black",bd=9,command=c1)
button1.grid(column=1,row=7)
button5=tkinter.Button(frame1,text="Exit",bd=4,command=c4)
button5.grid(column=1,row=8)
label5=tkinter.Label(frame2,text="Enter Your guess here:",bg="black",font=("impact",10),fg="white")
label5.grid(column=1,row=0)
entry4=tkinter.Entry(frame2,width=10,bd=5,bg="skyblue")
entry4.grid(column=1,row=1)
label6=tkinter.Label(frame2,text="",bg="Yellow")
label6.grid(column=1,row=2)
label7=tkinter.Label(frame2,text="",bg="Yellow")
button2=tkinter.Button(frame2,text="Check",bg="red",font=("impact",10),fg="black",bd=9,command=c2)
button2.grid(column=1,row=3)
button3=tkinter.Button(frame2,text="Back",bd=4,command=c3)
button3.grid(column=1,row=4)
button4=tkinter.Button(frame2,text="Exit",bd=4,command=c4)
button4.grid(column=1,row=5)
button6=tkinter.Button(frame2,text="New game",bd=6,command=c5,bg="green",fg="Black",font=("Impact",10))
app.mainloop()