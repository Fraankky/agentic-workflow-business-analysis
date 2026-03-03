from .methods import generate_queries, search_web, generate_report
from markdown import markdown
from weasyprint import HTML

from app.celery_app import celery_app

def research(topic: str):
    research_context = ""
    queries = generate_queries(topic)
    
    for query in queries.queries[:1]:
        result = search_web(query)
        research_context += f"Query: {query}\nResult: {result}\n\n"
    
    # with open("research_context.txt", "w") as f:
    #     f.write(research_context)
    
    research_result = generate_report(topic=topic, research_context=research_context)
    
    if not research_result:
        raise ValueError("No research result received from the OpenAI API.")
    
    
    result = markdown(text=research_result, output="html")
    HTML(string=result).write_pdf("research_report.pdf")
    
@celery_app.task
def research_task(topic: str):
    print(topic)