import time
import concurrent.futures
from agents.routing_agent import RoutingAgent
from agents.crop_agent import CropAgent
from agents.weather_agent import WeatherAgent
from agents.disease_agent import DiseaseAgent
from agents.market_agent import MarketAgent
from agents.recommendation_agent import RecommendationAgent

class AntigravityWorkflow:
    def __init__(self):
        self.router = RoutingAgent()
        self.crop_agent = CropAgent()
        self.weather_agent = WeatherAgent()
        self.disease_agent = DiseaseAgent()
        self.market_agent = MarketAgent()
        self.rec_agent = RecommendationAgent()

    def validate_query(self, query):
        """Pre-execution security layer to validate input length and basic formatting."""
        if not query or not str(query).strip():
            return False, "Query is empty.", "प्रश्नावली खाली है।"
            
        cleaned = query.strip()
        if len(cleaned) < 3:
            return False, "Query is too short. Please provide at least 3 characters.", "क्वेरी बहुत छोटी है। कृपया कम से कम 3 वर्ण दर्ज करें।"
            
        if len(cleaned) > 400:
            return False, "Query is too long. Limit queries to 400 characters for safety.", "क्वेरी बहुत लंबी है। सुरक्षा के लिए 400 वर्णों तक सीमित करें।"
            
        return True, None, None

    def execute_workflow(self, raw_query, override_lang=None):
        """Orchestrates the entire multi-agent flow with parallel tasks, timings, and fallbacks."""
        overall_start = time.time()
        
        # 1. Input Validation
        is_valid, err_en, err_hi = self.validate_query(raw_query)
        if not is_valid:
            return {
                "success": False,
                "error_en": err_en,
                "error_hi": err_hi,
                "trace": {"total_time_ms": 0}
            }
            
        trace = {}
        
        # 2. Run Query Routing Agent
        router_start = time.time()
        routing = self.router.run(raw_query)
        trace["routing_agent_ms"] = round((time.time() - router_start) * 1000, 2)
        
        lang = override_lang if override_lang else routing["lang"]
        crop_name = routing["crop"]
        target_routes = routing["route_to"]
        
        # Initialize default mock/empty results for agents
        crop_result = {"status": "skipped", "message_en": "Agent skipped", "message_hi": "एजेंट छोड़ दिया गया"}
        weather_result = {"status": "skipped", "message_en": "Agent skipped", "message_hi": "एजेंट छोड़ दिया गया"}
        disease_result = {"status": "skipped", "message_en": "Agent skipped", "message_hi": "एजेंट छोड़ दिया गया", "detected": False}
        market_result = {"status": "skipped", "message_en": "Agent skipped", "message_hi": "एजेंट छोड़ दिया गया", "found": False}
        
        # 3. Parallel Execution of Selected Agents using ThreadPoolExecutor (with safety timeouts and crash recovery)
        agent_tasks = {}
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
            if "crop" in target_routes:
                agent_tasks["crop"] = executor.submit(self.crop_agent.run, crop_name, routing)
            if "weather" in target_routes:
                agent_tasks["weather"] = executor.submit(self.weather_agent.run, raw_query, routing)
            if "disease" in target_routes:
                agent_tasks["disease"] = executor.submit(self.disease_agent.run, crop_name, raw_query, routing)
            if "market" in target_routes:
                agent_tasks["market"] = executor.submit(self.market_agent.run, crop_name, raw_query, routing)
                
            # Collect results with 5-second timeout safeguard
            for agent_key, future in agent_tasks.items():
                start_agent = time.time()
                try:
                    res = future.result(timeout=5.0)
                    agent_time = round((time.time() - start_agent) * 1000, 2)
                    trace[f"{agent_key}_agent_ms"] = agent_time
                    
                    if agent_key == "crop":
                        crop_result = res
                    elif agent_key == "weather":
                        weather_result = res
                    elif agent_key == "disease":
                        disease_result = res
                    elif agent_key == "market":
                        market_result = res
                except concurrent.futures.TimeoutError:
                    agent_time = round((time.time() - start_agent) * 1000, 2)
                    trace[f"{agent_key}_agent_ms"] = agent_time
                    err_msg = f"Agent execution timed out after 5 seconds."
                    err_msg_hi = f"एजेंट निष्पादन 5 सेकंड के बाद समय समाप्त हो गया।"
                    fallback_err = {"status": "error", "message_en": err_msg, "message_hi": err_msg_hi}
                    
                    if agent_key == "crop":
                        crop_result = fallback_err
                    elif agent_key == "weather":
                        weather_result = fallback_err
                    elif agent_key == "disease":
                        disease_result = {**fallback_err, "detected": False}
                    elif agent_key == "market":
                        market_result = {**fallback_err, "found": False}
                except Exception as ex:
                    agent_time = round((time.time() - start_agent) * 1000, 2)
                    trace[f"{agent_key}_agent_ms"] = agent_time
                    err_msg = f"Agent crashed: {str(ex)}"
                    err_msg_hi = f"एजेंट क्रैश हो गया: {str(ex)}"
                    fallback_err = {"status": "error", "message_en": err_msg, "message_hi": err_msg_hi}
                    
                    if agent_key == "crop":
                        crop_result = fallback_err
                    elif agent_key == "weather":
                        weather_result = fallback_err
                    elif agent_key == "disease":
                        disease_result = {**fallback_err, "detected": False}
                    elif agent_key == "market":
                        market_result = {**fallback_err, "found": False}

        # 4. Generate recommendation combining all active/fallback agents
        rec_start = time.time()
        final_answer = self.rec_agent.run(crop_result, weather_result, disease_result, market_result, lang)
        trace["recommendation_agent_ms"] = round((time.time() - rec_start) * 1000, 2)
        
        trace["total_time_ms"] = round((time.time() - overall_start) * 1000, 2)
        
        return {
            "success": True,
            "lang": lang,
            "routing": routing,
            "crop_result": crop_result,
            "weather_result": weather_result,
            "disease_result": disease_result,
            "market_result": market_result,
            "final_answer": final_answer,
            "trace": trace
        }
