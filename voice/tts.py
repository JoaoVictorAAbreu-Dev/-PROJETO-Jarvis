import pyttsx3

engine = pyttsx3.init()

engine.setProperty("rate", 180)
engine.setProperty("volume", 1.0)


def speak(text):
    print(f"\nJARVIS: {text}\n")

    engine.say(text)
    engine.runAndWait()