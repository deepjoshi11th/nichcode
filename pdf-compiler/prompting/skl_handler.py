from prompting.prompt_handler import PromptHandler
from models import SkillList
from pydantic import BaseModel, Field

class SkillListList(BaseModel):
    skillset:list[SkillList] = Field(description="list of various technical skill grouped by category, MUST generate 6 to 9 entries in the list")

class SkillHandler(PromptHandler):
    def write(self):
     with open(self.output_filepath, mode="w") as f:
        f.write(f"\\begin{{tabular}}{{p{{15em}} p{{1em}} p{{39em}}}}\n")
        for category in self.candidate.skillset:
            f.write(f"\\skills{{{category.category}}} & &  ")
            for skill in category.skills:
                f.write(f" {skill} ·")
            f.write("\\\\\n")
        f.write(f"\\end{{tabular}}\n")
