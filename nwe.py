import tkinter as tk
from tkinter import messagebox
def loggin():
  username = "aul1234"
  pasword = "a#1234%"
  if username_Entry.get() == username and password_Entry.get() == pasword:
    messagebox.showinfo(title='Loging Success',message="Loging successifully")
  else:
    messagebox.showerror(title="Error",message="Invalid Input")
    
    
window = tk.Tk()

window.title("ME VS ME")
window.geometry('500x600')
window.config(bg='#333333')
frame = tk.Frame(bg='#333333')
# Creating widgets

loging_label = tk.Label(frame,text="Login",bg='#333333',fg='#FF3399',font=("Arial",30))

username_label = tk.Label(frame,text="Username",bg='#333333',fg='#FFFFFF',font=("Arial",17))
username_Entry = tk.Entry(frame,font=("Arial",15))

password_label = tk.Label(frame,text="Password",bg='#333333',fg='#FFFFFF',font=("Arial",17))
password_Entry = tk.Entry(frame,show='*',font=("Arial",15))

login_buttom = tk.Button(frame,text='Login'
        ,bg='#FF3399',fg='#FFFFFF',font=("Arial",15),activebackground='#FF3399',
        activeforeground='#FFFFFF',border=6,relief= 'raised',command=loggin)

# placing the widget on the screen
loging_label.grid(row=0,column=0,columnspan=3,sticky='news',pady=40)

username_label.grid(row=1,column=0)
username_Entry.grid(row=1,column=1,pady=20)

password_label.grid(row=2,column=0)
password_Entry.grid(row=2,column=1)

login_buttom.grid(row=3,column=0,columnspan=3,pady=30)

frame.pack()
window.mainloop()