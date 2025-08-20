import json
import instructor
from config import logger, groq_client, model
from .schema import Attraction_Model

logger.info('get_attractions') 

async def get_mcp_tools(session):
    tools_result = await session.list_tools()
    return [
        {
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description,
                "parameters": tool.inputSchema,
            },
        }
        for tool in tools_result.tools
    ]


async def attractions(userinput: str, mcp_client):
    """Processing the query using tools and returning clean unique attractions"""
    logger.info("Starting to fetch attractions")
    tools = await get_mcp_tools(mcp_client.session)

    response = await groq_client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": """
# You are an assistant with access to tools. 
# For each user request, decide which tools to use and in what order. 
# If a query involves a location, find its coordinates first, then use those coordinates to get attractions in the city data.
"""
            },
            {"role": "user", "content": userinput}
        ],
        tools=tools,
        tool_choice="auto"
    )

    logger.info(f"Response from first LLM call: {json.dumps(response.model_dump(), indent=4)}")
    final_response = response.choices[0].message

    if final_response.tool_calls:
        all_tool_data = []

        for tool_call in final_response.tool_calls:
            result = await mcp_client.session.call_tool(
                tool_call.function.name,
                arguments=json.loads(tool_call.function.arguments)
            )
            # Parse the JSON string returned by the tool
            tool_json = json.loads(result.content[0].text)
            all_tool_data.extend(tool_json.get("data", []))  # collect all attractions

        # Remove duplicates based on name + address
        unique_attractions = []
        seen = set()
        for attraction in all_tool_data:
            key = (attraction.get("name"), attraction.get("address"))
            if key not in seen:
                seen.add(key)
                unique_attractions.append(attraction)

        return unique_attractions
    # If LLM gave a direct response without tools
    return {"type": "text", "data": final_response.content}
