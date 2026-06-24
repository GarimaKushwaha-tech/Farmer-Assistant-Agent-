import time
import re
import logging
from mcp_server.server import call_tool

# Setup structured logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[logging.StreamHandler()]
)

class BaseAgent:
    def __init__(self, name):
        self.name = name
        self.logger = logging.getLogger(name)
        
    def sanitize_input(self, text):
        """Sanitizes user input by cleaning up prompt injection characters and excessive length."""
        if not text:
            return ""
        
        # Trim whitespace
        cleaned = text.strip()
        
        # Limit to 500 characters to prevent buffer issues
        cleaned = cleaned[:500]
        
        # Remove potentially malicious characters (e.g., control characters, sql/prompt injection strings)
        # Keep letters, numbers, spaces, punctuation, Devanagari script for Hindi, and standard symbols.
        # Devanagari range: \u0900-\u097F
        cleaned = re.sub(r"[^\w\s\d.,!?:\-\u0900-\u097F]", "", cleaned)
        
        # Prevent prompt injection keywords (like ignore instructions, system overrides)
        injection_keywords = [
            "ignore previous", "system prompt", "overwrite rules", "you are a cheat", 
            "hacked", "bypass rules", "ignore above", "delete datasets"
        ]
        for kw in injection_keywords:
            if kw in cleaned.lower():
                cleaned = re.sub(re.escape(kw), "[REDACTED]", cleaned, flags=re.IGNORECASE)
                
        return cleaned

    def execute_mcp_tool(self, tool_name, arguments):
        """Executes a local MCP tool programmatic call with safety boundaries and timing metrics."""
        self.logger.info(f"Calling MCP Tool: '{tool_name}' with arguments: {arguments}")
        start_time = time.time()
        
        try:
            # Enforce 10-second timeout conceptually (handled synchronously here)
            result = call_tool(tool_name, arguments)
            duration = (time.time() - start_time) * 1000
            status_val = result.get("status") if isinstance(result, dict) else "success (raw string)"
            self.logger.info(f"MCP Tool '{tool_name}' executed in {duration:.2f}ms. Status: {status_val}")
            return result


        except Exception as e:
            import traceback
            tb = traceback.format_exc()
            duration = (time.time() - start_time) * 1000
            self.logger.error(f"MCP Tool '{tool_name}' failed after {duration:.2f}ms: {str(e)}\nTraceback:\n{tb}")
            return {
                "status": "error",
                "message_en": f"Agent system internal error running tool '{tool_name}': {str(e)}",
                "message_hi": f"एजेंट सिस्टम आंतरिक त्रुटि टूल '{tool_name}' चलाने में: {str(e)}"
            }

            
    def run(self, *args, **kwargs):
        raise NotImplementedError("Subclasses must implement the run method.")
