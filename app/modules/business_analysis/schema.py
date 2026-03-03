from pydantic import BaseModel, Field

class BusinessProfileSchema(BaseModel):
    queries: list[str] = Field(description="A list of search queries related to a given topic. Generate at most 3 queries.")
    business_idea: str = ""
    location: str = ""
    budget: str = ""
    target_market: str = ""
    
class BusinessProfileInput(BaseModel):
    business_idea: str = Field(description="The business idea to generate a profile for.")
    location: str = Field(description="The location for the business profile.")
    budget: str = Field(description="The budget for the business profile.")
    target_market: str = Field(description="The target market for the business profile.")    
