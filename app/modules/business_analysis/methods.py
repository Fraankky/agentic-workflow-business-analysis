from .prompt import REPORT_SYSTEM_PROMPT
import json
from .schema import BusinessProfileSchema
from app.utils.openai import oa_client
from app.utils.tavily import tavily_client

import logging


logger = logging.getLogger(__name__)

def generate_business_profile(business_idea: str, location: str, budget: str, target_market: str) -> BusinessProfileSchema:
    response = oa_client.chat.completions.parse(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant that generates a business profile based on a given topic."
            },
            {
                "role": "user",
                "content": f"Topic: {business_idea}\nLocation: {location}\nBudget: {budget}\nTarget Market: {target_market}"
            }
        ],
        response_format= BusinessProfileSchema,
    )

    if not response:
        raise ValueError("No response received from the OpenAI API.")

    parsed_data = response.choices[0].message.parsed.model_dump()  # type: ignore
    profile = BusinessProfileSchema(**parsed_data)
    profile.business_idea = business_idea
    profile.location = location
    profile.budget = budget
    profile.target_market = target_market
    logger.info(f"Generated Business Profile: {profile}")
    
    return profile

def research_market(query: str) -> str:
    result = tavily_client.search(query=query, search_depth="advanced", include_raw_content="markdown")
    logger.info(f"Search Result: {result}")

    response = oa_client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "Summarize this into informative content, please include date, number url/source."
            },
            {
                "role": "user",
                "content": f"Search Result: {json.dumps(result)}"
            }
        ],
    )
    return response.choices[0].message.content  # type: ignore


def analyze_competitors(business_profile: BusinessProfileSchema, location: str) -> str:
    response = oa_client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "Summarize the business profile and location into a competitor analysis."
            },
            {
                "role": "user",
                "content": f"Business Profile: {json.dumps(business_profile.model_dump())}\nLocation: {location}"
            }
        ],
    )
    return response.choices[0].message.content  # type: ignore


def swot_analysis(market_context: str, competitor_analysis: str, business_profile: BusinessProfileSchema) -> str:
    response = oa_client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "Summarize the market context and competitor analysis into a SWOT analysis."
            },
            {
                "role": "user",
                "content": f"Market Context: {market_context}\nCompetitor Analysis: {competitor_analysis}\nBusiness Profile: {json.dumps(business_profile.model_dump())}"
            }
        ],
    )
    return response.choices[0].message.content  # type: ignore

def generate_business_report(business_idea: str, swot_result: str, competitor_analysis: str, market_context: str) -> str:
    response = oa_client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": REPORT_SYSTEM_PROMPT.format(research_context=f"Market Context: {market_context}\nCompetitor Analysis: {competitor_analysis}\nSWOT Analysis: {swot_result}")
            },
            {
                "role": "user",
                "content": f"Business Idea: {business_idea}\n"
            }
        ],
    )

    return response.choices[0].message.content  # type: ignore