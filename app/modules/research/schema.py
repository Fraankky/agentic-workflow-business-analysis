from pydantic import BaseModel, Field

class QueriesSchema(BaseModel):
    queries: list[str] = Field(description="A list of search queries related to a given topic. Generate at most 3 queries.")
    
    
class ResearchInput(BaseModel):
    topic: str = Field(description="The research topic to generate queries for.")
    
