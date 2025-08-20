import asyncio
import json
from contextlib import AsyncExitStack
from typing import Any, Dict, List, Optional
from dotenv import load_dotenv
from mcp import ClientSession
from mcp.client.sse import sse_client
from groq import AsyncGroq
import logging

load_dotenv()

logging.basicConfig(
    level=logging.INFO,  # Change to DEBUG for more details
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)


class MCPClient:
    """ Main Client to intereact with the server and tools"""

    def __init__(self, model: str = "llama-3.3-70b-versatile"):
        self.session: Optional[ClientSession] = None
        self.exit_stack = AsyncExitStack()
        self.groq_client = AsyncGroq()
        self.model = model
        self.sse: Optional[Any] = None
        self.write: Optional[Any] = None

    async def connect_to_server(self, server_path: str = "http://localhost:8050/sse" ):
        "Connecting to a MCP Server"

        sse_transport = await self.exit_stack.enter_async_context(
            sse_client(server_path)
        )
        self.sse, self.write = sse_transport
        self.session = await self.exit_stack.enter_async_context(
            ClientSession(self.sse, self.write)
        )

        await self.session.initialize()

        logger.info(" Server Connected")

    
    async def get_mcp_tools(self) -> List[Dict[str, Any]]:
        """ Structuring tools in LLM format"""

        tools_result = self.session.list_tools()
        logger.info(" Tools Connected")

        return [
            {
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description,
                    "parameters": tool.inputSchema,
                }
            }
            for tool in tools_result.tools
        ]
        

    async def cleanup(self):
        """Clean up resonses"""

        await self.exit_stack.aclose



