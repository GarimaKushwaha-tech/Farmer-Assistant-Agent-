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
    mapping = {
        "wheat": "wheat", "गेहूं": "wheat", "gehu": "wheat", "gehun": "wheat",
        "rice": "rice", "paddy": "rice", "धान": "rice", "चावल": "rice", "chawal": "rice",
        "mustard": "mustard", "सरसों": "mustard", "sarso": "mustard", "sarson": "mustard",
        "potato": "potato", "आलू": "potato", "aalu": "potato",
        "cotton": "cotton", "कपास": "cotton", "kapas": "cotton",
        "maize": "maize", "मक्का": "maize", "makka": "maize"
    }
    return mapping.get(name) or next((v for k, v in mapping.items() if k in name or name in k), None)

def detect_crop_disease(crop_name, symptoms):
    normalized_crop = normalize_crop_name(crop_name)
    symptoms_lower = str(symptoms).strip().lower() if symptoms else ""
    
    try:
        path = get_dataset_path("disease_data.json")
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            
        diseases = data.get("diseases", [])
        
        matches = []
        for d in diseases:
            # Check crop match if crop_name was provided
            if normalized_crop and d["crop"] != normalized_crop:
                continue
                
            # Score symptoms match
            match_count = 0
            for keyword in d["symptoms_keywords"]:
                if keyword in symptoms_lower:
                    match_count += 1
            
            if match_count > 0 or (normalized_crop and not symptoms_lower):
                confidence = 50 + (match_count * 15)
                if confidence > 95:
                    confidence = 95
                if not symptoms_lower:
                    confidence = 30 # Default low confidence without symptoms
                    
                matches.append({
                    "disease_en": d["disease_en"],
                    "disease_hi": d["disease_hi"],
                    "confidence": f"{confidence}%",
                    "symptoms_en": d["symptoms_en"],
                    "symptoms_hi": d["symptoms_hi"],
                    "treatment_en": d["treatment_en"],
                    "treatment_hi": d["treatment_hi"],
                    "prevention_en": d["prevention_en"],
                    "prevention_hi": d["prevention_hi"],
                    "match_score": match_count
                })
                
        # Sort by match score
        matches = sorted(matches, key=lambda x: x["match_score"], reverse=True)
        
        if matches:
            return {
                "status": "success",
                "detected": True,
                "disease": matches[0]
            }
        else:
            return {
                "status": "success",
                "detected": False,
                "message_en": "No specific disease matched. Please check for water logging, nutrient deficiencies, or pests. Suggest contacting local Krishi Vigyan Kendra.",
                "message_hi": "किसी विशिष्ट रोग का मिलान नहीं हुआ। कृपया जलभराव, पोषक तत्वों की कमी या कीटों की जांच करें। स्थानीय कृषि विज्ञान केंद्र से संपर्क करने का सुझाव है।"
            }
            
    except Exception as e:
        return {
            "status": "error",
            "message_en": f"Failed to run disease diagnosis: {str(e)}",
            "message_hi": f"रोग निदान चलाने में विफल: {str(e)}"
        }
