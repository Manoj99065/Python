
# import pyttsx3 #pip install pyttsx3
# import speech_recognition as sr #pip install speechRecognition
# import datetime
# import wikipedia #pip inst all wikipedia
# import webbrowser
# import os
# import smtplib
# from requests import get
# import pywhatkit as pwk
# import sys
# from pycaw.pycaw import AudioUtilities, ISimpleAudioVolume
# from comtypes import CLSCTX_ALL


# # pyttsx3 function  .

# # sapi5
# #  .1 MICrosoft developed speech API.
# #  .2 Helps in synthesis and recognition of voice.


# ## voiceid
# # .1 voice[0].id =male voice
# # .2 voice[1].id = female voice
# latitude = 40.7128       # example: New York
# longitude = -74.0060

# engine = pyttsx3.init('sapi5')
# voices = engine.getProperty('voices')
# # print(voices[1].id)
# engine.setProperty('voice', voices[0].id)




# #speak ()function

# ## we made a function called speak() at the starting .
# ## speak function convert our text to speech.
# def speak(audio):
#     engine.say(audio)
#     engine.runAndWait()





# ## wishMe function 
# # we will create a main()function , and inside the main() function , we will call our speak function.
# # wishme function make our J.A.R.V.I.S wish or greet the user according to time.


# def wishMe():
#     hour = int(datetime.datetime.now().hour)
#     if hour>=0 and hour<12:
#         speak("Sir Good Morning!")

#     elif hour>=12 and hour<18:
#         speak("Sir Good Afternoon!")   

#     else:
#         speak("Sir Good Evening!")  

#     speak("I am Jarvis Sir. Please tell me how may I help you")       











# ## take command 
# #The next most important thing for our A.I. assistant is that it should take command with the help of the microphone of the
# # user's system. So, now we will make a takeCommand() function.  With the help of the takeCommand() function, our A.I. assistant
# # will return a string output by taking microphone input from the user.
# #Before defining the takeCommand() function, we need to install a module called speechRecognition. 


# def takeCommand():
#     #It takes microphone input from the user and returns string output

#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening...")
#         r.pause_threshold = 0
#         audio = r.listen(source)

#     try:
#         print("Recognizing...")    
#         query = r.recognize_google(audio, language='en-in')
#         print(f"User said: {query}\n")

#     except Exception as e:
#         # print(e)    
#         print("Say that again please...")  
#         return "None"
#     return query











# def takeCommand():
#     #It takes microphone input from the user and returns string output

#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening...")
#         r.pause_threshold = 1
#         audio = r.listen(source)

#     try:
#         print("Recognizing...")    
#         query = r.recognize_google(audio, language='en-in')
#         print(f"User said: {query}\n")

#     except Exception as e:
#         # print(e)    
#         print("Say that again please...")  
#         return "None"
#     return query

    


# def set_volume(level):
#     sessions = AudioUtilities.GetAllSessions()
#     for session in sessions:
#         if session.SimpleAudioVolume:
#             volume = session._ctl.QueryInterface(ISimpleAudioVolume)
#             volume.SetMasterVolume(level, None)

# # Increase volume (example: 70%)
# set_volume(0.7)

# # Decrease volume (example: 30%)
# set_volume(0.3)








# ## sendEmail function are uses to send email to manoj.
# # in this section we can not type any word only speeking to write a complete code.
# def sendEmail(to, content):
#     k='manoj99065@gamil.com'
#     l='manoj981'
#     server = smtplib.SMTP('smtp.gmail.com', 587)
#     server.ehlo()
#     server.starttls()
#     server.login(k,l)
#     server.sendmail(k, to, content)
#     server.close()

# if __name__ == "__main__":
#     wishMe()
#     while True:
#     # if 1:
#         query = takeCommand().lower()

#         # Logic for executing tasks based on query
#         # In the above code, we have used an if statement to check whether Wikipedia is in
#         # the user's search query or not. If Wikipedia is found in the user's search query,
#         # then two sentences from the summary of the Wikipedia page will be converted to 
#         # speech with the speak function's help.
        
        
#         if 'wikipedia' in query:
#             speak('Searching Wikipedia...')
#             query = query.replace("wikipedia", "")
#             results = wikipedia.summary(query, sentences=2)
#             speak("According to Wikipedia")
#             print(results)
#             speak(results)



#         elif 'open youtube' in query:
#             webbrowser.open("youtube.com")




#         elif 'open google' in query:
#             speak("sir, what should i search on google")
#             cm=takeCommand().lower()
#             webbrowser.open(f"{cm}")




#         elif 'open stack overflow' in query:
#             webbrowser.open("stackoverflow.com")


# # 
#         elif 'open Facebook' in query:
#             webbrowser.open("https://open.Facebook.com")



