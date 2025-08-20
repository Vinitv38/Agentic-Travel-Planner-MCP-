from mcp.server.fastmcp import FastMCP
import requests
from requests.structures import CaseInsensitiveDict
from config import logger
from dotenv import load_dotenv
import os


load_dotenv()
headers = CaseInsensitiveDict()
headers["Accept"] = "application/json"
mcp = FastMCP(
    name="Itenary Planner",
    host="0.0.0.0",  # only used for SSE transport (localhost)
    port=8050,
)

# @mcp.tool()
def geocode_location(city: str):
    url = f"https://api.geoapify.com/v1/geocode/search?text={city}&apiKey={os.getenv('GEOAPIFY_API_KEY')}"
    logger.info(f"Geocode function called, {city}")
    # headers = CaseInsensitiveDict()
    # headers["Accept"] = "application/json"
    
    resp = requests.get(url, headers=headers).json()
    # logger.info(f"URL Reponse: {resp.json()}")


    lat = resp["features"][0]["properties"]["lat"]
    long = resp["features"][0]["properties"]["lon"]
    
    logger.info("Coordinates fetched")
    

    logger.info('Fetching Attractions')

    url = f"https://api.geoapify.com/v2/places?categories=tourism.attraction,tourism.sights&filter=circle:{long},{lat},{5000}&limit=20&apiKey={os.getenv('GEOAPIFY_API_KEY')}"

    resp = requests.get(url, headers).json()
    # print(json.dumps(resp, indent=4))
    print({
        "type": "application/json",
        "data": [
            {
                "name": feat["properties"].get("name"),
                "address": feat["properties"].get("formatted"),
                "opening_hours": feat["properties"].get("opening_hours"),
                "lat": feat["properties"]["lat"],
                "lon": feat["properties"]["lon"],
            }
            for feat in resp.get("features", [])
        ]
    })
    return {
        "type": "application/json",
        "data": [
            {
                "name": feat["properties"].get("name"),
                "address": feat["properties"].get("formatted"),
                "opening_hours": feat["properties"].get("opening_hours"),
                "lat": feat["properties"]["lat"],
                "lon": feat["properties"]["lon"],
            }
            for feat in resp.get("features", [])
        ]
    }



@mcp.tool()
def geocode(city: str) -> dict:
    return geocode_location(city)

if __name__ == "__main__":
    mcp.run(transport="sse")