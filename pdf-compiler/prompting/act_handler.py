from prompting.prompt_handler import PromptHandler
from models import Certification
from pydantic import BaseModel, Field

class CertificationList(BaseModel):
    certifications:list[Certification] = Field(description="list of certifications")

class ActivityHandler(PromptHandler):
    def write(self):
        with open(self.output_filepath, mode="w") as f:
            for certification in self.candidate.certifications:
                f.write(f"{certification.title} ({certification.platform})")
                if certification.validity_start and certification.validity_end:
                    f.write(f"\\hfill {certification.validity_start}-{certification.validity_end}")
                elif certification.validity_start:
                    f.write(f"\\hfill {certification.validity_start}")
                f.write("\n\n")