#         elif 'open instagram' in query:
#             webbrowser.open("https ://open.instagram.com")





#         elif 'open spotify ' in query:
#            webbrowser.open("https://open.spotify.com")



#         # elif 'play music' in query:
#         #    music_dir="C:\\Users\\HP\\Music.exe"
#         #    songs=os.listdir(music_dir) 
#         #    rd=random.choice(songs)
#         #    os.startfile(os.path.join(music_dir,rd))



#         # elif 'play video' in query:
#         #     video_dir="Mus"
#         #     video=os.listdir(video_dir)
#         #     os.startfile(os.path.join(video_dir,video[0]))



#         elif 'the time' in query:
#             strTime = datetime.datetime.now().strftime("%H:%M:%S")
#             print(f"{strTime}")
#             speak(f"Sir, the time is {strTime}")
            

#         elif 'open notepad' in query:
#             nPath="C:\\Windows\\notepad.exe"
#             os.startfile(nPath)
            

#         elif "weather" in query:
#             speak("Tell me the city name")
#             city = takeCommand().lower()

#     # Debug: See what city was recognized
#             print("City heard:", city)

#     # If speech was not recognized
#             if city == "none" or city == "":
#                 speak("I could not hear the city name. Please say it again.")
#                 continue

#             apikey = "f7a2c4e80f38c702e20ee6359f233c3e"   # put your real key

#            # Build API URL
#             api = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={apikey}&units=metric"

#             try:
#               data = get(api).json()
#               print(data)  # Debug: see full response

#               if str(data.get("cod")) == "200":
#                 temp = data["main"]["temp"]
#                 description = data["weather"][0]["description"]
#                 speak(f"The temperature in {city} is {temp} degree Celsius with {description}")
#               else:
#                 speak("Sorry, I could not find that city. Please try again.")

#             except Exception as e:
#                 print("Error:", e)
#                 speak("Sorry sir, I could not fetch the weather right now.")


#         # elif "set alarm" in query:
#         #    speak("Tell me the time. Example: 5 30 AM")
#         #    time = takeCommand().lower()   # Example: "12 34 am"

#         #    alarm_time = time.replace(" ", "")   # becomes "1234am"
#         #    speak(f"Setting alarm for {time}")

#         #    while True:
#         #         now = datetime.datetime.now().strftime("%I:%M%p").lower()  # "12:34am"
#         #         now = now.replace(":", "")  # becomes "1234am"

#         #         if now == alarm_time:
#         #            speak("Alarm ringing!")
#         #            break
#         elif "set alarm" in query:
#             speak("Tell me the time in 24-hour format. Example: 00 38 or 17 20")
#             time = takeCommand().lower()

#             # Clean user input
#             time = time.replace(" ", "")
#             time = time.replace(":", "")
#             time = time.replace(".", "")
   
#             # Ensure format is always 4 digits (e.g., 0038, 0905, 1720)
#             time = time.zfill(4)

#             alarm_time = time
#             speak(f"Setting alarm for {time[:2]}:{time[2:]}")

#             while True:
#                 now = datetime.datetime.now().strftime("%H%M")  # 24-hour format

#                 if now == alarm_time:
#                     speak("Alarm ringing!")
#                     break

#         elif "volume up" in query:
#             set_volume(0.9)
#             speak("Volume increased")

#         elif "volume down" in query:
#             set_volume(0.3)
#             speak("Volume decreased")


#         elif 'open vs code' in query:
#             codepath = "C:\\Users\\HP\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
#             os.startfile(codepath)




#         elif 'tell my ip address'in query:
#             ip=get('https://api.ipify.org').text
#             print(f"{ip}")
#             speak(f"your ip address is{ip}")




#         elif 'open command prompt'in query:
#             os.system("start cmd")
            
            
        
        
#         # THis is very important video.
#         elif 'send message' in query:
#             pwk.sendwhatmsg('+917027473954', 'happy birthday dear god bless you ',22,50)
            


#         # play youtube song
#         # elif"play songs on youtube"in query:
#         #     pwk.playonyt("see you again ")


#         # email tho manoj
        
#         elif 'send email to manoj' in query:
#             k="manoj99065@gmail.com"
            
#             try:
#                 speak("What should I say?")
#                 content = takeCommand().lower()
#                 to = "manoj99065@gmail.com"    
#                 sendEmail(to, content)
#                 speak("Email has been sent to manoj !")
#             except Exception as e:
#                 print(e)
#                 speak("Sorry my friend manoj bhai. I am not able to send this email")



# # if we are exit in the program then we can uses this program 
# # sys program are uses tho exit in the program


#         elif'no thanks'in query:
#             speak("Thanks for using me sir, have a good day.")
#             sys.exit()

