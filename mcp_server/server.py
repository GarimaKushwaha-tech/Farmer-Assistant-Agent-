import sys
import json
import traceback

# Import tools locally
from mcp_server.tools.weather_tool import get_weather_data
from mcp_server.tools.crop_tool import get_crop_guidance
from mcp_server.tools.disease_tool import detect_crop_disease
from mcp_server.tools.market_tool import get_market_prices
from mcp_server.tools.recommendation_tool import generate_recommendation

# Define Tool Schemas (Model Context Protocol compliant)
TOOLS_LIST = [
    {
        "name": "get_weather_data",
        "description": "Fetch simulated weather forecast and advisory for an Indian region and season.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "region": {"type": "string", "description": "Indian region (north, south, east, west)"},
                "season": {"type": "string", "description": "Agricultural season (winter/rabi, monsoon/kharif, summer/zayad)"}
            }
        }
    },
    {
        "name": "get_crop_guidance",
        "description": "Fetch sowing window, fertilizer, irrigation, and tips for a crop.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "crop_name": {"type": "string", "description": "Crop name (wheat, rice, mustard, potato, cotton, maize)"}
            },
            "required": ["crop_name"]
        }
    },
    {
        "name": "detect_crop_disease",
        "description": "Diagnose crop disease based on symptoms and get treatment recommendations.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "crop_name": {"type": "string", "description": "Crop name (wheat, rice, mustard, potato, cotton, maize)"},
                "symptoms": {"type": "string", "description": "Symptoms observed (e.g., yellow spots, white spots, black powder)"}
            },
            "required": ["crop_name", "symptoms"]
        }
    },
    {
        "name": "get_market_prices",
        "description": "Retrieve current and historical mandi price trends, and volume for a crop.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "crop_name": {"type": "string", "description": "Crop name"},
                "state": {"type": "string", "description": "State name to filter mandi prices"}
            },
            "required": ["crop_name"]
        }
    },
    {
        "name": "generate_recommendation",
        "description": "Consolidate crop, weather, disease, and market insights into a structured recommendation.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "crop_result": {"type": "object", "description": "Output of get_crop_guidance"},
                "weather_result": {"type": "object", "description": "Output of get_weather_data"},
                "disease_result": {"type": "object", "description": "Output of detect_crop_disease"},
                "market_result": {"type": "object", "description": "Output of get_market_prices"},
                "lang": {"type": "string", "description": "Response language ('en' or 'hi')"}
            },
            "required": ["crop_result", "weather_result", "disease_result", "market_result"]
        }
    }
]

def call_tool(name, arguments):
    """Executes the matching Python tool function based on MCP tool name."""
    if name == "get_weather_data":
        region = arguments.get("region")
        season = arguments.get("season")
        return get_weather_data(region, season)
        
    elif name == "get_crop_guidance":
        crop_name = arguments.get("crop_name")
        return get_crop_guidance(crop_name)
        
    elif name == "detect_crop_disease":
        crop_name = arguments.get("crop_name")
        symptoms = arguments.get("symptoms")
        return detect_crop_disease(crop_name, symptoms)
        
    elif name == "get_market_prices":
        crop_name = arguments.get("crop_name")
        state = arguments.get("state")
        return get_market_prices(crop_name, state)
        
    elif name == "generate_recommendation":
        crop_result = arguments.get("crop_result")
        weather_result = arguments.get("weather_result")
        disease_result = arguments.get("disease_result")
        market_result = arguments.get("market_result")
        lang = arguments.get("lang", "en")
        return generate_recommendation(crop_result, weather_result, disease_result, market_result, lang)
        
    else:
        raise ValueError(f"Unknown tool: {name}")

def handle_request(request_str):
    """Parses a JSON-RPC request and executes the corresponding MCP logic."""
    try:
        req = json.loads(request_str)
        method = req.get("method")
        req_id = req.get("id")
        
        if method == "tools/list":
            return {
                "jsonrpc": "2.0",
                "result": {"tools": TOOLS_LIST},
                "id": req_id
            }
            
        elif method == "tools/call":
            params = req.get("params", {})
            tool_name = params.get("name")
            arguments = params.get("arguments", {})
            
            try:
                result_data = call_tool(tool_name, arguments)
                return {
                    "jsonrpc": "2.0",
                    "result": {
                        "content": [
                            {
                                "type": "text",
                                "text": json.dumps(result_data, ensure_ascii=False)
                            }
                        ]
                    },
                    "id": req_id
                }
            except Exception as tool_err:
                return {
                    "jsonrpc": "2.0",
                    "error": {
                        "code": -32000,
                        "message": f"Tool execution failed: {str(tool_err)}"
                    },
                    "id": req_id
                }
        else:
            return {
                "jsonrpc": "2.0",
                "error": {
                    "code": -32601,
                    "message": f"Method not found: {method}"
                },
                "id": req_id
            }
    except Exception as e:
        return {
            "jsonrpc": "2.0",
            "error": {
                "code": -32700,
                "message": f"Parse error or system crash: {str(e)}"
            },
            "id": None
        }

def main():
    """Main execution loop for JSON-RPC communications over stdin/stdout."""
    # Write a start notice to stderr (so stdin/stdout stays clean for JSON)
    sys.stderr.write("Farmer Assistant local MCP server running over stdin/stdout...\n")
    sys.stderr.flush()
    
    for line in sys.stdin:
        if not line.strip():
            continue
        response = handle_request(line)
        sys.stdout.write(json.dumps(response, ensure_ascii=False) + "\n")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
