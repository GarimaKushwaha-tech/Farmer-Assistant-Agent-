import os
import csv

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
        "rice": "paddy", "paddy": "paddy", "धान": "paddy", "चावल": "paddy", "chawal": "paddy",
        "mustard": "mustard", "सरसों": "mustard", "sarso": "mustard", "sarson": "mustard",
        "potato": "potato", "आलू": "potato", "aalu": "potato",
        "cotton": "cotton", "कपास": "cotton", "kapas": "cotton",
        "maize": "maize", "मक्का": "maize", "makka": "maize"
    }
    return mapping.get(name) or next((v for k, v in mapping.items() if k in name or name in k), None)

def get_market_prices(crop_name=None, state=None):
    normalized_crop = normalize_crop_name(crop_name) if crop_name else None
    
    try:
        path = get_dataset_path("mandi_prices.csv")
        results = []
        
        with open(path, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                crop_val = row.get("Crop", "").strip().lower()
                state_val = row.get("State", "").strip().lower()
                
                # Filter crop
                if normalized_crop and normalized_crop != crop_val:
                    continue
                # Filter state
                if state and str(state).strip().lower() not in state_val:
                    continue
                    
                results.append({
                    "state": row.get("State"),
                    "district": row.get("District"),
                    "mandi": row.get("Mandi"),
                    "crop": row.get("Crop"),
                    "price_per_q": int(row.get("Price_Per_Q", 0)),
                    "weekly_trend": row.get("Weekly_Trend"),
                    "volume": row.get("Volume")
                })
                
        if not results:
            return {
                "status": "success",
                "found": False,
                "message_en": f"No mandi price data found for crop '{crop_name}' in state '{state or 'any'}'.",
                "message_hi": f"राज्य '{state or 'कोई भी'}' में फसल '{crop_name}' के लिए मंडी मूल्य का डेटा नहीं मिला।"
            }
            
        prices = [r["price_per_q"] for r in results]
        avg_price = sum(prices) / len(prices)
        min_price = min(prices)
        max_price = max(prices)
        
        # Analyze trends to build market recommendation
        up_count = sum(1 for r in results if r["weekly_trend"].lower() == "up")
        down_count = sum(1 for r in results if r["weekly_trend"].lower() == "down")
        
        if up_count > down_count:
            recommendation_en = "Prices are on an upward trend. Recommend holding crop for a few days to get maximum returns if storage is available."
            recommendation_hi = "कीमतें बढ़ने की प्रवृत्ति पर हैं। यदि भंडारण उपलब्ध है, तो अधिकतम लाभ प्राप्त करने के लिए फसल को कुछ दिनों के लिए रोक कर रखने की सलाह दी जाती है।"
            trend_summary = "Upward"
        elif down_count > up_count:
            recommendation_en = "Prices are on a downward trend. Recommend selling immediately to avoid further losses, or transport to high demand markets."
            recommendation_hi = "कीमतें घटने की प्रवृत्ति पर हैं। अधिक नुकसान से बचने के लिए तुरंत बेचने, या उच्च मांग वाले बाजारों में ले जाने की सिफारिश की जाती है।"
            trend_summary = "Downward"
        else:
            recommendation_en = "Prices are stable. Sell in batches to meet immediate cash needs."
            recommendation_hi = "कीमतें स्थिर हैं। तत्काल नकद जरूरतों को पूरा करने के लिए बैचों में बेचें।"
            trend_summary = "Stable"
            
        return {
            "status": "success",
            "found": True,
            "crop": crop_name,
            "summary": {
                "avg_price": int(avg_price),
                "min_price": min_price,
                "max_price": max_price,
                "trend": trend_summary,
                "recommendation_en": recommendation_en,
                "recommendation_hi": recommendation_hi
            },
            "mandis": results
        }
        
    except Exception as e:
        return {
            "status": "error",
            "message_en": f"Failed to retrieve market prices: {str(e)}",
            "message_hi": f"मंडी मूल्य प्राप्त करने में विफल: {str(e)}"
        }