import pyttsx3  # pip install pyttsx3
import speech_recognition as sr  # pip install SpeechRecognition
import datetime
import wikipedia  # pip install wikipedia
import webbrowser
import os
import smtplib
from requests import get
import pywhatkit as pwk
import sys
import pyautogui

# from ctypes import POINTER, cast
# from comtypes import CLSCTX_ALL
# from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
# from ctypes import POINTER, cast
# from comtypes import CLSCTX_ALL
# from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume


# ------------------- Text-to-Speech ------------------- #
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # Male voice

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

# ------------------- Greeting Function ------------------- #
def wishMe():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Sir Good Morning!")
    elif 12 <= hour < 18:
        speak("Sir Good Afternoon!")
    else:
        speak("Sir Good Evening!")
    speak("I am Jarvis Sir. Please tell me how may I help you")

# ------------------- Take Command ------------------- #
def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
    except Exception:
        print("Say that again please...")
        return "None"
    return query.lower()

# ------------------- Volume Control ------------------- #
# def set_volume(level):
#     sessions = AudioUtilities.GetAllSessions()
#     for session in sessions:
#         if session.SimpleAudioVolume:
#             volume = session._ctl.QueryInterface(ISimpleAudioVolume)
#             volume.SetMasterVolume(level, None)

from pycaw.pycaw import AudioUtilities, ISimpleAudioVolume
from ctypes import POINTER, cast

# def set_volume(level: float):
#     """
#     Safely set volume for all active audio sessions.
#     level: float between 0.0 and 1.0
#     """
#     sessions = AudioUtilities.GetAllSessions()
#     for session in sessions:
#         try:
#             if session.SimpleAudioVolume:
#                 session.SimpleAudioVolume.SetMasterVolume(level, None)
#         except Exception as e:
#             # Skip sessions that do not support volume control
#             continue
#     print(f"Volume set to {int(level*100)}%")

from pycaw.pycaw import AudioUtilities, ISimpleAudioVolume

def set_volume(level: float):
    """
    Set volume for all active audio sessions.
    level: float between 0.0 (mute) and 1.0 (max)
    """
    sessions = AudioUtilities.GetAllSessions()
    for session in sessions:
        try:
            if session.SimpleAudioVolume:
                session.SimpleAudioVolume.SetMasterVolume(level, None)
        except Exception:
            continue
    print(f"Volume set to {int(level*100)}%")

def change_volume(increase=True, step=0.1):
    """
    Increase or decrease volume gradually.
    increase: True = up, False = down
    step: float increment (0.1 = 10%)
    """
    sessions = AudioUtilities.GetAllSessions()
    for session in sessions:
        try:
            if session.SimpleAudioVolume:
                current = session.SimpleAudioVolume.GetMasterVolume()
                new = min(max(current + step if increase else current - step, 0.0), 1.0)
                session.SimpleAudioVolume.SetMasterVolume(new, None)
        except Exception:
            continue
    print(f"Volume {'increased' if increase else 'decreased'}")

def mute_volume():
    """Mute all active audio sessions."""
    sessions = AudioUtilities.GetAllSessions()
    for session in sessions:
        try:
            if session.SimpleAudioVolume:
                session.SimpleAudioVolume.SetMute(1, None)  # 1 = mute
        except Exception:
            continue
    print("All sessions muted")

def unmute_volume():
    """Unmute all active audio sessions."""
    sessions = AudioUtilities.GetAllSessions()
    for session in sessions:
        try:
            if session.SimpleAudioVolume:
                session.SimpleAudioVolume.SetMute(0, None)  # 0 = unmute
        except Exception:
            continue
    print("All sessions unmuted")

def take_screenshot():
    try:
        now = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"screenshot_{now}.png"
        img = pyautogui.screenshot()
        # Save in current working directory
        path = os.path.join(os.getcwd(), filename)
        img.save(path)
        speak(f"Screenshot taken and saved as {filename}")
        print(f"Screenshot saved at: {path}")
    except Exception as e:
        print("Error taking screenshot:", e)
        speak("Sorry, I could not take the screenshot.")

expression = takeCommand().lower()

# Skip if nothing recognized
if expression == "none" or expression.strip() == "":
    speak("I did not get that. Please say the expression again.")
else:
    try:
        # Replace common words with symbols
        expression = expression.replace("plus", "+")
        expression = expression.replace("minus", "-")
        expression = expression.replace("times", "*")
        expression = expression.replace("multiply", "*")
        expression = expression.replace("x", "*")
        expression = expression.replace("divide", "/")
        expression = expression.replace("by", "/")

        # Evaluate safely
        answer = eval(expression)
        print(answer)
        speak(f"The answer is {answer}")
    except Exception as e:
        print("Error:", e)
        speak("Sorry, I could not calculate that expression.")




# ------------------- Send Email ------------------- #
def sendEmail(to, content):
    k = 'manoj99065@gmail.com'
    l = 'manoj981'  # NOTE: replace with actual password or use app password
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login(k, l)
    server.sendmail(k, to, content)
    server.close()

