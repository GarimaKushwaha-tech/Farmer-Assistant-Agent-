from agents.base_agent import BaseAgent

class DiseaseAgent(BaseAgent):
    def __init__(self):
        super().__init__("DiseaseDetectionAgent")
        
    def run(self, crop_name=None, symptoms=None, context=None):
        """Diagnoses disease by calling MCP tool, extracting missing values from context if possible."""
        if not crop_name and context and isinstance(context, dict):
            crop_name = context.get("crop")
            
        if not symptoms and context and isinstance(context, dict):
            symptoms = context.get("query")
            
        self.logger.info(f"Executing disease check for crop: {crop_name}, symptoms: {symptoms}")
        
        # If no crop name is identified, prompt tool but handle gracefully
        result = self.execute_mcp_tool("detect_crop_disease", {
            "crop_name": crop_name or "",
            "symptoms": symptoms or ""
        })
        return result
