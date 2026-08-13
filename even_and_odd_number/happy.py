
import pyttsx3 #pip install pyttsx3
import speech_recognition as sr #pip install speechRecognition
import datetime
import wikipedia #pip inst all wikipedia
import webbrowser
import os
import smtplib
from requests import get
import pywhatkit as pwk
import sys


# pyttsx3 function  .

# sapi5
#  .1 MICrosoft developed speech API.
#  .2 Helps in synthesis and recognition of voice.


## voiceid
# .1 voice[0].id =male voice
# .2 voice[1].id = female voice
latitude = 40.7128       # example: New York
longitude = -74.0060

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
# print(voices[1].id)
engine.setProperty('voice', voices[0].id)




#speak ()function

## we made a function called speak() at the starting .
## speak function convert our text to speech.
def speak(audio):
    engine.say(audio)
    engine.runAndWait()





## wishMe function 
# we will create a main()function , and inside the main() function , we will call our speak function.
# wishme function make our J.A.R.V.I.S wish or greet the user according to time.


def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Sir Good Morning!")

    elif hour>=12 and hour<18:
        speak("Sir Good Afternoon!")   

    else:
        speak("Sir Good Evening!")  

    speak("I am Jarvis Sir. Please tell me how may I help you")       











## take command 
#The next most important thing for our A.I. assistant is that it should take command with the help of the microphone of the
# user's system. So, now we will make a takeCommand() function.  With the help of the takeCommand() function, our A.I. assistant
# will return a string output by taking microphone input from the user.
#Before defining the takeCommand() function, we need to install a module called speechRecognition. 


def takeCommand():
    #It takes microphone input from the user and returns string output

    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 0
        audio = r.listen(source)

    try:
        print("Recognizing...")    
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")

    except Exception as e:
        # print(e)    
        print("Say that again please...")  
        return "None"
    return query











def takeCommand():
    #It takes microphone input from the user and returns string output

    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")    
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")

    except Exception as e:
        # print(e)    
        print("Say that again please...")  
        return "None"
    return query









## sendEmail function are uses to send email to manoj.
# in this section we can not type any word only speeking to write a complete code.
def sendEmail(to, content):
    k='manoj99065@gamil.com'
    l='manoj981'
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login(k,l)
    server.sendmail(k, to, content)
    server.close()

if __name__ == "__main__":
    wishMe()
    while True:
    # if 1:
        query = takeCommand().lower()

        # Logic for executing tasks based on query
        # In the above code, we have used an if statement to check whether Wikipedia is in
        # the user's search query or not. If Wikipedia is found in the user's search query,
        # then two sentences from the summary of the Wikipedia page will be converted to 
        # speech with the speak function's help.
        
        
        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            print(results)
            speak(results)



        elif 'open youtube' in query:
            webbrowser.open("youtube.com")




        elif 'open google' in query:
            speak("sir, what should i search on google")
            cm=takeCommand().lower()
            webbrowser.open(f"{cm}")




        elif 'open stack overflow' in query:
            webbrowser.open("stackoverflow.com")


# 
        elif 'open Facebook' in query:
            webbrowser.open("https://open.Facebook.com")



        elif 'open instagram' in query:
            webbrowser.open("https ://open.instagram.com")





        elif 'open spotify ' in query:
           webbrowser.open("https://open.spotify.com")



        # elif 'play music' in query:
        #    music_dir="C:\\Users\\HP\\Music.exe"
        #    songs=os.listdir(music_dir) 
        #    rd=random.choice(songs)
        #    os.startfile(os.path.join(music_dir,rd))



        # elif 'play video' in query:
        #     video_dir="Mus"
        #     video=os.listdir(video_dir)
        #     os.startfile(os.path.join(video_dir,video[0]))



        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"{strTime}")
            speak(f"Sir, the time is {strTime}")
            

        elif 'open notepad' in query:
            nPath="C:\\Windows\\notepad.exe"
            os.startfile(nPath)
            f7a2c4e80f38c702e20ee6359f233c3e

        elif "tell me weather" in query:
           speak("Tell me the city name")
           city = takeCommand().lower()
           apikey = "f7a2c4e80f38c702"   # put your key here
           api = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={apikey}&units=metric"
           data = get(api).json()
           if city == "none":
             speak("I could not hear the city name, please say it again.")
             continue

           if data["cod"] == 200:
               temp = data["main"]["temp"]
               description = data["weather"][0]["description"]
               speak(f"The temperature in {city} is {temp} degree Celsius with {description}")
           else:
               speak("Sorry, I could not find that city.")



        elif 'open vs code' in query:
            codepath = "C:\\Users\\HP\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(codepath)




        elif 'tell my ip address'in query:
            ip=get('https://api.ipify.org').text
            print(f"{ip}")
            speak(f"your ip address is{ip}")




        elif 'open command prompt'in query:
            os.system("start cmd")
            
            
        
        
        # THis is very important video.
        elif 'send message' in query:
            pwk.sendwhatmsg('+917027473954', 'happy birthday dear god bless you ',22,50)
            


        # play youtube song
        # elif"play songs on youtube"in query:
        #     pwk.playonyt("see you again ")


        # email tho manoj
        
        elif 'send email to manoj' in query:
            k="manoj99065@gmail.com"
            
            try:
                speak("What should I say?")
                content = takeCommand().lower()
                to = "manoj99065@gmail.com"    
                sendEmail(to, content)
                speak("Email has been sent to manoj !")
            except Exception as e:
                print(e)
                speak("Sorry my friend manoj bhai. I am not able to send this email")



# if we are exit in the program then we can uses this program 
# sys program are uses tho exit in the program


        elif'no thanks'in query:
            speak("Thanks for using me sir, have a good day.")
            sys.exit()