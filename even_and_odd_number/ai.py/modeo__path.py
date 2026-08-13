# main.py
import os
import openai
import speech_recognition as sr
import webbrowser
import datetime
import random
from config import apikey  # your API key from config.py

# Set OpenAI API key
openai.api_key = apikey

# Global chat history
chatStr = ""

# Function to speak text
def say(text):
    os.system(f'say "{text}"')

# Function to send queries to GPT-3.5-turbo
def chat(query):
    global chatStr
    print(chatStr)
    chatStr += f"Harry: {query}\nJarvis: "
    
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful AI assistant."},
            {"role": "user", "content": chatStr}
        ],
        temperature=0.7,
        max_tokens=256
    )
    
    reply = response['choices'][0]['message']['content']
    say(reply)
    chatStr += f"{reply}\n"
    return reply

# Function to save AI response to a file
def ai(prompt):
    text = f"OpenAI response for Prompt: {prompt} \n*************************\n\n"
    
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful AI assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=256
    )
    
    reply = response['choices'][0]['message']['content']
    text += reply

    if not os.path.exists("Openai"):
        os.mkdir("Openai")

    filename = "_".join(prompt.split())[:50] + ".txt"  # avoid long filenames
    with open(f"Openai/{filename}", "w") as f:
        f.write(text)

# Function to listen to user voice commands
def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        audio = r.listen(source)
        try:
            print("Recognizing...")
            query = r.recognize_google(audio, language="en-in")
            print(f"User said: {query}")
            return query
        except Exception:
            return "Some Error Occurred. Sorry from Jarvis"

# Main program
if __name__ == '__main__':
    print('Welcome to Jarvis A.I')
    say("Jarvis A.I")
    
    while True:
        print("Listening...")
        query = takeCommand()

        # Open specific websites
        sites = [
            ["youtube", "https://www.youtube.com"],
            ["wikipedia", "https://www.wikipedia.com"],
            ["google", "https://www.google.com"],
        ]
        for site in sites:
            if f"open {site[0]}".lower() in query.lower():
                say(f"Opening {site[0]} sir...")
                webbrowser.open(site[1])

        # Open music
        if "open music" in query.lower():
            musicPath = "/Users/harry/Downloads/downfall-21371.mp3"  # replace with your music path
            os.system(f"open {musicPath}")

        # Tell the time
        elif "the time" in query.lower():
            hour = datetime.datetime.now().strftime("%H")
            minute = datetime.datetime.now().strftime("%M")
            say(f"Sir, the time is {hour} bajke {minute} minutes")

        # Open apps (macOS examples)
        elif "open facetime" in query.lower():
            os.system("open /System/Applications/FaceTime.app")
        elif "open pass" in query.lower():
            os.system("open /Applications/Passky.app")

        # Use AI for a prompt
        elif "using artificial intelligence" in query.lower():
            ai(prompt=query)

        # Quit Jarvis
        elif "jarvis quit" in query.lower():
            say("Goodbye, sir.")
            exit()

        # Reset chat history
        elif "reset chat" in query.lower():
            chatStr = ""

        # Chat normally
        else:
            print("Chatting...")
            chat(query)
