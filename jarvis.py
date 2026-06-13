import speech_recognition as sr
import pyttsx3
import requests
from datetime import datetime

MODEL = "qwen2.5:1.5b"

engine = pyttsx3.init()
recognizer = sr.Recognizer()

def speak(text):
    print("🤖 Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    with sr.Microphone() as source:
        print("🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        return recognizer.recognize_google(audio)
    except Exception:
        return ""

def ask_jarvis(question):
    prompt = f"""
You are Jarvis.

Rules:
- Answer in 2-3 short sentences.
- Keep answers under 40 words unless asked for details.
- Be direct and concise.
- If it is a coding question, give the answer first.
- Do not say you are an AI language model.

Question:
{question}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.2,
                "num_predict": 80
            }
        },
        timeout=30,
    )

    return response.json()["response"].strip()

speak("Jarvis AI is ready.")

while True:
    query = listen()

    if not query:
        continue

    query = query.lower()
    query = query.replace("hey jarvis", "")
    query = query.replace("ok jarvis", "")
    query = query.strip()

    print("🧑 You:", query)

    if "stop" in query or "exit" in query or "quit" in query:
        speak("Goodbye Siddu.")
        break

    elif "time" in query:
        speak(f"The current time is {datetime.now().strftime('%I:%M %p')}")

    elif "date" in query:
        speak(f"Today is {datetime.now().strftime('%B %d, %Y')}")

    elif query == "":
        speak("Yes Siddu, I am listening.")

    else:
        answer = ask_jarvis(query)
        speak(answer)