# ------------------- Main Program ------------------- #
if __name__ == "__main__":
    wishMe()
    while True:
        query = takeCommand()

        # ------------------- Wikipedia ------------------- #
        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            print(results)
            speak(results)

        # ------------------- Open Websites ------------------- #
        elif 'open youtube' in query:
            webbrowser.open("https://youtube.com")

        elif 'open google' in query:
            speak("Sir, what should I search on Google?")
            cm = takeCommand()
            webbrowser.open(f"https://www.google.com/search?q={cm}")

        elif 'open stack overflow' in query:
            webbrowser.open("https://stackoverflow.com")

        elif 'open facebook' in query:
            webbrowser.open("https://www.facebook.com")

        elif 'open instagram' in query:
            webbrowser.open("https://www.instagram.com")

        elif 'open spotify' in query:
            webbrowser.open("https://open.spotify.com")

        # ------------------- System Commands ------------------- #
        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            print(strTime)
            speak(f"Sir, the time is {strTime}")

        elif 'open notepad' in query:
            os.startfile("C:\\Windows\\notepad.exe")

        elif 'open vs code' in query:
            os.startfile("C:\\Users\\HP\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe")

        elif 'open command prompt' in query:
            os.system("start cmd")

        elif 'tell my ip address' in query:
            ip = get('https://api.ipify.org').text
            print(ip)
            speak(f"Your IP address is {ip}")

        # ------------------- Volume Control ------------------- #
        # elif 'volume up' in query or 'increase volume' in query:
        #     print("DEBUG: Volume Up recognized")
        #     set_volume(0.9)
        #     speak("volume increased")

        # elif 'volume down' in query or 'decrease volume' in query:
        #     print("DEBUG: Volume Down recognized")
        #     set_volume(0.3)
        #     speak("volume decreased")
        elif 'volume_up' in query or 'increase_volume' in query:
           change_volume(increase=True, step=0.1)
           speak("Volume increased")

        elif 'volume_down' in query or 'decrease_volume' in query:
           change_volume(increase=False, step=0.1)
           speak("Volume decreased")

        elif 'mute_volum' in query or 'mute_device' in query:
            mute_volume()
            speak("Volume muted")

        elif 'unmute_voluem' in query or 'unmute_device 'in query :
            unmute_volume()
            speak("Volume unmuted")
 

        # ------------------- Alarm ------------------- #
        elif "set alarm" in query:
            speak("Tell me the time in 24-hour format. Example: 00 38 or 17 20")
            time = takeCommand()
            time = time.replace(" ", "").replace(":", "").replace(".", "").zfill(4)
            alarm_time = time
            speak(f"Setting alarm for {time[:2]}:{time[2:]}")
            while True:
                now = datetime.datetime.now().strftime("%H%M")
                if now == alarm_time:
                    speak("Alarm ringing!")
                    break
        
        elif "calculate" in query:
           expression = query.replace("calculate", "")
           answer = eval(expression)
           speak(f"The answer is {answer}")
        
        elif "take screenshot" in query:
            take_screenshot()
        # ------------------- Weather ------------------- #
        elif "weather" in query:
            speak("Tell me the city name")
            city = takeCommand()
            if city in ["none", ""]:
                speak("I could not hear the city name. Please say it again.")
                continue
            apikey = "f7a2c4e80f38c702e20ee6359f233c3e"  # Put your real key
            api = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={apikey}&units=metric"
            try:
                data = get(api).json()
                if str(data.get("cod")) == "200":
                    temp = data["main"]["temp"]
                    description = data["weather"][0]["description"]
                    speak(f"The temperature in {city} is {temp} degree Celsius with {description}")
                else:
                    speak("Sorry, I could not find that city. Please try again.")
            except Exception as e:
                print("Error:", e)
                speak("Sorry sir, I could not fetch the weather right now.")

        # ------------------- WhatsApp Message ------------------- #
        elif 'send message' in query:
            pwk.sendwhatmsg('+917027473954', 'Happy Birthday dear! God bless you', 22, 50)
                
        elif "shutdown" in query:
           speak("Shutting down your system")
           os.system("shutdown /s /t 5")
           
        # ------------------- Send Email ------------------- #
        elif 'send email to manoj' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                to = "manoj99065@gmail.com"
                sendEmail(to, content)
                speak("Email has been sent to Manoj!")
            except Exception as e:
                print(e)
                speak("Sorry, I am not able to send this email.")

        # ------------------- EXIT ------------------- #
        elif 'no thanks' in query:
            speak("Thanks for using me sir, have a good day.")
            sys.exit()

        # ------------------- NEW COMMANDS INSERT HERE ------------------- #
        # Example: Open Documents folder
