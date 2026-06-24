import re
from agents.base_agent import BaseAgent

class RoutingAgent(BaseAgent):
    def __init__(self):
        super().__init__("QueryRoutingAgent")
        
    def detect_language(self, query):
        """Detects if the query is in Hindi by scanning for Devanagari script."""
        # Devanagari Unicode range: \u0900 to \u097F
        if re.search(r"[\u0900-\u097F]", query):
            return "hi"
        return "en"
        
    def extract_crop(self, query):
        """Extracts crop name from query if mentioned, avoiding substring overlap (like matching 'rice' in 'price')."""
        query_lower = query.lower()
        crops_vocab = {
            "wheat": ["wheat", "gehu", "gehun", "गेहूं", "गेहू"],
            "rice": ["rice", "paddy", "dhan", "chawal", "धान", "चावल"],
            "mustard": ["mustard", "sarso", "sarson", "सरसों", "सरसो"],
            "potato": ["potato", "aalu", "aaloo", "आलू"],
            "cotton": ["cotton", "kapas", "कपास"],
            "maize": ["maize", "makka", "makai", "मक्का", "मकई"]
        }
        for crop_key, keywords in crops_vocab.items():
            for kw in keywords:
                # If keyword contains Devanagari script, check simple substring match
                if re.search(r"[\u0900-\u097F]", kw):
                    if kw in query_lower:
                        return crop_key
                else:
                    # For English keywords, enforce word boundaries
                    if re.search(r"\b" + re.escape(kw) + r"\b", query_lower):
                        return crop_key
        return None


    def route_query(self, raw_query):
        """Analyzes query keywords to determine language, extracted parameters, and target agents."""
        cleaned_query = self.sanitize_input(raw_query)
        self.logger.info(f"Routing query: '{cleaned_query}'")
        
        lang = self.detect_language(cleaned_query)
        extracted_crop = self.extract_crop(cleaned_query)
        
        # Analyze intents
        query_lower = cleaned_query.lower()
        
        # Keyword dictionaries for routing
        intents = {
            "crop": ["sowing", "seed", "fertilizer", "npk", "irrigation", "water", "soil", "buwai", "khad", "bij", "pani", "sinchai", 
                     "बुवाई", "बीज", "उर्वरक", "सिंचाई", "पानी", "खाद", "मिट्टी", "समय"],
            "weather": ["weather", "rain", "temperature", "temp", "forecast", "humidity", "monsoon", "winter", "summer", "mausam", "barish", "thand", "garmi",
                        "मौसम", "बारिश", "तापमान", "पूर्वानुमान", "वर्षा", "ठंड", "गर्मी", "कोहरा", "धूप", "हवा"],
            "disease": ["disease", "rust", "smut", "blast", "spot", "blight", "symptom", "curl", "leaf", "rot", "treatment", "cure", "spray", "chemical", "organic", "rog", "bimari", "lakshan", "upchar", "chhidkaw",
                        "बीमारी", "रोग", "पीला रतुआ", "झुलसा", "धब्बा", "लक्षण", "मरोड़", "सड़न", "उपचार", "छिड़काव", "इलाज"],
            "market": ["market", "price", "mandi", "rate", "cost", "trend", "sell", "buy", "profit", "bhav", "keemat", "dar",
                       "बाजार", "कीमत", "मंडी", "भाव", "दर", "बिक्री", "मुनाफा", "पैसे"]
        }
        
        active_agents = []
        for agent_name, keywords in intents.items():
            if any(kw in query_lower for kw in keywords):
                active_agents.append(agent_name)
                
        # If a crop is identified, but no other specific intent is matched, default to crop and market
        if extracted_crop and not active_agents:
            active_agents = ["crop", "market"]
            
        # If still empty (generic greeting or query), activate all agents to generate a holistic dashboard output
        if not active_agents:
            active_agents = ["crop", "weather", "disease", "market"]
            
        # If crop is mentioned, crop agent should always be active
        if extracted_crop and "crop" not in active_agents:
            active_agents.append("crop")

        routing_details = {
            "query": cleaned_query,
            "lang": lang,
            "crop": extracted_crop,
            "route_to": active_agents
        }
        self.logger.info(f"Routing results: {routing_details}")
        return routing_details

    def run(self, raw_query):
        return self.route_query(raw_query)
