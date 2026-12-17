
from mcp.server.fastmcp import FastMCP
import httpx

mcp = FastMCP("weather-server")


@mcp.tool()
async def get_weather(city: str) -> str:
    """Get current weather information for a city."""

    async with httpx.AsyncClient(timeout=20) as client:

        # Step 1: Find city coordinates
        geo_response = await client.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={
                "name": city,
                "count": 1,
                "language": "en",
                "format": "json"
            }
        )

        geo_response.raise_for_status()
        geo_data = geo_response.json()

        results = geo_data.get("results", [])

        if not results:
            return f"City not found: {city}"

        place = results[0]

        latitude = place["latitude"]
        longitude = place["longitude"]

        # Step 2: Get current weather
        weather_response = await client.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m",
                "timezone": "auto"
            }
        )

        weather_response.raise_for_status()
        weather_data = weather_response.json()

        current = weather_data["current"]

        return (
            f"Weather in {place['name']}, {place.get('country', '')}:\n"
            f"Temperature: {current['temperature_2m']} °C\n"
            f"Feels like: {current['apparent_temperature']} °C\n"
            f"Humidity: {current['relative_humidity_2m']}%\n"
            f"Precipitation: {current['precipitation']} mm\n"
            f"Wind speed: {current['wind_speed_10m']} km/h\n"
            f"Weather code: {current['weather_code']}\n"
            f"Updated at: {current['time']}"
        )


if __name__ == "__main__":
    mcp.run()
