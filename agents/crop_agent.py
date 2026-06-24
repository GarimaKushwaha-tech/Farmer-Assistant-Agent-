from agents.base_agent import BaseAgent

class CropAgent(BaseAgent):
    def __init__(self):
        super().__init__("CropAdvisoryAgent")
        
    def run(self, crop_name=None, context=None):
        """Fetches guidance details for a specific crop."""
        if not crop_name:
            # Try to look for crop name in context
            if context and isinstance(context, dict):
                crop_name = context.get("crop")
                
        if not crop_name:
            return {
                "status": "error",
                "message_en": "Please specify a crop name (e.g., Wheat, Rice, Potato) to get detailed advice.",
                "message_hi": "कृपया विस्तृत सलाह प्राप्त करने के लिए एक फसल का नाम (जैसे गेहूं, धान, आलू) निर्दिष्ट करें।"
            }
            
        self.logger.info(f"Executing crop advice search for '{crop_name}'")
        result = self.execute_mcp_tool("get_crop_guidance", {"crop_name": crop_name})
        return result
