import speech_recognition as sr
import webbrowser
import cv2
import os
import time
import pyttsx3
import datetime
import pyjokes
import psutil

# speech recognizer
r = sr.Recognizer()
mic = sr.Microphone()

# speak function
def speak(text):
    print("Alexa:", text)

    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')

    engine.setProperty('voice', voices[1].id)
    engine.setProperty('rate', 160)
    engine.setProperty('volume', 1.0)

    engine.say(text)
    engine.runAndWait()


# apps path
apps_paths = {
    "whatsapp": r"C:\Users\Dell\AppData\Local\WhatsApp\WhatsApp.exe",
    "notepad": r"C:\Windows\system32\notepad.exe"
}


# command execution
def execute_command(command):

    command = command.lower()

    if "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "chatgpt" in command:
        speak("Opening ChatGPT")
        webbrowser.open("https://chat.openai.com")

    elif "gemini" in command:
        speak("Opening Gemini")
        webbrowser.open("https://gemini.google.com")

    elif "linkedin" in command:
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")

    elif "whatsapp" in command:
        speak("Opening WhatsApp")
        os.startfile(apps_paths["whatsapp"])

    elif "notepad" in command:
        speak("Opening Notepad")
        os.startfile(apps_paths["notepad"])

    elif "gallery" in command:
        speak("Opening Gallery")
        os.startfile(r"C:\Users\Dell\Pictures")

    elif "file explorer" in command:
        speak("Opening File Explorer")
        os.startfile("explorer")

    elif "calculator" in command:
        speak("Opening Calculator")
        os.system("calc")

    elif "camera" in command:
        speak("Opening Camera")
        os.system("start microsoft.windows.camera:")

    elif "settings" in command:
        speak("Opening Settings")
        os.system("start ms-settings:")

    elif "control panel" in command:
        speak("Opening Control Panel")
        os.system("control")

    elif "task manager" in command:
        speak("Opening Task Manager")
        os.system("taskmgr")

    elif "paint" in command:
        speak("Opening Paint")
        os.system("mspaint")

    elif "cmd" in command:
        speak("Opening Command Prompt")
        os.system("start cmd")

    elif "play song" in command:
        song = command.replace("play song", "")
        speak("Playing " + song)
        webbrowser.open("https://www.youtube.com/results?search_query=" + song)

    elif "play" in command:
        song = command.replace("play", "")
        speak("Playing " + song)
        webbrowser.open("https://www.youtube.com/results?search_query=" + song)

    elif "type" in command:
        query = command.replace("type", "")
        speak("Searching for " + query)
        webbrowser.open("https://www.google.com/search?q=" + query)

    elif "photo" in command:
        cam = cv2.VideoCapture(0)
        ret, frame = cam.read()

        if ret:
            cv2.imwrite("photo.png", frame)
            speak("Photo captured")

        cam.release()

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak("The time is " + current_time)

    elif "joke" in command:
        joke = pyjokes.get_joke()
        speak(joke)

    elif "battery" in command:
        battery = psutil.sensors_battery()
        percent = battery.percent
        speak(f"Battery is at {percent} percent")

    elif "shutdown" in command:
        speak("Shutting down computer")
        os.system("shutdown /s /t 5")

    elif "restart" in command:
        speak("Restarting computer")
        os.system("shutdown /r /t 5")

    elif "cancel shutdown" in command:
        speak("Shutdown cancelled")
        os.system("shutdown /a")

    else:
        speak("Command not understood")


# noise adjustment
with mic as source:
    r.adjust_for_ambient_noise(source, duration=1)
    speak("Alexa assistant is now running. Say Alexa to start")


# main loop
while True:

    try:
        with mic as source:

            print("Listening for wake word...")
            audio = r.listen(source, phrase_time_limit=5)

        try:
            text = r.recognize_google(audio).lower()

            print("You said:", text)

            if "alexa" in text:

                speak("Yes")

                with mic as source:

                    print("Listening for command...")
                    audio2 = r.listen(source, phrase_time_limit=7)

                command = r.recognize_google(audio2).lower()

                print("Command:", command)

                execute_command(command)

        except sr.UnknownValueError:
            pass

        except sr.RequestError:
            print("Internet problem")

    except KeyboardInterrupt:
        print("Exiting...")
        break

    time.sleep(0.2)