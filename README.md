# OIBSIP_Python_Task1 – AI Assistant

## 🎯 Objective
The goal of this project is to build a simple **AI Voice/Text Assistant** using Python.  
It can recognize speech, process commands, and perform useful tasks like telling the time, opening applications, or responding to user queries.

---

## ⚙️ Steps Performed
1. Installed Python libraries for speech recognition and text-to-speech.  
2. Integrated the **Vosk model** for offline speech recognition.  
3. Implemented command handling logic (e.g., greetings, fetching system time, opening apps).  
4. Tested the assistant with multiple queries and refined responses.  

---

## 🛠️ Tools & Libraries Used
- Python 3.x  
- [Vosk](https://alphacephei.com/vosk/) – Offline Speech Recognition  
- pyttsx3 – Text-to-Speech  
- datetime – To fetch time  
- os / sys – For system-level commands  

---

## 📂 Project Structure
OIBSIP_Python_Task1/
│── voice_assistant.py # Main Python code
│── requirements.txt # Required libraries
│── .gitignore # Ignored files/folders
│── .env # Environment variables 
└── vosk-model-small-en-us-0.15/ # Speech recognition model (not included in repo)