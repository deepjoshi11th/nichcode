from models import CandidateProfile

class PromptHandler:
    def __init__(self, output_filepath:str, candidate_profile:CandidateProfile) -> None:
        self.output_filepath = output_filepath
        self.candidate = candidate_profile

    def write(self):
        raise NotImplementedError("This is a base class and the method is not implemented for the baseclass")
