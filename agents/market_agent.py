from agents.base_agent import BaseAgent

class MarketAgent(BaseAgent):
    def __init__(self):
        super().__init__("MarketPriceAgent")
        
    def extract_state(self, query):
        """Helper to scan query for state filters."""
        if not query:
            return None
        query_lower = query.lower()
        states = {
            "Punjab": ["punjab", "ludhiana", "पंजाब"],
            "Haryana": ["haryana", "karnal", "हरियाणा"],
            "Uttar Pradesh": ["uttar pradesh", "u.p.", "up", "hapur", "agra", "उत्तर प्रदेश", "यूपी"],
            "Rajasthan": ["rajasthan", "jaipur", "ganganagar", "sri ganganagar", "राजस्थान"],
            "Madhya Pradesh": ["madhya pradesh", "m.p.", "mp", "indore", "मध्य प्रदेश", "एमपी"],
            "Maharashtra": ["maharashtra", "nagpur", "mumbai", "महाराष्ट्र"],
            "Gujarat": ["gujarat", "rajkot", "गुजरात"],
            "Bihar": ["bihar", "patna", "बिहार"]
        }
        for state_name, patterns in states.items():
            if any(p in query_lower for p in patterns):
                return state_name
        return None

    def run(self, crop_name=None, query=None, context=None):
        """Retrieves mandi prices filtered by crop and state."""
        state = None
        
        # 1. Extract crop name from context if not directly passed
        if not crop_name and context and isinstance(context, dict):
            crop_name = context.get("crop")
            
        # 2. Extract state from query or context
        if query:
            state = self.extract_state(query)
        if not state and context and isinstance(context, dict):
            ctx_query = context.get("query")
            if ctx_query:
                state = self.extract_state(ctx_query)
                
        self.logger.info(f"Executing market price query. Crop: {crop_name}, State: {state}")
        result = self.execute_mcp_tool("get_market_prices", {"crop_name": crop_name, "state": state})
        return result
