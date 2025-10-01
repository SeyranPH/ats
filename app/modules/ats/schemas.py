from typing import List, Optional, Literal
from pydantic import BaseModel

class WorkExperience(BaseModel):
    company: str
    position: str
    startDate: Optional[str] = None
    endDate: Optional[str] = None
    current: Optional[bool] = None
    description: Optional[str] = None
    location: Optional[str] = None


class Education(BaseModel):
    institution: str
    degree: str
    fieldOfStudy: Optional[str] = None
    startDate: Optional[str] = None
    endDate: Optional[str] = None
    gpa: Optional[str] = None
    location: Optional[str] = None


class Project(BaseModel):
    name: str
    description: Optional[str] = None
    technologies: List[str] = []
    startDate: Optional[str] = None
    endDate: Optional[str] = None
    url: Optional[str] = None


class ParsedResumeData(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None
    summary: Optional[str] = None
    experience: List[WorkExperience] = []
    education: List[Education] = []
    skills: List[str] = []
    certifications: Optional[List[str]] = None
    languages: Optional[List[str]] = None
    projects: Optional[List[Project]] = None
    rawText: str


class ParsedResumeResponse(BaseModel):
    success: bool
    filename: str
    data: ParsedResumeData

class ParseJobDescriptionDto(BaseModel):
    text: str


class JobDescriptionData(BaseModel):
    title: Optional[str] = None
    company: Optional[str] = None
    location: Optional[str] = None
    remoteWork: Optional[Literal["remote", "hybrid", "onsite"]] = None
    employmentType: Optional[Literal["full-time", "part-time", "contract", "internship"]] = None
    experienceLevel: Optional[Literal["entry", "mid", "senior", "executive"]] = None
    skills: List[str] = []
    responsibilities: List[str] = []
    requirements: List[str] = []
    benefits: List[str] = []
    description: str
    industry: Optional[str] = None
    department: Optional[str] = None


class JobDescriptionResponse(BaseModel):
    success: bool
    originalText: str
    data: JobDescriptionData

class AtsScoreRequest(BaseModel):
    resume: ParsedResumeData
    job: JobDescriptionData


class AtsScoreResponse(BaseModel):
    score: float  # 0–100 match score
    matched_skills: List[str]
    missing_skills: List[str]
    recommendations: List[str]
