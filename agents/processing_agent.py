from client import MCPClient
from .get_attractions import attractions
from config import logger

async def process(userinput: str, client: MCPClient):
    
    logger.info('Staring to processing the request')
    # TODO Step1: Call the input analyzer 

    # Step 2: finding attractions
    attractions_list = await attractions(userinput, client)
    if attractions_list: return attractions_list
    return ['Apple']


    