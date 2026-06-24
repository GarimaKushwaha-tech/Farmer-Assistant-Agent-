import os
import json

def get_dataset_path(filename):
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    path = os.path.join(base_dir, "datasets", filename)
    if os.path.exists(path):
        return path
    return os.path.join("datasets", filename)

def normalize_crop_name(name):
    if not name:
        return None
    name = str(name).strip().lower()
    
    # Crop aliases mapping for English, Hindi, and transliterated terms
    mapping = {
        "wheat": "wheat", "गेहूं": "wheat", "गेहू": "wheat", "gehu": "wheat", "gehun": "wheat",
        "rice": "rice", "paddy": "rice", "धान": "rice", "चावल": "rice", "chawal": "rice", "dhan": "rice",
        "mustard": "mustard", "सरसों": "mustard", "सरसो": "mustard", "sarso": "mustard", "sarson": "mustard",
        "potato": "potato", "आलू": "potato", "aaloo": "potato", "aalu": "potato",
        "cotton": "cotton", "कपास": "cotton", "kapas": "cotton",
        "maize": "maize", "मक्का": "maize", "मकई": "maize", "makka": "maize", "makai": "maize"
    }
    
    # Try direct mapping
    if name in mapping:
        return mapping[name]
        
    # Check substring matches
    for key, val in mapping.items():
        if key in name or name in key:
            return val
            
    return None

def get_crop_guidance(crop_name):
    normalized = normalize_crop_name(crop_name)
    if not normalized:
        return {
            "status": "error",
            "message_en": f"Crop '{crop_name}' is not supported. Supported crops: Wheat, Rice, Mustard, Potato, Cotton, Maize.",
            "message_hi": f"फसल '{crop_name}' समर्थित नहीं है। समर्थित फसलें: गेहूं, धान, सरसों, आलू, कपास, मक्का।"
        }
        
    try:
        path = get_dataset_path("crop_data.json")
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            
        crop_info = data["crops"].get(normalized)
        if crop_info:
            return {
                "status": "success",
                "crop_key": normalized,
                "data": crop_info
            }
        else:
            return {
                "status": "error",
                "message_en": "Crop details not found in database.",
                "message_hi": "डेटाबेस में फसल का विवरण नहीं मिला।"
            }
    except Exception as e:
        return {
            "status": "error",
            "message_en": f"Failed to read crop data: {str(e)}",
            "message_hi": f"फसल डेटा पढ़ने में विफल: {str(e)}"
        }
