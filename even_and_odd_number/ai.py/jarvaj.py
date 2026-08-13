# project code.
import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import smtplib
from requests import get
import pywhatkit as pwk
import sys
import tkinter as tk
from tkinter import *
import threading
import math

# ----------------- AI SETUP -----------------
from ai_engine import OpenAI
from config import apikey

client = OpenAI(api_key=apikey)
chat_history = []


def ask_ai(prompt):
    """Send prompt to GPT-4o-mini (new OpenAI API format)"""

    # Add user message to chat history
    chat_history.append({"role": "user", "content": prompt})

    # Correct API call (2024–2025 syntax)
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=chat_history
    )

    # Extract AI message (correct syntax)
    ai_msg = response.choices[0].message.content

    # Add assistant reply to history
    chat_history.append({"role": "assistant", "content": ai_msg})

    return ai_msg



def speak(text):
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    engine.setProperty('rate', 220)

    engine.say(text)
    engine.runAndWait()
    engine.stop()


# MAIN FUNCTIONS
def wishMe():
    hour = int(datetime.datetime.now().hour)

    if hour < 12:
        speak("Good Morning Sir")
    elif hour < 18:
        speak("Good Afternoon Sir")
    else:
        speak("Good Evening Sir")

    speak("I am Jarvis Sir. Please tell me how may I help you.")


def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        jarvis_text.set("Listening...")
        root.update()
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        jarvis_text.set("Recognizing...")
        root.update()
        query = r.recognize_google(audio, language='en-in')
        user_text.set(f"You said: {query}")

    except:
        jarvis_text.set("Say that again please...")
        return "none"

    return query


def sendEmail(to, content):
    email = "your_email@gmail.com"
    password = "your_app_password"

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(email, password)
    server.sendmail(email, to, content)
    server.close()


def runJarvis():
    """Run Jarvis in a separate thread so GUI won't freeze"""
    thread = threading.Thread(target=runJarvis_thread, daemon=True)
    thread.start()


def ask_ai(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    return response["choices"][0]["message"]["content"]


def runJarvis_thread():
    query = takeCommand().lower()
    if query == "none":
        return

    if "wikipedia" in query:
        speak("Searching Wikipedia...")
        query = query.replace("wikipedia", "")
        results = wikipedia.summary(query, sentences=2)
        jarvis_text.set(results)
        speak(results)

    elif "open youtube" in query:
        webbrowser.open("https://youtube.com")

    elif "open facebook" in query:
        webbrowser.open("https://facebook.com")

    elif "open google" in query:
        speak("What should I search?")
        cm = takeCommand().lower()
        webbrowser.open(f"https://www.google.com/search?q={cm}")

    elif "youtube" in query:
        speak("What should I search on YouTube?")
        jarvis_text.set("What should I search on YouTube?")
        search_query = takeCommand().lower()

        if search_query != "none":
            speak(f"Searching {search_query} on YouTube")
            jarvis_text.set(f"Searching: {search_query}")
            webbrowser.open(f"https://www.youtube.com/results?search_query={search_query}")

    elif "time" in query:
        strTime = datetime.datetime.now().strftime("%H:%M:%S")
        jarvis_text.set(f"Time: {strTime}")
        speak(f"Sir, the time is {strTime}")

    elif "ip address" in query:
        ip = get("https://api.ipify.org").text
        jarvis_text.set(f"Your IP: {ip}")
        speak(f"Your IP is {ip}")

    elif "open notepad" in query:
        os.startfile("C:\\Windows\\notepad.exe")

    elif "open vs code" in query:
        path = "C:\\Users\\HP\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
        os.startfile(path)

    elif "send email" in query:
        try:
            speak("What should I say?")
            content = takeCommand()
            sendEmail("example@gmail.com", content)
            speak("Email sent")
        except:
            speak("Unable to send email")

    elif "no thanks" in query or "quit" in query:
        speak("Thanks for using me Sir. Have a good day.")
        root.destroy()
        sys.exit()

    else:
        ai_reply = ask_ai(query)
        jarvis_text.set(ai_reply)
        speak(ai_reply)


# ----------------------- GUI SETUP -----------------------

root = tk.Tk()
root.title("Jarvis Assistant")
root.geometry("520x700")
root.config(bg="black")

# ---- Title ----
title = Label(root, text="JARVIS AI", font=("Arial", 28, "bold"),
              bg="black", fg="#00aaff")
title.pack(pady=10)

# ---- CANVAS FOR ANIMATED AI RING ----
canvas = tk.Canvas(root, width=350, height=350, bg="black", highlightthickness=0)
canvas.pack(pady=10)

outer = canvas.create_oval(40, 40, 310, 310, outline="#0088ff", width=10)
inner = canvas.create_oval(60, 60, 290, 290, outline="#44ccff", width=4)

angle = 0  # animation phase


def animate_ring():
    global angle

    angle += 4
    pulsing = 8 * math.sin(math.radians(angle))

    canvas.coords(outer, 40 - pulsing, 40 - pulsing, 310 + pulsing, 310 + pulsing)
    canvas.coords(inner, 60 - pulsing / 2, 60 - pulsing / 2,
                  290 + pulsing / 2, 290 + pulsing / 2)

    glow = int((math.sin(math.radians(angle * 2)) + 1) * 120)
    color_outer = f"#00{format(glow, '02x')}ff"
    color_inner = f"#44{format(glow, '02x')}ff"

    canvas.itemconfig(outer, outline=color_outer)
    canvas.itemconfig(inner, outline=color_inner)

    root.after(40, animate_ring)


animate_ring()

# ---- TEXT OUTPUT ----
user_text = StringVar()
jarvis_text = StringVar()

Label(root, text="User:", font=("Arial", 14, "bold"),
      bg="black", fg="#00aaff").pack()
Label(root, textvariable=user_text, font=("Arial", 12),
      bg="black", fg="white", wraplength=450).pack(pady=5)

Label(root, text="Jarvis:", font=("Arial", 14, "bold"),
      bg="black", fg="#00aaff").pack()
Label(root, textvariable=jarvis_text, font=("Arial", 12),
      bg="black", fg="#00ddff", wraplength=450).pack(pady=5)

# ---- BUTTONS ----
Button(root, text="🎤 Speak", font=("Arial", 18, "bold"), command=runJarvis,
       bg="#00aaff", fg="black", width=15).pack(pady=20)

Button(root, text="❌ Exit", font=("Arial", 16, "bold"), command=root.destroy,
       bg="#ff0033", fg="white", width=15).pack(pady=10)

wishMe()
root.mainloop()
