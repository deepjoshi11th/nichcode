from prompting.prompt_handler import PromptHandler
from models import Project
from pydantic import BaseModel, Field

class ProjectList(BaseModel):
    projects:list[Project] = Field(description="list of projects candidate have worked on")

class ExperienceHandler(PromptHandler):
    def write(self):
        with open(self.output_filepath, mode="w") as f:
            for project in self.candidate.projects:
                title = project.title
                if project.live_link:
                    title = f"\\href{{{project.live_link}}}{{{project.title}}}"
                else:
                    title = f"{{{project.title}}}"
                timeline = None
                if project.time_from and project.time_to:
                    timeline = f"\\hfill {project.time_from} --- {project.time_to}"
                elif project.time_from:
                    timeline = f"\\hfill {project.time_from} --- present"
                f.write(f"\\subsection{{{project.type} / ")
                f.write(title)
                if timeline:
                    f.write(timeline)
                f.write(f"}}\n")
                f.write(f"\\subtext{{{project.role}\\hfill {project.place}}}\n")
                f.write(f"\\begin{{zitemize}}\n")
                for point in project.points:
                    f.write(f"\\item \\textbf{{{point.header}}}: {point.desc}\n")
                f.write(f"\\end{{zitemize}}\n")
