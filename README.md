# 🎙️ Meeting Transcription & Summarization App

An AI-powered web application that transcribes audio recordings and generates intelligent summaries using multiple Large Language Models.

## 🌟 Features

- **🎧 Audio Transcription**: Convert speech to text using Whisper AI
- **🤖 Multi-Model Summarization**: Get summaries from 3 different AI models
- **📊 Model Comparison**: Compare outputs from DeepSeek, Qwen, and GPT-OSS
- **💻 Beautiful UI**: Modern drag-and-drop interface with real-time feedback
- **⚡ Local Processing**: All processing happens on your machine (no cloud API costs!)

## 📋 Prerequisites

- **Python 3.12+**
- **Ollama** (for running local LLMs)
- **Git** (optional, for version control)

## 🚀 Quick Start

### 1. Install Dependencies

```bash
# Using pip
pip install fastapi uvicorn faster-whisper langchain-ollama

# Or using uv (recommended)
uv pip install fastapi uvicorn faster-whisper langchain-ollama
```

### 2. Install and Setup Ollama

Download from: https://ollama.ai

```bash
# Start Ollama service
ollama serve

# In another terminal, download required models
ollama pull deepseek-r1:1.5b
ollama pull qwen3:0.6b
ollama pull gpt-oss:20b
```

### 3. Run the Application

```bash
# Start the FastAPI server
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

### 4. Open in Browser

Navigate to: http://localhost:8000

## 📁 Project Structure

```
experimetns/
├── app.py                      # FastAPI server & file upload handling
├── main.py                     # AI processing (Whisper + LLMs)
├── config.py                   # Configuration & system prompts
├── logger.py                   # Logging configuration (commented out)
├── templates/
│   └── index.html             # Web interface
├── audios/                    # Sample audio files
├── output/                    # Generated summaries
├── logs/                      # Application logs
│
├── README.md                  # This file
├── QUICK_START.md            # Quick setup guide
├── FILE_UPLOAD_GUIDE.md      # Detailed file upload tutorial
├── VISUAL_GUIDE.md           # Visual flow diagrams
└── TROUBLESHOOTING.md        # Common issues & solutions
```

## 🎯 How It Works

### The Complete Flow

```
1. User uploads audio file through web interface
   ↓
2. FastAPI receives file and saves it temporarily
   ↓
3. Whisper transcribes audio → text
   ↓
4. Text is sent to 3 different LLM models
   ↓
5. Each model generates a summary
   ↓
6. All results are displayed to user
   ↓
7. Temporary file is cleaned up
```

### Technical Stack

- **Backend**: FastAPI (Python web framework)
- **Audio Processing**: Faster-Whisper (speech-to-text)
- **LLM Integration**: LangChain + Ollama
- **Frontend**: Vanilla JavaScript + Modern CSS
- **Models Used**:
  - Whisper Tiny (transcription)
  - DeepSeek R1 1.5B (summarization)
  - Qwen3 0.6B (summarization)
  - GPT-OSS 20B (summarization)

## 📖 Documentation

### For Beginners

1. **QUICK_START.md** - Get up and running in 5 minutes
2. **FILE_UPLOAD_GUIDE.md** - Learn how file uploads work
3. **VISUAL_GUIDE.md** - Visual explanations with diagrams

### For Troubleshooting

- **TROUBLESHOOTING.md** - Solutions to common problems

## 🎨 Customization

### Change System Prompt

Edit `config.py`:

```python
SYSTEM_MESSAGE = """
Your custom instructions here...
"""
```

### Add More Models

Edit `main.py`:

```python
# Add a new model
new_model = prompt_template | ChatOllama(model="llama3:8b")

# Use it in compare_models()
new_reply = new_model.invoke(input={"input": f"summarize {transcription}"})
```

### Customize UI

Edit `templates/index.html` - Change colors, layout, text, etc.

## 🔧 Configuration

### Supported Audio Formats

- MP3
- WAV
- M4A
- OGG
- FLAC
- MP4 (audio track)

### Model Settings

You can switch to different Whisper models in `main.py`:

```python
# Faster but less accurate
whisper_model = WhisperModel("tiny", device="cpu", compute_type="int8")

# More accurate but slower
whisper_model = WhisperModel("base", device="cpu", compute_type="int8")
whisper_model = WhisperModel("small", device="cpu", compute_type="int8")
```

## 🎓 Learning Resources

### Understanding the Code

This project is great for learning:
- **File uploads** in FastAPI
- **Temporary file handling** in Python
- **Integration** with AI models (Whisper, LLMs)
- **Async programming** in Python
- **Frontend-Backend communication**

### API Endpoints

#### `GET /`
Returns the main web interface

#### `POST /api/summarize`
- **Input**: Audio file (multipart/form-data)
- **Output**: JSON with transcription and 3 summaries
- **Response format**:
```json
{
  "status": "success",
  "transcription": "Full text...",
  "summaries": {
    "deepseek": "Summary 1...",
    "qwen": "Summary 2...",
    "gpt_oss": "Summary 3..."
  },
  "metadata": {
    "filename": "recording.mp3",
    "transcription_length": 1234
  }
}
```

#### `POST /api/transcribe-only`
- **Input**: Audio file
- **Output**: Just the transcription (no summarization)

## 🚦 Development

### Running in Development Mode

```bash
uvicorn app:app --reload --log-level debug
```

### Adding Debug Logging

Uncomment in `logger.py` to enable file logging

### Testing

```bash
# Test with curl
curl -X POST -F "file=@test.mp3" http://localhost:8000/api/summarize
```

## ⚡ Performance Tips

1. **Use smaller Whisper model** for faster transcription
2. **Use fewer LLM models** if you don't need comparison
3. **Limit file size** to reduce processing time
4. **Use GPU** if available (modify Whisper initialization)

## 🐛 Common Issues

See **TROUBLESHOOTING.md** for detailed solutions to:
- Module not found errors
- Ollama connection issues
- File upload failures
- Transcription errors
- LLM timeouts
- And more...

## 🤝 Contributing

This is a learning project! Feel free to:
- Add more AI models
- Improve the UI
- Add features (save history, export results, etc.)
- Optimize performance
- Fix bugs

## 📝 License

This project is for educational purposes.

## 🙏 Acknowledgments

- **OpenAI Whisper** for speech recognition
- **Ollama** for local LLM hosting
- **FastAPI** for the awesome web framework
- **LangChain** for LLM integration

## 📞 Need Help?

1. Check **TROUBLESHOOTING.md**
2. Read **FILE_UPLOAD_GUIDE.md** 
3. Look at **VISUAL_GUIDE.md**
4. Review the code comments

## 🎯 Next Steps

After getting this working, try:

1. ✅ Add user authentication
2. ✅ Save results to database
3. ✅ Add export to PDF/Word
4. ✅ Implement real-time transcription
5. ✅ Add speaker diarization
6. ✅ Create REST API documentation
7. ✅ Deploy to cloud (AWS, Azure, etc.)

---

**Happy coding!** 🚀

Made with ❤️ for learning AI application development
