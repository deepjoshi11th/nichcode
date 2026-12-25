from prompting.prompt_handler import PromptHandler
from pydantic import BaseModel, Field

class Summary(BaseModel):
    summary:str = Field(description="Professional summary of the candidate")

class ObjectiveHandler(PromptHandler):
    def write(self):
        with open(self.output_filepath, mode="w") as f:
            f.write(self.candidate.summary)
