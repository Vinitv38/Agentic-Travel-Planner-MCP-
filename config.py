import os
import logging
from dotenv import load_dotenv
from groq import AsyncGroq
import instructor

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MCP_SERVER_URL = os.getenv("MCP_SERVER_URL", "http://localhost:8050/sse")
model="llama-3.3-70b-versatile"

groq_client = AsyncGroq()
# groq_client = instructor.from_groq(groq)

