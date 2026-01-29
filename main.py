from speech_input import take_command
from speech_output import speak
from ai_brain import ask_ai

speak("Hello- love shukla , I am GPT based  your AI agent model-3.5")

while True:
    query = take_command()

    if query == "":
        continue

    if "exit" in query or "stop" in query:
        speak("Goodbye")
        break

    answer = ask_ai(query)
    speak(answer)
