import re
from agents.base_agent import BaseAgent

class WeatherAgent(BaseAgent):
    def __init__(self):
        super().__init__("WeatherIntelligenceAgent")
        
    def extract_region_and_season(self, query):
        """Helper to scan query for custom regions or seasons."""
        if not query:
            return None, None
            
        query_lower = query.lower()
        region = None
        season = None
        
        # Region checks
        regions = {
            "north": ["north", "punjab", "haryana", "delhi", "up", "uttar", "उत्तर"],
            "south": ["south", "dakshin", "karnataka", "tamil", "kerala", "telangana", "andhra", "dakshin", "दक्षिण"],
            "east": ["east", "bihar", "bengal", "odisha", "poorv", "purv", "पूर्व"],
            "west": ["west", "rajasthan", "gujarat", "maharashtra", "mumbai", "pashchim", "पश्चिम"]
        }
        for r_key, patterns in regions.items():
            if any(p in query_lower for p in patterns):
                region = r_key
                break
                
        # Season checks
        seasons = {
            "winter": ["winter", "rabi", "sardi", "thand", "कोहरा", "ठंड", "सर्दी", "रबी"],
            "monsoon": ["monsoon", "kharif", "rainy", "rain", "barish", "वर्षा", "बारिश", "मानसून", "खरीफ"],
            "summer": ["summer", "zayad", "garmi", "loo", "गर्मी", "लू", "जायद", "धूप"]
        }
        for s_key, patterns in seasons.items():
            if any(p in query_lower for p in patterns):
                season = s_key
                break
                
        return region, season

    def run(self, query=None, context=None):
        """Fetches simulated weather and advice based on region/season extracted from query or context."""
        region, season = None, None
        
        # 1. Check direct query
        if query:
            region, season = self.extract_region_and_season(query)
            
        # 2. Check context if query didn't yield anything
        if not region and context and isinstance(context, dict):
            ctx_query = context.get("query")
            if ctx_query:
                region, season = self.extract_region_and_season(ctx_query)
                
        self.logger.info(f"Executing weather tool call. Region: {region}, Season: {season}")
        result = self.execute_mcp_tool("get_weather_data", {"region": region, "season": season})
        return result
