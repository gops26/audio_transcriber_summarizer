from fastapi import FastAPI, Request, UploadFile, File, HTTPException
from pydantic import BaseModel
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
import shutil
import tempfile
import os
from pathlib import Path
from main import transcript_audiofile, compare_models

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

templates = Jinja2Templates(directory="templates")

# Response models
class SummaryResponse(BaseModel):
    transcription: str
    deepseek_summary: str
    qwen_summary: str
    gpt_oss_summary: str
    status: str

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    """Serve the main upload page"""
    return templates.TemplateResponse(request=request, name="index.html")

@app.post("/api/summarize")
async def summarize(file: UploadFile = File(...)):
    
    
    
    allowed_extensions = ['.mp3', '.wav', '.m4a', '.ogg', '.flac', '.mp4']
    file_extension = Path(file.filename).suffix.lower()
    
    if file_extension not in allowed_extensions:
        raise HTTPException(
            status_code=400, 
            detail=f"Invalid file type. Allowed: {', '.join(allowed_extensions)}"
        )
    
    
    temp_file = None
    
    try:
        temp_file = tempfile.NamedTemporaryFile(
            delete=False, 
            suffix=file_extension  
        )
        
       
        shutil.copyfileobj(file.file, temp_file)
        temp_file.close()
        
        print(f"Transcribing: {temp_file.name}")
        transcription = transcript_audiofile(temp_file.name)
        
        if not transcription or transcription.strip() == "":
            raise HTTPException(
                status_code=400,
                detail="Could not transcribe audio. File might be empty or corrupted."
            )
        
        print(f"Generating summaries for {len(transcription)} characters of text")
        summaries = compare_models(transcription)
        
        
        from main import deepseek, qwen_model, gpt_oss
        
        deepseek_reply = deepseek.invoke(input={"input": f"summarize {transcription}"})
        qwen_reply = qwen_model.invoke(input={"input": f"summarize {transcription}"})
        gpt_oss_reply = gpt_oss.invoke(input={"input": f"summarize {transcription}"})
        
        return JSONResponse(content={
            "status": "success",
            "transcription": transcription,
            "summaries": {
                "deepseek": deepseek_reply.content,
                "qwen": qwen_reply.content,
                "gpt_oss": gpt_oss_reply.content
            },
            "metadata": {
                "filename": file.filename,
                "transcription_length": len(transcription)
            }
        })
        
    except Exception as e:
        print(f"Error processing file: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error processing file: {str(e)}")
    
    finally:
        if temp_file and os.path.exists(temp_file.name):
            try:
                os.unlink(temp_file.name)
                print(f"Cleaned up temporary file: {temp_file.name}")
            except Exception as e:
                print(f"Warning: Could not delete temporary file: {e}")

@app.post("/api/transcribe-only")
async def transcribe_only(file: UploadFile = File(...)):
    
    
    allowed_extensions = ['.mp3', '.wav', '.m4a', '.ogg', '.flac', '.mp4']
    file_extension = Path(file.filename).suffix.lower()
    
    if file_extension not in allowed_extensions:
        raise HTTPException(
            status_code=400, 
            detail=f"Invalid file type. Allowed: {', '.join(allowed_extensions)}"
        )
    
    temp_file = None
    
    try:
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=file_extension)
        shutil.copyfileobj(file.file, temp_file)
        temp_file.close()
        
        transcription = transcript_audiofile(temp_file.name)
        
        return JSONResponse(content={
            "status": "success",
            "transcription": transcription,
            "filename": file.filename
        })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
    
    finally:
        if temp_file and os.path.exists(temp_file.name):
            os.unlink(temp_file.name)
