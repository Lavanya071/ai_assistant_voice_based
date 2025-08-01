import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
import os
import sys

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 170)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Female voice

def talk(text):
    print("🎙️ LAVI:", text)
    engine.say(text)
    engine.runAndWait()

def take_command():
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎧 Listening...")
        listener.adjust_for_ambient_noise(source)
        try:
            audio = listener.listen(source, timeout=5)
        except sr.WaitTimeoutError:
            talk("No voice detected. Please try again.")
            return ""
    try:
        command = listener.recognize_google(audio).lower().strip()
        print("🗣️ You said:", command)
    except sr.UnknownValueError:
        talk("Sorry, I didn't catch that. Can you say it again?")
        return ""
    except sr.RequestError:
        talk("There seems to be a connection issue.")
        return ""
    return command

def run_lavi():
    command = take_command()

    if not command:
        return

    if "play" in command:
        song = command.replace("play", "").strip()
        if song:
            talk(f"Playing {song} on YouTube 🎶")
            pywhatkit.playonyt(song)
        else:
            talk("Which song do you want me to play?")

    elif "time" in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        talk(f"It's {time} ⏰")

    elif "who is uday codes" in command or "who is uday_codes" in command:
        info = "Uday, also known as uday_codes, is a coding content creator who teaches Python in Telugu. Visit udaycodes.in 💻"
        talk(info)

    elif "who is" in command:
        person = command.replace("who is", "").strip()
        if person:
            try:
                info = wikipedia.summary(person, sentences=2)
                talk(info)
            except wikipedia.exceptions.DisambiguationError as e:
                talk(f"Too many results for {person}. Please be more specific.")
            except wikipedia.exceptions.PageError:
                talk("Sorry, I couldn't find information on that person.")
            except Exception:
                talk("Something went wrong while searching.")
        else:
            talk("Please mention a name after 'who is'.")

    elif "joke" in command:
        joke = pyjokes.get_joke()
        talk(joke)

    elif "open chrome" in command:
        chrome_path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
        if os.path.exists(chrome_path):
            talk("Opening Chrome 🚀")
            os.startfile(chrome_path)
        else:
            talk("Chrome is not installed in the default path.")

    elif "open code" in command or "open vs code" in command:
        talk("Opening Visual Studio Code 💻")
        os.system("code")

    elif "how are you" in command:
        talk("I'm feeling fantastic! Ready to help you 🌈")

    elif "hello" in command or "hi lavi" in command:
        talk("Hey! I'm here. What can I do for you today? 💡")

    elif "exit" in command or "stop" in command or "bye" in command:
        talk("Goodbye! Keep shining ✨")
        sys.exit()

    else:
        talk("Hmm, I'm not sure how to respond to that yet. But I'm learning every day! 😊")

# Start assistant
talk("Hey! I'm LAVI – your personal voice assistant 💡")
while True:
    run_lavi()
