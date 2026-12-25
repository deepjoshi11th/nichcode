from pydantic import BaseModel, Field

class SkillList(BaseModel):
    category:str = Field(description="category of the skill list")
    skills:list[str] = Field(default=[], description="skills related to the category MUST generate 4 to 6 skills")

class Experience(BaseModel):
    header:str = Field(description="Header of the experience")
    desc:str = Field(description="Detailed description of the experience")

class Project(BaseModel):
    title:str = Field(description="Title of the project")
    type:str = Field(description="Type of the project for example fullstack app, storage management platform")
    role:str = Field(description="Candidate role in the project")
    github:str | None = Field(default=None, description="Github source link for the project")
    live_link:str | None = Field(default=None, description="Live project link must be taken if provided in the data")
    time_from:str | None= Field(default=None, description="start time of the project involvement")
    time_to:str | None = Field(default=None, description="end time of the project or mention as present if continued")
    place:str = Field(description="place where the project was assoicated")
    points:list[Experience] = Field(description="experience points with header and description")

class Education(BaseModel):
    degree:str = Field(description="degree of the course")
    specialization:str = Field(description="specialization of the course")
    university:str = Field(description="name of the university")
    start_time:str = Field(description="start time of the course")
    end_time:str = Field(description="end time of the course")
    score:str = Field(description="score of the course")

class Certification(BaseModel):
    title:str = Field(description="title of the certifiacte")
    platform:str = Field(description="certificate provider platform")
    validity_start:str | None = Field(default=None, description="certificate validity start time")
    validity_end:str | None = Field(default=None, description="certificate validity end time")

class Achievement(BaseModel):
    title:str = Field(description="title of the achievement")
    detail:str = Field(description="small details about the achievement")

class Metadata(BaseModel):
    company_name:str = Field(description="Name of the company from the JD")

class PrimaryDetails(BaseModel):
    full_name:str = Field(description="Full name of the candidate")
    role:str = Field(description="Role as per the JD")
    city:str = Field(description="City of Residence")
    years_of_experience:str = Field(description="This field contains years of experience")
    contact_number:str = Field(description="contains the primary contact number")
    email:str = Field(description="email id of the candidate")
    portfolio:str = Field(description="portfolio URL of the candidate")
    github:str = Field(description="github id of the candidate")
    linkedin:str = Field(description="linkedin profile URL of the candidate")
    
class CandidateProfile(BaseModel):
    summary:str = Field(description="Professional summary of the candidate")
    primary:PrimaryDetails = Field(description="Primary details of the candidate")
    skillset:list[SkillList] = Field(description="list of various technical skill grouped by category, MUST generate 6 to 9 entries in the list")
    projects:list[Project] = Field(description="list of projects candidate wants to work on")
    education:list[Education] = Field(description="list of educational qualifications")
    certifications:list[Certification] = Field(description="list of certifications")
    achievement:list[Achievement] = Field(description="list of achievements")
    metadata:Metadata = Field(description="metadata regarding the job to which you are applying")
