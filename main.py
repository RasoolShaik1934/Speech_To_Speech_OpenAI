import whisper
import sounddevice as sd
from scipy.io.wavfile import write
import pyttsx3
import webbrowser
import time
import re
import ollama


whisper_model = whisper.load_model("small")
tts_engine = pyttsx3.init()

def speak(text):
    print("Jack:", text)
    tts_engine.say(text)
    tts_engine.runAndWait()

def record_audio(filename="command.wav", duration=5, fs=16000):
    print("🎤 Listening...")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    write(filename, fs, audio)

def recognize_audio(filename="command.wav"):
    result = whisper_model.transcribe(filename)
    text = result["text"].strip().lower()
    print("👂 Heard:", text)
    return text

def ask_llm(prompt):
    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are Jack, a friendly voice assistant. "
                    "Answer clearly and briefly. If the user asks to open a website, "
                    "respond with: OPEN:<website_name>"
                )
            },
            {"role": "user", "content": prompt}
        ]
    )
    return response["message"]["content"]

def handle_response(user_text):
    response = ask_llm(user_text)

    if response.startswith("OPEN:"):
        site = response.replace("OPEN:", "").strip()

        sites = {
            "google": "https://google.com",
            "youtube": "https://youtube.com",
            "facebook": "https://facebook.com",
            "linkedin": "https://linkedin.com"
        }

        if site in sites:
            speak(f"Opening {site}")
            webbrowser.open(sites[site])
        else:
            speak("Sorry, I don't know that website")

    else:
        speak(response)


if __name__ == "__main__":
    speak("Hello, I am Jack. How can I help you?")

    while True:
        record_audio()
        command = recognize_audio()

        if command in ["exit", "quit", "bye"]:
            speak("Goodbye")
            break

        handle_response(command)
        time.sleep(1)
