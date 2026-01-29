import speech_recognition as sr

def take_command():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        print("User said:", text)
        return text.lower()
    except Exception as e:
        print("Error:", e)
        return ""
