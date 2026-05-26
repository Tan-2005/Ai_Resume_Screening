import os
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from resume_parser import parse_resume
from ranking import rank_resumes

app = FastAPI()

UPLOAD_FOLDER = "../resumes"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "AI Resume Screening API Running"}


@app.post("/upload-resumes/")
async def upload_resumes(
    job_description: str,
    files: list[UploadFile] = File(...)
):

    parsed_resumes = []
    resume_texts = []

    for file in files:
        file_path = os.path.join(UPLOAD_FOLDER, file.filename)

        with open(file_path, "wb") as f:
            f.write(await file.read())

        parsed_data = parse_resume(file_path)

        parsed_resumes.append({
            "filename": file.filename,
            "email": parsed_data["email"],
            "phone": parsed_data["phone"],
            "skills": parsed_data["skills"]
        })

        resume_texts.append(parsed_data["text"])

    rankings = rank_resumes(job_description, resume_texts)

    for i in range(len(parsed_resumes)):
        parsed_resumes[i]["match_score"] = rankings[i]["score"]

    parsed_resumes = sorted({
        parsed_resumes,
    })