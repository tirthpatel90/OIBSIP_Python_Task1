import os
import subprocess
import sounddevice as sd
import queue
import vosk
import json
import wikipedia
import pyttsx3
import requests

# ==============================
# SETTINGS
# ==============================
MODEL_PATH = "vosk-model-small-en-us-0.15"  # Path to Vosk model
APPS = {}
OLLAMA_URL = "http://localhost:11434/api/generate"  # Ollama local server

# Initialize TTS
engine = pyttsx3.init()

# ==============================
# SPEAK FUNCTION
# ==============================
def speak(text):
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

# ==============================
# LOAD VOSK MODEL
# ==============================
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("Vosk model not found! Please download and unzip it.")

model = vosk.Model(MODEL_PATH)
q = queue.Queue()

def callback(indata, frames, time, status):
    if status:
        print(status)
    q.put(bytes(indata))

# ==============================
# AUTO-DETECT INSTALLED APPS
# ==============================
def load_apps():
    possible_paths = [
        os.path.expandvars(r"%ProgramData%\Microsoft\Windows\Start Menu\Programs"),
        os.path.expandvars(r"%AppData%\Microsoft\Windows\Start Menu\Programs"),
    ]
    for path in possible_paths:
        for root, _, files in os.walk(path):
            for file in files:
                if file.endswith(".lnk"):
                    app_name = os.path.splitext(file)[0].lower()
                    APPS[app_name] = os.path.join(root, file)
    print(f"✅ Found {len(APPS)} apps")

load_apps()

# ==============================
# OLLAMA RESPONSE
# ==============================
def get_ollama_response(prompt, model="llama3"):
    try:
        data = {"model": model, "prompt": prompt, "stream": False}
        response = requests.post(OLLAMA_URL, json=data)
        if response.status_code == 200:
            return response.json().get("response", "").strip()
        else:
            return None
    except Exception as e:
        return f"Ollama error: {e}"

# ==============================
# COMMAND HANDLER
# ==============================
def handle_commands(query):
    query = query.lower()

    if "quit" in query or "exit" in query:
        speak("Goodbye!")
        exit(0)

    # List apps
    if "what apps" in query or "which apps" in query or "list apps" in query:
        if APPS:
            app_list = ", ".join(list(APPS.keys())[:15])
            return f"I can open: {app_list}. Just say 'open' and the app name."
        else:
            return "I didn’t find any installed apps."

    # Open apps
    for app in APPS:
        if f"open {app}" in query:
            subprocess.Popen([APPS[app]], shell=True)
            return f"Opening {app}."

    # Wikipedia
    try:
        result = wikipedia.summary(query, sentences=2)
        return result
    except:
        pass

    # Ollama fallback
    ai_answer = get_ollama_response(query)
    if ai_answer:
        return ai_answer

    return "Sorry, I couldn’t find an answer."

# ==============================
# MAIN LOOP
# ==============================
def main():
    speak("Hello! I am your open-source Python voice assistant. Say 'quit' to exit.")
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                           channels=1, callback=callback):
        rec = vosk.KaldiRecognizer(model, 16000)
        while True:
            data = q.get()
            if rec.AcceptWaveform(data):
                result = json.loads(rec.Result())
                query = result.get("text", "")
                if query:
                    print(f"You: {query}")
                    response = handle_commands(query)
                    if response:
                        speak(response)

if __name__ == "__main__":
    main()
