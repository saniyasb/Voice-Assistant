import speech_recognition as sr
import eel
import pyttsx3

def speak(text):
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)  # Use female voice (optional)
    engine.setProperty('rate', 174)            # Set speed
    engine.say(text)
    engine.runAndWait()

@eel.expose
def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}")
        speak(query)
        return query
    except Exception as e:
        print(f"Error: {str(e)}\n")
        return "Some error occurred. Sorry from Checksum."
