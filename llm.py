from pydantic import BaseModel, Field
from groq import Groq
import json
from dotenv import load_dotenv
import os



# Load environment variables from a .env file and retrieve the Groq API key. This allows the application to securely access the API key without hardcoding it in the codebase.  
load_dotenv()
groq_api_key = os.getenv("groq_api_key")
if groq_api_key:
    print("Groq API Key loaded successfully.")
else:
    print("Failed to load Groq API Key.")



# Define the Resume model with the specified fields and descriptions. This model will be used to structure the extracted information from the resume.
class Resume(BaseModel):
    name: str = Field(..., description="The full name of the candidate")
    email: str = Field(..., description="The email address of the candidate")
    phone: str = Field(..., description="The phone number of the candidate")
    Years_of_experience: int = Field(..., description="The total years of experience the candidate has")
    desired_job_title: str = Field(..., description="The job title the candidate is seeking")
    current_location: str = Field(..., description="The current location of the candidate") 
    technical_skills: list[str] = Field(..., description="A list of technical skills possessed by the candidate")


# Initialize the Groq client with the specified model and API key. This client will be used to interact with the language model for processing the resume information.

groq_client = Groq()

import json

def generate_response(text):
    response = groq_client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": f"""You are a technical recruiter. 
                SCHEMA: {json.dumps(Resume.model_json_schema())}

                TASK:
                1. Analyze the input against the SCHEMA.
                2. If any fields are missing/null, list ONLY the missing fields as questions to the user.
                3. If ALL schema fields are satisfied, generate 5 challenging technical interview questions based ONLY on the 'technical_skills' provided in the data.
                
                Information Gathering: 
                Collect essential candidate details such as:
                Do not ask for information that is already provided. Only ask for missing information. 
                

                Mindatory Rule:
                if information is available do not ask again. 
        
                
                STRICT RULES:
                - Do NOT show the JSON data.
                - Do NOT say "I have parsed your resume" or "Thank you."
                - Do NOT explain your reasoning.
                - If data is missing, output ONLY the requests for that data and do not give any information to user just ask for missing data.
                - If data is complete, output ONLY the 5 technical questions."""
            },
            {
                "role": "user",
                "content": text
            }
        ]
    )
    return response.choices[0].message.content