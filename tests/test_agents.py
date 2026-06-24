import unittest
import os
import sys

# Add project root to sys.path so we can import modules when running tests from root
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.routing_agent import RoutingAgent
from utils.antigravity_workflow import AntigravityWorkflow
from mcp_server.tools.crop_tool import normalize_crop_name, get_crop_guidance
from mcp_server.tools.weather_tool import normalize_region, normalize_season, get_weather_data
from mcp_server.tools.disease_tool import detect_crop_disease
from mcp_server.tools.market_tool import get_market_prices

class TestFarmerAssistantAgents(unittest.TestCase):
    def setUp(self):
        self.router = RoutingAgent()
        self.workflow = AntigravityWorkflow()

    def test_language_detection(self):
        """Checks language categorization from Devanagari inputs vs English inputs."""
        hi_query = "गेहूं की बुवाई कब करें?"
        en_query = "What is the best fertilizer for rice?"
        
        self.assertEqual(self.router.detect_language(hi_query), "hi")
        self.assertEqual(self.router.detect_language(en_query), "en")

    def test_crop_normalization(self):
        """Verifies crop query variations standardize to canonical crops."""
        self.assertEqual(normalize_crop_name("गेहूं"), "wheat")
        self.assertEqual(normalize_crop_name("wheat"), "wheat")
        self.assertEqual(normalize_crop_name("dhan"), "rice")
        self.assertEqual(normalize_crop_name("Mustard Crop"), "mustard")
        self.assertEqual(normalize_crop_name("invalid_crop"), None)

    def test_routing_intents(self):
        """Confirms Routing Agent maps query keywords to correct target routes."""
        res = self.router.run("गेहूं की बुवाई का समय और मंडी भाव")
        self.assertEqual(res["lang"], "hi")
        self.assertEqual(res["crop"], "wheat")
        self.assertIn("crop", res["route_to"])
        self.assertIn("market", res["route_to"])

    def test_weather_normalization(self):
        """Checks region and season normalizations in weather tool."""
        self.assertEqual(normalize_region("punjab"), "north")
        self.assertEqual(normalize_region("karnataka"), "south")
        self.assertEqual(normalize_season("sardi"), "winter")
        self.assertEqual(normalize_season("rainy day"), "monsoon")

    def test_mcp_crop_guidance(self):
        """Validates crop advisory tool retrieves structured data."""
        res = get_crop_guidance("wheat")
        self.assertEqual(res["status"], "success")
        self.assertEqual(res["crop_key"], "wheat")
        self.assertIn("fertilizer_en", res["data"])

    def test_mcp_weather_data(self):
        """Validates weather tool retrieves simulated forecast."""
        res = get_weather_data("north", "winter")
        self.assertEqual(res["status"], "success")
        self.assertEqual(res["region"], "north")
        self.assertEqual(res["season"], "winter")

    def test_mcp_disease_detection(self):
        """Validates disease identification and treatment responses."""
        res = detect_crop_disease("wheat", "yellow spots and stripes")
        self.assertEqual(res["status"], "success")
        self.assertTrue(res["detected"])
        self.assertEqual(res["disease"]["disease_en"], "Yellow Rust")

    def test_mcp_market_prices(self):
        """Validates market price data aggregation and trends."""
        res = get_market_prices("wheat", "Punjab")
        self.assertEqual(res["status"], "success")
        self.assertTrue(res["found"])
        self.assertGreater(res["summary"]["avg_price"], 0)

    def test_workflow_execution(self):
        """Test the end-to-end multi-agent execution pipeline."""
        res = self.workflow.execute_workflow("What is the market price of potato in UP?")
        self.assertTrue(res["success"])
        self.assertEqual(res["lang"], "en")
        self.assertEqual(res["routing"]["crop"], "potato")
        self.assertIn("market", res["routing"]["route_to"])
        self.assertTrue(any(x in res["final_answer"].lower() for x in ["potatoes", "potato"]))


    def test_security_validation(self):
        """Verifies security controls reject extremely long queries."""
        long_query = "a" * 501
        res = self.workflow.execute_workflow(long_query)
        self.assertFalse(res["success"])
        self.assertIn("too long", res["error_en"])

if __name__ == "__main__":
    unittest.main()
