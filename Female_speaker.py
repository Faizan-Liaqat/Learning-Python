import pyttsx3


def speak(text):
    engine = pyttsx3.init("sapi5")
    voice = engine.getProperty("voices")
    engine.setProperty("voice", voice[1].id)
    engine.say(text)
    engine.runAndWait()


# Example: Speak a message
while True:
    speak("Hello, this is a test of the text-to-speech functionality in Python.")

