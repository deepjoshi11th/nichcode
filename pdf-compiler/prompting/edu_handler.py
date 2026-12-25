from prompting.prompt_handler import PromptHandler
from models import Education
from pydantic import BaseModel, Field

class EducationList(BaseModel):
    education:list[Education] = Field(description="list of educational qualifications")

class EducationHandler(PromptHandler):
    def write(self):
        with open(self.output_filepath, mode="w") as f:
            for education in self.candidate.education:
                f.write(f"\\skills{{{education.degree} in {education.specialization}}}, \\textit{{{education.university}}}\\hfill{education.end_time}\n\n")
