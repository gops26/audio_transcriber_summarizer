# Audio Transcriber & Summarizer

This project started as an experiment while I was learning how speech-to-text and large language models work together.

The idea is simple:  
take an audio file → convert it into text → generate a short, readable summary from it.

This kind of pipeline is useful for things like meeting notes, lectures, interviews, or any long audio where reading a summary is faster than listening to the full recording.

---

## What this project does

- Takes an audio file as input  
- Transcribes the audio into text using a speech-to-text model  
- Summarizes the transcription using a language model  

The focus of this project is not UI, but understanding how to connect audio models with text models in a clean way.

---

## How it works (high level)

1. Audio is loaded and processed  
2. Speech-to-text is handled using **faster-whisper**  
3. The raw transcription is passed to a **LLaMA-based language model**  
4. The model generates a concise summary of the content  

Each step is kept separate so the pipeline is easy to understand and modify.

---

## Tech stack

- Python  
- `faster-whisper` for audio transcription  
- LLaMA model for text summarization  
- Basic Python scripts to connect everything together  

---

## Why I built this

I am exploring **multimodal AI**, especially how different models (audio + text) can work together in real applications.

This project helped me understand:
- How speech-to-text models behave on real audio  
- How noisy transcriptions affect summarization  
- How to structure a simple multimodal pipeline without overcomplicating it  

---

## How to run (basic idea)

> This project assumes you already have Python set up.

1. Clone the repository  
2. Install the required dependencies  
3. Place your audio file in the project directory  
4. Run the transcription script  
5. Pass the generated text to the summarization step  

(Exact commands can be adjusted depending on your environment and model setup.)

---

## What I learned

- Audio quality matters a lot more than expected  
- Transcription output is rarely perfect and needs cleanup  
- Large language models are good at summarizing, but prompts matter  
- Keeping pipelines modular makes experimentation easier  

---

## Future improvements

- Add a simple UI (Streamlit or Gradio)  
- Support longer audio files more efficiently  
- Improve summary quality with better prompt tuning  
- Add language detection and multilingual support  

---

## Notes

This is a learning-focused project and part of my journey toward becoming an **applied AI engineer**, with a focus on real, end-to-end AI systems rather than isolated models.

---

## Resume-ready summary

Built a multimodal pipeline to transcribe audio using Whisper and generate concise summaries using a LLaMA-based language model.
