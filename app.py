from fastapi import FastAPI
from client import MCPClient
from agents.processing_agent import process
from contextlib import asynccontextmanager

mcp_client = MCPClient()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await mcp_client.connect_to_server()
    yield
    # Shutdown
    await mcp_client.cleanup()

app = FastAPI(title="Multi-Agent MCP API", lifespan=lifespan)

@app.get("/")
def root():
    return {"message": "FastAPI Backend Started"}


@app.get("/process")
async def process_query():
    result = await process("kodaikanal", mcp_client)
    # print(result)
    if result:
        return result
    return {"message": "Not a valid calendar event or low confidence"}