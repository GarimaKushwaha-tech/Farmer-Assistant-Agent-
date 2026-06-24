from agents.base_agent import BaseAgent

class RecommendationAgent(BaseAgent):
    def __init__(self):
        super().__init__("RecommendationAgent")
        
    def run(self, crop_result, weather_result, disease_result, market_result, lang="en"):
        """Compiles results from all agents and invokes the local reasoning recommendation tool."""
        self.logger.info(f"Synthesizing recommendation in language: '{lang}'")
        
        result = self.execute_mcp_tool("generate_recommendation", {
            "crop_result": crop_result,
            "weather_result": weather_result,
            "disease_result": disease_result,
            "market_result": market_result,
            "lang": lang
        })
        
        # Recommendation tool returns a string or dictionary. Ensure we return a clean structure.
        return result
