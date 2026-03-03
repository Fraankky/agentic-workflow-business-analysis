from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference

from .modules.research.schema import ResearchInput
from .modules.research.tasks import research_task
from .modules.business_analysis.tasks import business_analysis_task
from .modules.business_analysis.schema import BusinessProfileInput


app = FastAPI()

@app.post("/research")
def do_research(body: ResearchInput):
    
    research_task.delay(body.topic)
    
    return {"message": "Research task processing."}


@app.post("/business-profile")
def do_business_profile(body: BusinessProfileInput):
    business_analysis_task.delay(
        business_idea=body.business_idea,
        location=body.location,
        budget=body.budget,
        target_market=body.target_market
    )
    
    return {"message": "Business profile task processing."}


@app.get("/scalar")
def get_scalar():
    return get_scalar_api_reference(
        openapi_url = app.openapi_url, 
        title= app.title 
    )