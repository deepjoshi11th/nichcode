import os
import shutil
import subprocess
import uuid
from fastapi import FastAPI, BackgroundTasks, HTTPException
from fastapi.responses import FileResponse
from models import CandidateProfile
from prompting.ach_handler import AchievementHandler
from prompting.act_handler import ActivityHandler
from prompting.edu_handler import EducationHandler
from prompting.exp_handler import ExperienceHandler
from prompting.head_handler import HeaderHandler
from prompting.obj_handler import ObjectiveHandler
from prompting.skl_handler import SkillHandler
from prompting.prompt_handler import PromptHandler

SOURCE_LATEX_DIR = "latex"
SOURCE_SECTIONS_DIR = os.path.join(SOURCE_LATEX_DIR, "sections")

app = FastAPI()

@app.get("/api/pdf/health")
def sample():
    return {"status": "ok"}

@app.post("/api/pdf/generate-pdf")
async def generate_pdf(candidate_data: CandidateProfile, background_tasks:BackgroundTasks) -> FileResponse :
    job_id = uuid.uuid4()
    job_root = f"/tmp/{job_id}"
    work_dir = os.path.join(job_root, "latex")
    work_section_dir = os.path.join(work_dir, "sections")
    shutil.copytree(SOURCE_LATEX_DIR, work_dir)

    handlers:list[PromptHandler] = [
        AchievementHandler(output_filepath=os.path.join(work_section_dir, "ach.tex"), candidate_profile=candidate_data),
        ActivityHandler(output_filepath=os.path.join(work_section_dir, "act.tex"), candidate_profile=candidate_data),
        EducationHandler(output_filepath=os.path.join(work_section_dir, "edu.tex"), candidate_profile=candidate_data),
        ExperienceHandler(output_filepath=os.path.join(work_section_dir, "exp.tex"), candidate_profile=candidate_data),
        HeaderHandler(output_filepath=os.path.join(work_section_dir, "head.tex"), candidate_profile=candidate_data),
        ObjectiveHandler(output_filepath=os.path.join(work_section_dir, "obj.tex"), candidate_profile=candidate_data),
        SkillHandler(output_filepath=os.path.join(work_section_dir, "skl.tex"), candidate_profile=candidate_data),
    ]
    for handler in handlers:
        handler.write()
    
    process = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", "resume.tex"],
        cwd=work_dir,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE)

    pdf_path = os.path.join(work_dir, "resume.pdf")
    if not os.path.exists(pdf_path):
        error = process.stdout.decode("utf-8", errors="replace")
        shutil.rmtree(job_root, ignore_errors=True)
        raise HTTPException(400, f"latex compilation error: {error}")

    background_tasks.add_task(shutil.rmtree, job_root, True)

    return FileResponse(
        path=pdf_path,
        media_type="application/pdf",
        filename="resume.pdf"
    )
