
import os
import uuid

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, validator
from typing import Dict
from dotenv import load_dotenv
load_dotenv()



app = FastAPI(title = "Welcome to AI Interviewer", version="0.0.1")

## Models
class CreateSessionRequest(BaseModel):
    job_role: str = Field(..., example="Software Engineer")
    experience_level: int = Field(..., ge = 0, le =50, example=5, description="Years of experience")
    
class CreateSessionResponse(BaseModel):
    session_id: str
    job_role: str 
    experience_level: int 

class SessionState(BaseModel):
    job_role: str
    experience_level: int
    
## In Memory Store
sessions: Dict[str, SessionState] = {}



## Routes

@app.get("/test")
async def test():
    return {"status":"Okay, Tested"} 



@app.post("/sessions", 
          response_model = CreateSessionResponse, status_code = 201)
async def create_session(payload: CreateSessionRequest):
    """ Create a new interview session and return the session ID. """
    sid = uuid.uuid4().hex
    state = SessionState(
        job_role = payload.job_role,
        experience_level = payload.experience_level,
    )
    sessions[sid] = state
    return CreateSessionResponse(
                                session_id=sid,
                                job_role = state.job_role,
                                experience_level = state.experience_level
                                )














# @app.get("/")
# async def root():
#     return {"message":"Hello, I am AI Interviewer."} 

# uvicorn main:app --reload --port 3000