from prompting.prompt_handler import PromptHandler

class HeaderHandler(PromptHandler):
    def write(self):
        with open(self.output_filepath, mode="w") as f:
            linkedInId = self.candidate.primary.linkedin.split("/")[-1]
            githubId = self.candidate.primary.github.split("/")[-1]
            f.write(f"\\def\\name{{{self.candidate.primary.full_name}}}\n")
            f.write(f"\\def\\city{{{self.candidate.primary.city}}}\n")
            f.write(f"\\def\\phone{{{self.candidate.primary.contact_number}}}\n")
            f.write(f"\\def\\email{{{self.candidate.primary.email}}}\n")
            f.write(f"\\def\\LinkedIn{{{linkedInId}}}\n")
            f.write(f"\\def\\github{{{githubId}}}\n")
            f.write(f"\\def\\role{{{self.candidate.primary.role}}}\n")
            f.write(f"\\def\\portfoliourl{{{self.candidate.primary.portfolio}}}\n")
            f.write(f"\\def\\portfolioname{{{self.candidate.primary.full_name}}}\n")
