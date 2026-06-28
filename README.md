# ◆ J.A.R.V.I.S — Just A Rather Very Intelligent System

> **Gemini-powered AI desktop assistant with Iron Man HUD interface**

---

## ✨ Features

| Feature | Description |
|--------|-------------|
| 🤖 **Gemini AI** | Full conversational AI powered by Google Gemini 1.5 Flash |
| 💻 **Desktop Control** | Open apps, files, folders, websites with voice or text |
| 📱 **WhatsApp Automation** | Send WhatsApp messages via WhatsApp Web |
| 🎤 **Wake Word** | Say "Hey Jarvis" to activate hands-free |
| 🔊 **Voice Output** | Jarvis speaks responses back to you |
| 🖼️ **Iron Man GUI** | Animated HUD interface with cyan/dark theme |
| 📸 **Screenshot** | Capture your screen on command |
| 💻 **System Monitor** | Check CPU, RAM, disk usage |

---

## 🚀 Quick Start

### Step 1 — Install Python
Download Python 3.10+ from [python.org](https://python.org)  
✅ Check "Add Python to PATH" during installation

### Step 2 — Get Gemini API Key (FREE)
1. Go to [aistudio.google.com](https://aistudio.google.com)
2. Click "Get API Key" → "Create API Key"
3. Copy your key

### Step 3 — Launch Jarvis

**Windows:**
```
Double-click START_JARVIS.bat
```

**Linux / macOS:**
```bash
chmod +x start_jarvis.sh
./start_jarvis.sh
```

**Manual:**
```bash
pip install -r requirements.txt
python jarvis.py
```

### Step 4 — Enter API Key
Click **"⚙ Set API Key"** in the side panel and paste your Gemini key.

---

## 💬 What You Can Say

### AI Conversation
```
What is quantum computing?
Write me a Python function to sort a list
Summarize the history of AI
Help me write an email to my boss
```

### Desktop Control
```
Open Chrome
Open calculator
Open Spotify
Open VS Code
Open my Downloads folder
Open my Documents
```

### Websites
```
Open youtube.com
Go to github.com
Open google.com
```

### WhatsApp Messages
```
Send WhatsApp to +923001234567 saying "Meeting at 5pm"
Message +1234567890 "Hello, how are you?"
```

### System Control
```
Take a screenshot
System info
System status
```

---

## 🎤 Voice Control Setup

### Enable Wake Word
1. Install voice dependencies:
   ```bash
   pip install SpeechRecognition pyttsx3
   ```

2. Install PyAudio (microphone):
   - **Windows:** `pip install pipwin && pipwin install pyaudio`
   - **Linux:** `sudo apt-get install portaudio19-dev && pip install pyaudio`
   - **macOS:** `brew install portaudio && pip install pyaudio`

3. Click **"🎤 Wake Word: OFF"** in the side panel to enable

4. Say **"Hey Jarvis"** → wait for beep → speak your command

### Enable Voice Output
1. Install: `pip install pyttsx3`
2. Click **"🔊 Voice Output: OFF"** in the side panel

---

## 📱 WhatsApp Setup

1. Install: `pip install pywhatkit`
2. Make sure you're logged into WhatsApp Web in your browser
3. Use the command format: `Send WhatsApp to +[country code][number] saying [message]`
4. WhatsApp Web will open automatically and send the message

> ⚠️ Phone number must include country code (e.g., +92 for Pakistan, +1 for USA)

---

## 📁 Project Structure

```
jarvis/
├── jarvis.py              # Main launcher
├── requirements.txt       # Python dependencies
├── START_JARVIS.bat       # Windows launcher
├── start_jarvis.sh        # Linux/Mac launcher
├── README.md              # This file
│
├── core/
│   ├── gemini_engine.py   # Gemini AI integration
│   ├── desktop_control.py # App/file/website control
│   ├── whatsapp_module.py # WhatsApp automation
│   ├── wake_word.py       # Voice wake word + TTS
│   └── command_parser.py  # Natural language parser
│
└── gui/
    └── main_window.py     # Iron Man HUD interface
```

---

## ⚙️ Environment Variables

Instead of entering the API key in the GUI, you can set it as an environment variable:

**Windows:**
```cmd
set GEMINI_API_KEY=your_key_here
python jarvis.py
```

**Linux/macOS:**
```bash
export GEMINI_API_KEY=your_key_here
python3 jarvis.py
```

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| `tkinter not found` | `sudo apt-get install python3-tk` (Linux) |
| `google-generativeai not found` | `pip install google-generativeai` |
| Wake word not working | Install PyAudio (see Voice Control Setup) |
| WhatsApp not sending | Log into WhatsApp Web first, install pywhatkit |
| App won't open | Run as administrator / check app is installed |

---

## 🛡️ Privacy & Security

- Your API key is stored locally in `.api_key` file
- No data is sent except your messages to Google Gemini API
- WhatsApp messages are sent through your own WhatsApp Web session
- Voice processing uses Google Speech Recognition (internet required)

---

## 📜 License

Free for personal use. Built with ❤️ and the spirit of Tony Stark.

---

*"Sometimes you gotta run before you can walk." — Tony Stark*
