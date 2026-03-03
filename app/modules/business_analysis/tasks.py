from .methods import generate_business_profile, research_market, analyze_competitors, swot_analysis, generate_business_report
from markdown import markdown
from weasyprint import HTML

from app.celery_app import celery_app

def business_analysis(business_idea: str, location: str, budget: str, target_market: str):
    research_context = ""
    queries = generate_business_profile(business_idea, location=location, budget=budget, target_market=target_market)
    
    for query in queries.queries[:2]:
        result = research_market(query)
        research_context += f"Query: {query}\nResult: {result}\n\n"
    
    # with open("research_context.txt", "w") as f:
    #     f.write(research_context)
    
    competitor_analysis = analyze_competitors(business_profile=queries, location=location)
    swot_result = swot_analysis(market_context=research_context, competitor_analysis=competitor_analysis, business_profile=queries)
    
    research_result = generate_business_report(
        business_idea=business_idea, 
        swot_result=swot_result,
        competitor_analysis=competitor_analysis, 
        market_context=research_context)
    
    if not research_result:
        raise ValueError("No research result received from the OpenAI API.")
    
    
    result = markdown(text=research_result, output="html")
    HTML(string=result).write_pdf("business_analysis_report.pdf")
    
@celery_app.task
def business_analysis_task(business_idea: str, location: str, budget: str, target_market: str):
    business_analysis(business_idea=business_idea, location=location, budget=budget, target_market=target_market)