from google import genai
from google.genai import types

from pydantic import BaseModel, Field
from prompting.util import fix_gemma_4_response

class MetaModel(BaseModel):
    company:str = Field(description="Name of the company")
    role:str = Field(description="Job Role")

def get_metadata(job_description_filepath, model_name) -> MetaModel:
    client = genai.Client()
    system_instruction = "From the provided job description. Identify the company name and role of the job"
    jd_file = client.files.upload(file=job_description_filepath, config=types.UploadFileConfig(mime_type="text/plain"))
    response = client.models.generate_content(
        model=model_name,
        contents=[jd_file],
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0,
            response_schema=MetaModel
        )
    )
    if response.text is None:
        raise Exception(f"Failed to generate exp JSON using {model_name}")
    print(response.text)
    if model_name.startswith("gemma-4"):
        return MetaModel.model_validate_json(fix_gemma_4_response(response.text))
    return MetaModel.model_validate_json(response.text)