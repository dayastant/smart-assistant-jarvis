import pyttsx3
import speech_recognition as sr
import datetime
import os
import wikipedia
import pywhatkit
import pyautogui


engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')

engine.setProperty('voice', voices[0].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()


speak(
    "Hello sir. I am Jarvis. "
    "System online. Voice module activated. "
    "Wishing you success, good health, and powerful new beginnings. "
    "Reminder: hard work detected, excuses disabled. "
    "Coffee levels recommended at maximum. "
    "Motivation fully charged and confidence upgraded. "
    "Proceed forward—your goals are waiting. "
    "End of announcement."
)

# speak(
#     "வணக்கம் நண்பர்களே. "
#     "நான் டயஸ்தான். "
#     "சிஸ்டம் ஆன்லைன். ஜார்விஸ் தயாராக உள்ளது. "
#     "உங்கள் இலக்குகள் லோட் ஆகிக் கொண்டிருக்கின்றன. "
#     "வெற்றி, ஆரோக்கியம், மற்றும் புதிய ஆரம்பங்கள் உங்கள் பாதையில் செயல்படுத்தப்பட்டுள்ளன. "
#     "குறிப்பு: சோம்பேறித்தனம் டிஸேபிள் செய்யப்பட்டுள்ளது. "
#     "காபி லெவல் மேக்ஸிமம். "
#     "தன்னம்பிக்கை நூறு சதவீதம். "
#     "முன்னேறுங்கள்… உங்கள் நேரம் தொடங்கிவிட்டது."
# )





def command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source,duration=0.8)
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")

    except Exception as e:
        print("Say that again please...")
        speak("Please tell me again")
        query= "none"
    return query


def wishing():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        print("Good Morning Sir!")
        speak("Good Morning Sir!")
    elif 12 <= hour < 18:
        print("Good Afternoon Sir!")
        speak("Good Afternoon Sir!")
    else:
        print("Good Evening Sir!")
        speak("Good Evening Sir!")





if __name__ == "__main__":
    wishing()
    while True:
        query = command().lower()
    
    if 'time' in query:
        strTime = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"Sir, the time is {strTime}")
        print(f"Time: {strTime}")
    
    if 'open notepad' in query:
        speak("Opening Notepad")
        os.startfile("C:\\Windows\\System32\\notepad.exe")
        print("Notepad Opened")
    elif 'open calculator' in query:
        speak("Opening Calculator")
        os.startfile("C:\\Windows\\System32\\calc.exe")
        print("Calculator Opened")
    elif 'open command prompt' in query:
        speak("Opening Command Prompt")
        os.startfile("C:\\Windows\\System32\\cmd.exe")
        print("Command Prompt Opened")
    elif 'open camera' in query:
        speak("Opening Camera")
        os.startfile("C:\\Windows\\System32\\WindowsCamera.exe")
        print("Camera Opened")
    elif 'open chrome' in query:
        speak("Opening Google Chrome")
        os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
        print("Google Chrome Opened")
    elif 'open firefox' in query:
        speak("Opening Mozilla Firefox")
        os.startfile("C:\\Program Files\\Mozilla Firefox\\firefox.exe")
        print("Mozilla Firefox Opened")
    elif 'open edge' in query:
            speak("Opening Microsoft Edge")
            os.startfile("C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe")
            print("Microsoft Edge Opened")
    elif 'open word' in query:
            speak("Opening Microsoft Word")
            os.startfile("C:\\Program Files\\Microsoft Office\\root\\Office16\\WINWORD.EXE")
            print("Microsoft Word Opened")
    elif 'open excel' in query:
            speak("Opening Microsoft Excel")
            os.startfile("C:\\Program Files\\Microsoft Office\\root\\Office16\\EXCEL.EXE")
            print("Microsoft Excel Opened")
    elif 'open powerpoint' in query:
         speak("Opening Microsoft PowerPoint")
         os.startfile("C:\\Program Files\\Microsoft Office\\root\\Office16\\POWERPNT.EXE")
         print("Microsoft PowerPoint Opened")
    elif 'wikipedia' in query:
            speak("Searching Wikipedia...")
            try:
                 query = query.replace("wikipedia", "")
                 results = wikipedia.summary(query, sentences=2)
                 speak("According to Wikipedia")
                 print(results)
                 speak(results)
            except Exception as e:
                 speak("Sorry, I could not find any results on Wikipedia.")
    elif 'play' in query:
            song = query.replace('play', '')
            speak(f'Playing {song}')
            pywhatkit.playonyt(song)
            print(f'Playing {song} on YouTube')
    elif 'screenshot' in query:
            speak("Taking screenshot")
            screenshot = pyautogui.screenshot()
            screenshot.save("screenshot.png")
            speak("Screenshot taken and saved as screenshot.png")
            print("Screenshot taken and saved as screenshot.png")
    elif 'type' in query:
         speak("What should I type?")
         while True:
             text_to_type = command()
             if text_to_type == "stop typing":
                 speak("Stopping typing mode")
                 break
             else:
                pyautogui.write(text_to_type)

    elif 'minimize' in query or 'minimise' in query:
         pyautogui.moveTo(1232, 15)
         pyautogui.leftClick()
         
         
            
