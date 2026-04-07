from fastapi import FastAPI, UploadFile, File, BackgroundTasks
import time

app = FastAPI(title="Sentinel-AI Pipeline")

# ይሄ Automation እንዴት እንደሚሰራ የሚያሳይ "Simulated" ፕሮሰስ ነው
def process_media_task(file_name: str):
    print(f"Started AI analysis for {file_name}...")
    time.sleep(5)  # AI ስራውን እየሰራ እንደሆነ ለማሳየት
    print(f"Task Complete: {file_name} indexed with AI metadata.")

@app.get("/")
def home():
    return {"status": "Sentinel-AI is Online", "engine": "FastAPI + Celery"}

@app.post("/upload")
async def upload_asset(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    # ፋይሉን ተቀብሎ በስተጀርባ (Background) ስራውን ይጀምራል
    background_tasks.add_task(process_media_task, file.filename)
    return {
        "message": "File uploaded successfully",
        "filename": file.filename,
        "automation_status": "Background AI processing started"
    }
