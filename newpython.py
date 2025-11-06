import tkinter as tk
import pyshorteners
def shortned():
  try:
      shortener = pyshorteners.Shortener()
      sort_url = shortener.tinyurl.short(longurl_entry.get())
      short_entry.delete(0, tk.END)
      short_entry.insert(0,sort_url)
  except(Exception):
    short_entry.insert(0,"Something Went wrong")

window = tk.Tk()
window.title('URL Shotner')
window.geometry('500x500')

longurl_label = tk.Label(window,text="Enter Long URL")
longurl_entry = tk.Entry(window,width=100,justify="center")

short_label = tk.Label(window,text="Output shortened URL")
short_entry = tk.Entry(window,width=100,justify="center")
short_button = tk.Button(window,text="Shortened URL",command=shortned)

longurl_label.pack()
longurl_entry.pack()

short_label.pack()
short_entry.pack()
short_button.pack()
window.mainloop()