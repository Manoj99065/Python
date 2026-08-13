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
from config import apikey
import openai
# import pyjokes
import pyautogui

openai.api_key = apikey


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


    elif "weather" in query:
            speak("Tell me the city name")
            city = takeCommand().lower()
            # Debug: See what city was recognized
            print("City heard:", city)
            # If speech was not recognized
            if city == "none" or city == " ":
                speak("I could not hear the city name. Please say it again.")
                return 

            apikey = "f7a2c4e80f38c702e20ee6359f233c3e"   # put your real key

           # Build API URL
            api = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={apikey}&units=metric"

            try:
              data = get(api).json()
              print(data)  # Debug: see full response

              if str(data.get("cod")) == "200":
                temp = data["main"]["temp"]
                description = data["weather"][0]["description"]
                speak(f"The temperature in {city} is {temp} degree Celsius with {description}")
              else:
                speak("Sorry, I could not find that city. Please try again.")

            except Exception as e:
                print("Error:", e)
                speak("Sorry sir, I could not fetch the weather right now.")

    # This function for alam
    elif "set alarm" in query:
            speak("Tell me the time in 24-hour format. Example: 00 38 or 17 20")
            time = takeCommand().lower()

            # Clean user input
            time = time.replace(" ", "")
            time = time.replace(":", "")
            time = time.replace(".", "")
   
            # Ensure format is always 4 digits (e.g., 0038, 0905, 1720)
            time = time.zfill(4)

            alarm_time = time
            speak(f"Setting alarm for {time[:2]}:{time[2:]}")

            while True:
                now = datetime.datetime.now().strftime("%H%M")  # 24-hour format

                if now == alarm_time:
                    speak("Alarm ringing!")
                    break

    
    elif "volume up" in query:
        os.system("nircmd.exe changesysvolume 2000")

    elif "volume down" in query:
        os.system("nircmd.exe changesysvolume -2000")

    # elif "joke" in query:
    #     joke = pyjokes.get_joke()
    #     speak(joke)
    elif "joke" in query or "tell me a joke" in query:
        joke = pyjokes.get_joke()
        jarvis_text.set(joke)
        speak(joke)

        
        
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
    
    elif "remember that" in query:
        speak("What should I remember?")
        data = takeCommand()
        with open("memory.txt","w") as f:
           f.write(data)
           speak("I will remember that.")

    elif "do you remember anything" in query:
        with open("memory.txt","r") as f:
            speak("You asked me to remember " + f.read())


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
        
    
    # elif 'volume up' in query:
    #     set_volume(0.9)
    #     speak("Volume increased")

    # elif 'volume down' in query:
    #     set_volume(0.3)
    #     speak("Volume decreased")

    
    # elif "calculate" in query:
    #     expression = query.replace("calculate", "")
    #     answer = eval(expression)
    #     speak(f"The answer is {answer}")

    # elif "screenshot" in query:
    #     img = pyautogui.screenshot()
    #     img.save("screenshot.png")
    #     speak("Screenshot taken and saved.")
    
    elif "send email" in query:
        try:
            speak("What should I say?")
            content = takeCommand()
            sendEmail("example@gmail.com", content)
            speak("Email sent")
        except:
            speak("Unable to send email")
    
        
            
    elif "shutdown" in query:
        speak("Shutting down your system")
        os.system("shutdown /s /t 5")

    elif "restart" in query:
        speak("Restarting your system")
        os.system("shutdown /r /t 5")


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
