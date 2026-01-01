import pyttsx3
import speech_recognition as sr
import datetime
import os
import wikipedia
import pywhatkit
import pyautogui

# ================= VOICE ENGINE =================
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # Change index for different voices
engine.setProperty('rate', 160)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# ================= START MESSAGE =================
speak("வணக்கம். நான் ஜார்விஸ். அனைத்து அமைப்புகளும் ஆன்லைன். குரல் மாட்யூல் செயல்படுத்தப்பட்டுள்ளது. உங்களுக்கு உதவ தயாராக இருக்கிறேன்.")

# ================= SPEECH RECOGNITION =================
def command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source, duration=0.8)
        audio = r.listen(source)

    try:
        query = r.recognize_google(audio, language='ta-IN')
    except sr.UnknownValueError:
        try:
            query = r.recognize_google(audio, language='en-IN')
        except sr.UnknownValueError:
            speak("மன்னிக்கவும். புரியவில்லை. மீண்டும் சொல்லுங்கள்.")
            return "none"

    print(f"User said: {query}")
    return query.lower()

# ================= GREETING =================
def wishing():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("காலை வணக்கம். ஜார்விஸ் தயாராக உள்ளது.")
    elif hour < 18:
        speak("மதிய வணக்கம். ஜார்விஸ் செயல்பாட்டில் உள்ளது.")
    else:
        speak("மாலை வணக்கம். ஜார்விஸ் ஆன்லைன்.")

# ================= MAIN PROGRAM =================
if __name__ == "__main__":
    wishing()

    while True:
        query = command()
        if query == "none":
            continue

        if 'நேரம்' in query or 'time' in query:
            now = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"இப்போது நேரம் {now}")
            print(now)

        elif 'நோட்பேட்' in query or 'open notepad' in query:
            speak("நோட்பேட் திறக்கப்படுகிறது")
            os.startfile("C:\\Windows\\System32\\notepad.exe")

        elif 'கால்குலேட்டர்' in query or 'open calculator' in query:
            speak("கால்குலேட்டர் திறக்கப்படுகிறது")
            os.startfile("C:\\Windows\\System32\\calc.exe")

        elif 'cmd' in query or 'கமாண்ட்' in query:
            speak("கமாண்ட் ப்ராம்ட் திறக்கப்படுகிறது")
            os.startfile("C:\\Windows\\System32\\cmd.exe")

        elif 'க்ரோம்' in query or 'open chrome' in query:
            speak("கூகுள் க்ரோம் திறக்கப்படுகிறது")
            os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")

        elif 'எட்ஜ்' in query or 'open edge' in query:
            speak("மைக்ரோசாஃப்ட் எட்ஜ் திறக்கப்படுகிறது")
            os.startfile("C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe")

        elif 'விக்கிப்பீடியா' in query or 'wikipedia' in query:
            speak("விக்கிப்பீடியாவில் தேடப்படுகிறது")
            search = query.replace("விக்கிப்பீடியா", "").replace("wikipedia", "")
            try:
                result = wikipedia.summary(search, sentences=2)
                speak(result)
            except:
                speak("மன்னிக்கவும். தகவல் கிடைக்கவில்லை.")

        elif 'பாடு' in query or 'play' in query:
            song = query.replace("பாடு", "").replace("play", "")
            speak(f"{song} இசைக்கப்படுகிறது")
            pywhatkit.playonyt(song)

        elif 'ஸ்கிரீன்' in query or 'screenshot' in query:
            speak("ஸ்கிரீன் ஷாட் எடுக்கப்படுகிறது")
            pyautogui.screenshot().save("screenshot.png")
            speak("ஸ்கிரீன் ஷாட் சேமிக்கப்பட்டது")

        elif 'டைப்' in query or 'type' in query:
            speak("என்ன டைப் செய்ய வேண்டும்?")
            while True:
                text = command()
                if 'நிறுத்து' in text or 'stop typing' in text:
                    speak("டைப்பிங் நிறுத்தப்பட்டது")
                    break
                pyautogui.write(text + " ")

        elif 'வெளியேறு' in query or 'exit' in query or 'stop' in query:
            speak("ஜார்விஸ் நிறுத்தப்படுகிறது. நன்றி.")
            break
