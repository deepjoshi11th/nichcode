from prompting.prompt_handler import PromptHandler
from models import Achievement
from pydantic import BaseModel, Field

class AchievementList(BaseModel):
    achievements:list[Achievement] = Field(description="list of achievements")

class AchievementHandler(PromptHandler):
    def write(self):
        with open(self.output_filepath, mode="w") as f:
            for achievement in self.candidate.achievement:
                f.write(f"\\textbf{{{achievement.title}}}: {achievement.detail}\n")
                f.write("\n")
