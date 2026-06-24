import os
import json
from datetime import datetime

def get_dataset_path(filename):
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    path = os.path.join(base_dir, "datasets", filename)
    if os.path.exists(path):
        return path
    return os.path.join("datasets", filename)

def normalize_region(region_name):
    if not region_name:
        return "north"
    name = str(region_name).strip().lower()
    
    north_keys = ["north", "uttar", "punjab", "haryana", "uttar pradesh", "up", "delhi", "himachal", "jammu", "kashmir", "uttarakhand"]
    south_keys = ["south", "dakshin", "karnataka", "tamil nadu", "kerala", "andhra", "telangana", "bengaluru", "chennai", "hyderabad"]
    east_keys = ["east", "poorv", "bihar", "west bengal", "wb", "odisha", "jharkhand", "assam", "patna", "kolkata", "purv"]
    west_keys = ["west", "pashchim", "rajasthan", "gujarat", "maharashtra", "mumbai", "jaipur", "ahmedabad", "nagpur", "indore", "madhya pradesh", "mp", "central"]
    
    for key in north_keys:
        if key in name:
            return "north"
    for key in south_keys:
        if key in name:
            return "south"
    for key in east_keys:
        if key in name:
            return "east"
    for key in west_keys:
        if key in name:
            return "west"
            
    return "north"

def normalize_season(season_name):
    if not season_name:
        # Detect from current month
        month = datetime.now().month
        if month in [11, 12, 1, 2]:
            return "winter"
        elif month in [6, 7, 8, 9]:
            return "monsoon"
        else:
            return "summer"
            
    name = str(season_name).strip().lower()
    winter_keys = ["winter", "rabi", "sardi", "thand", "kohera", "fog", "cold", "january", "february", "november", "december"]
    monsoon_keys = ["monsoon", "kharif", "rainy", "rain", "barish", "varsa", "varsha", "june", "july", "august", "september"]
    summer_keys = ["summer", "zayad", "jayad", "garmi", "loo", "heat", "march", "april", "may", "october"]
    
    for key in winter_keys:
        if key in name:
            return "winter"
    for key in monsoon_keys:
        if key in name:
            return "monsoon"
    for key in summer_keys:
        if key in name:
            return "summer"
            
    return "monsoon"

def get_weather_data(region=None, season=None):
    norm_region = normalize_region(region)
    norm_season = normalize_season(season)
    
    try:
        path = get_dataset_path("weather_data.json")
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            
        region_data = data["weather"].get(norm_region, {})
        weather_info = region_data.get(norm_season)
        
        if weather_info:
            return {
                "status": "success",
                "region": norm_region,
                "season": norm_season,
                "data": weather_info
            }
        else:
            return {
                "status": "error",
                "message_en": "Weather details not found for selected region/season.",
                "message_hi": "चुने गए क्षेत्र/मौसम के लिए मौसम का विवरण नहीं मिला।"
            }
    except Exception as e:
        return {
            "status": "error",
            "message_en": f"Failed to read weather data: {str(e)}",
            "message_hi": f"मौसम डेटा पढ़ने में विफल: {str(e)}"
        }
