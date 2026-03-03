from .prompt import REPORT_SYSTEM_PROMPT
import json
from .schema import QueriesSchema
from app.utils.openai import oa_client
from app.utils.tavily import tavily_client

import logging


logger = logging.getLogger(__name__)

def generate_queries(topic: str) -> QueriesSchema:
    response = oa_client.chat.completions.parse(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant that generates search queries based on a given topic."
            },
            {
                "role": "user",
                "content": f"Topic: {topic}"
            }
        ],
        response_format= QueriesSchema,
    )

    if not response:
        raise ValueError("No response received from the OpenAI API.")

    parsed_data = response.choices[0].message.parsed.model_dump()  # type: ignore
    logger.info(f"Search Result: {parsed_data}")
    return QueriesSchema(**parsed_data)

def search_web(query: str) -> str:
    result = tavily_client.search(query=query, search_depth="advanced", include_raw_content="markdown")
    logger.info(f"Search Result: {result}")

    response = oa_client.chat.completions.parse(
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


def generate_report(topic: str, research_context:str):
    response = oa_client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": REPORT_SYSTEM_PROMPT.format(research_context=research_context)
            },
            {
                "role": "user",
                "content": f"Topic: {topic}\n"
            }
        ],
    )

    return response.choices[0].message.content 