from typing import Optional
from pydantic import BaseModel, Field

class JobListingSchema(BaseModel):
    title: str = Field(..., description="A meaningful title representing the job listing.")
    job_url: str = Field(..., description="Link to the job listing.")
    job_type: Optional[str] = Field(..., description="Type of the job listing(e.g., Full-time, Part-time, Contract).")
    level: Optional[str] = Field(..., description="Experience level required for the job listing(e.g., Entry-level, Mid-level, Senior-level).")
    summary: Optional[str] = Field(..., description="A short and concise summary of the job listing.")
    salary: Optional[str] = Field(..., description="Salary information for the job listing, if available.")
    posted: Optional[str] = Field(..., description="The date when the job listing was posted.")
    applicants: Optional[int] = Field(..., description="Number of applicants for the job listing, if available.")

    
class JobListingsResponseSchema(BaseModel):
    listings: list[JobListingSchema]