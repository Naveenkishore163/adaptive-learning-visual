import tkinter as tk
import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  
engine.setProperty('rate', 150)

def speak_text():
    engine.say("Welcome to Adaptive Learning Project")
    engine.runAndWait()

root = tk.Tk()
root.title("Adaptive Learning")
root.geometry("400x200")

label = tk.Label(root, text="Click to Speak", font=("Arial", 20))
label.pack(pady=20)

button = tk.Button(root, text="Speak", command=speak_text, font=("Arial", 16))
button.pack(pady=20)

root.mainloop()
