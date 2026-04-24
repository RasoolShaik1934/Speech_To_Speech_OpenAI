# 🎤 Speech-to-Speech AI Assistant (Jack)

## Overview

Speech-to-Speech AI Assistant is a fully voice-controlled AI assistant that listens to your voice, converts speech to text, sends it to a local LLM, and speaks the response back to you.

The assistant uses Whisper for speech recognition, Ollama for LLM responses, and pyttsx3 for text-to-speech, allowing it to run completely offline.

---

## Features

* Voice input using microphone
* Speech-to-text with Whisper
* AI responses using local LLM (Ollama)
* Text-to-speech output
* Open websites using voice
* Fully offline assistant
* Continuous listening loop

---

## Project Structure

```
SpeechToSpeechAI
│
├── venv/
├── .python-version
├── main.py
├── pyproject.toml
```

---

## Technologies Used

* Python
* Whisper (Speech Recognition)
* sounddevice (Audio Recording)
* scipy (Audio Processing)
* pyttsx3 (Text-to-Speech)
* Ollama (Local LLM)
* Llama3 Model

---

## Prerequisites

### Install Ollama

Download from:
https://ollama.com

Pull the model:

```bash
ollama pull llama3
```

---

## One-Shot Setup Commands

Run these commands in order:

```bash
# go to project folder
cd speech-to-speech-ai

# create virtual environment
python -m venv venv

# activate (Windows)
venv\Scripts\activate

# install dependencies
pip install openai-whisper sounddevice scipy pyttsx3 ollama

# pull LLM model
ollama pull llama3

# run project
python main.py
```

---

## Usage

After running:

```
Hello, I am Jack. How can I help you?
```

Speak your command.

---

## Example Voice Commands

* "What is artificial intelligence"
* "Open Google"
* "Open YouTube"
* "Tell me a joke"
* "Explain Python"
* "Exit"

---

## How It Works

1. Records microphone input
2. Converts speech to text using Whisper
3. Sends text to Ollama LLM
4. Receives AI response
5. Converts response to speech
6. Speaks the output
7. Opens websites if requested

---

## Supported Websites

* Google
* YouTube
* Facebook
* LinkedIn

---

## Exit Commands

Say:

* "exit"
* "quit"
* "bye"

---

## Future Improvements

* Add wake word detection
* Add system controls (shutdown, volume)
* Add reminders
* Add GUI interface
* Add multi-language support

---

## Author

Kalyani Ankasala
