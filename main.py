# from langchain_ollama import 

# client = OpenAI()
# audio_file= open("/path/to/file/audio.mp3", "rb")

# transcription = client.audio.transcriptions.create(
#     model="gpt-4o-transcribe", 
#     file=audio_file
# )

# print(transcription.text)
from faster_whisper import WhisperModel
from langchain_ollama import ChatOllama
import asyncio
from langchain_core.prompts import ChatPromptTemplate
from config import SYSTEM_MESSAGE


whisper_model = WhisperModel("tiny", device="cpu", compute_type="int8")

prompt_template = ChatPromptTemplate.from_messages(
    [("system",SYSTEM_MESSAGE),
     ("user","{input}")
     ])

deepseek = prompt_template | ChatOllama(model="deepseek-r1:1.5b")
qwen_model = prompt_template | ChatOllama(model="qwen3:0.6b")
gpt_oss = prompt_template | ChatOllama(model="gpt-oss:20b-cloud")
# gemini = prompt_template | ChatOllama(model="gemini-3-pro-preview:latest")


# audio_file =r"C:\Users\Gopinath\Desktop\experimetns\audios\Recording (5).m4a "#r"C:\\Users\\Gopinath\Desktop\\experimetns\\Harry_Truman_Announcing_Surrender_Of_Japan.ogg"

def transcript_audiofile(audio_file:str):
    segments, info = whisper_model.transcribe(audio_file, beam_size=3)

    transcription = " ".join(segment.text for segment in segments)#.replace('\u2011','')
    return transcription

def compare_models(transcription):
    deepseek_reply=  deepseek.invoke(input={"input":f"summarize {transcription}"})

    qwen_model_reply= qwen_model.invoke(input={"input":f"summarize {transcription}"})

    gpt_oss_reply= gpt_oss.invoke(input={"input":f"summarize {transcription}"})

    # gemini_reply= gemini.invoke(input=f"summarize this text -  {transcription}")

    with open("audios/completions2.txt","w", encoding="utf-8") as file:
        file.write(f"deepseek: \n \t{deepseek_reply.content}\n\n-------------------qwen: \n\t{qwen_model_reply.content}\n\n---------------Gpt oss: \n\t{gpt_oss_reply.content}")#

    return "saved"

# compare_models(transcription=transcription)