import os

def generate_recommendation(crop_result, weather_result, disease_result, market_result, lang="en"):
    lang = str(lang).strip().lower()

    
    # Initialize components
    recs = []
    reasons = []
    sources = []
    actions = []
    
    # Check what data was successfully retrieved
    has_crop = crop_result and hasattr(crop_result, "get") and crop_result.get("status") == "success" and "data" in crop_result
    has_weather = weather_result and hasattr(weather_result, "get") and weather_result.get("status") == "success" and "data" in weather_result
    has_disease = disease_result and hasattr(disease_result, "get") and disease_result.get("status") == "success" and disease_result.get("detected", False)
    has_market = market_result and hasattr(market_result, "get") and market_result.get("status") == "success" and market_result.get("found", False)

    
    # 1. Gather Crop Advisory info
    if has_crop:
        sources.append("Crop Advisory Agent (crop_data.json)")
        cdata = crop_result["data"]
        crop_name = cdata["name_hi"] if lang == "hi" else cdata["name_en"]
        
        sowing = cdata["sowing_hi"] if lang == "hi" else cdata["sowing_en"]
        fertilizer = cdata["fertilizer_hi"] if lang == "hi" else cdata["fertilizer_en"]
        irrigation = cdata["irrigation_hi"] if lang == "hi" else cdata["irrigation_en"]
        
        if lang == "hi":
            recs.append(f"यह **{crop_name}** की फसल के लिए योजना बनाने का समय है। बुवाई का समय: {sowing}।")
            reasons.append(f"चुनी गई फसल {crop_name} के स्थानीय कृषि डेटा के अनुसार, बुवाई और प्रबंधन की आवश्यकताएं उपलब्ध कराई गई हैं।")
            actions.append(f"उर्वरक मात्रा: {fertilizer}। {irrigation} का पालन करें।")
        else:
            recs.append(f"It is time to plan your **{crop_name}** crop. Sowing window: {sowing}.")
            reasons.append(f"Based on the local agriculture database for {crop_name}, we identified standard sowing, irrigation, and nutrient requirements.")
            actions.append(f"Apply NPK ratio: {fertilizer}. Follow irrigation schedule: {irrigation}.")
            
    # 2. Gather Weather details & correlate with Crop/Fertilizer
    if has_weather:
        sources.append("Weather Intelligence Agent (weather_data.json)")
        wdata = weather_result["data"]
        temp = wdata["temperature"]
        hum = wdata["humidity"]
        rain = wdata["rainfall"]
        forecast = wdata["forecast_hi"] if lang == "hi" else wdata["forecast_en"]
        adv = wdata["advisory_hi"] if lang == "hi" else wdata["advisory_en"]
        
        # Corelation logic: check weather details to override/enrich guidance
        is_heavy_rain = "heavy" in forecast.lower() or "भारी" in forecast or int(rain.replace("mm","").strip()) > 100
        is_hot = "heat" in forecast.lower() or "लू" in forecast or (temp and int(temp.replace("°C","").strip()) > 35)
        
        if lang == "hi":
            recs.append(f"मौसम पूर्वानुमान: **{forecast}** (तापमान: {temp}, आर्द्रता: {hum}, वर्षा: {rain})।")
            reasons.append(f"मौसम डेटा संकेत करता है कि वर्तमान में {forecast} की संभावना है।")
            if is_heavy_rain:
                recs.append("⚠️ **विशेष मौसम चेतावनी:** भारी बारिश के कारण खेतों में यूरिया/खाद न डालें और जल निकासी सुनिश्चित करें।")
                reasons.append("भारी बारिश उर्वरक को बहा देगी और फसलों को नुकसान पहुंचाएगी।")
                actions.append("खेत में पानी जमा न होने दें, जल निकासी नालियों को खोलें।")
            elif is_hot:
                recs.append("⚠️ **गर्मी की चेतावनी:** अत्यधिक तापमान के कारण सिंचाई बढ़ाएं।")
                reasons.append("उच्च तापमान फसलों में नमी का नुकसान (वाष्पीकरण) बढ़ा देता है।")
                actions.append("खेत में नमी बनाए रखने के लिए सुबह जल्दी या शाम को पानी दें।")
            actions.append(f"मौसम सलाह: {adv}")
        else:
            recs.append(f"Weather Forecast: **{forecast}** (Temp: {temp}, Humidity: {hum}, Rainfall: {rain}).")
            reasons.append(f"Local forecast forecasts {forecast} for your region.")
            if is_heavy_rain:
                recs.append("⚠️ **Critical Weather Alert:** Due to heavy rain, DELAY fertilizer application and ensure proper field drainage.")
                reasons.append("Applying nitrogen/NPK during heavy rains causes fertilizer runoff, leaching, and waste.")
                actions.append("Ensure drainage channels are clear to prevent waterlogging.")
            elif is_hot:
                recs.append("⚠️ **Heat Alert:** Due to high temperatures, increase irrigation frequency.")
                reasons.append("High temperatures increase evapotranspiration rates requiring soil moisture replenishment.")
                actions.append("Water crops during cooler hours (early morning or late evening) and consider mulching.")
            actions.append(f"Weather Advisory: {adv}")

    # 3. Handle Disease Alert (highest action priority)
    if has_disease:
        sources.append("Disease Detection Agent (disease_data.json)")
        ddata = disease_result["disease"]
        dname = ddata["disease_hi"] if lang == "hi" else ddata["disease_en"]
        dsymp = ddata["symptoms_hi"] if lang == "hi" else ddata["symptoms_en"]
        dtreat = ddata["treatment_hi"] if lang == "hi" else ddata["treatment_en"]
        dprev = ddata["prevention_hi"] if lang == "hi" else ddata["prevention_en"]
        conf = ddata["confidence"]
        
        if lang == "hi":
            recs.insert(0, f"🚨 **रोग चेतावनी:** {dname} का संदेह है (विश्वास स्तर: {conf})।")
            reasons.insert(0, f"आपके द्वारा बताए गए लक्षणों का मिलान स्थानीय रोग डेटाबेस में {dname} से हुआ है।")
            actions.insert(0, f"तत्काल उपचार: {dtreat}")
            actions.append(f"बचाव के उपाय: {dprev}")
        else:
            recs.insert(0, f"🚨 **Disease Alert:** Suspected {dname} (Confidence: {conf}).")
            reasons.insert(0, f"Your symptoms closely match the diagnostic signatures of {dname} in our local offline database.")
            actions.insert(0, f"Immediate Treatment: {dtreat}")
            actions.append(f"Prevention: {dprev}")
            
    # 4. Handle Mandi Market Prices
    if has_market:
        sources.append("Market Price Agent (mandi_prices.csv)")
        mdata = market_result["summary"]
        avg_price = mdata["avg_price"]
        max_price = mdata["max_price"]
        trend = mdata["trend"]
        mrec = mdata["recommendation_hi"] if lang == "hi" else mdata["recommendation_en"]
        
        if lang == "hi":
            recs.append(f"मंडी भाव विश्लेषण: औसत मूल्य ₹{avg_price}/क्विंटल, अधिकतम भाव ₹{max_price}/क्विंटal। बाजार का रुख: **{trend}**।")
            reasons.append(f"बाजार का रुझान {trend} होने के कारण बिक्री योजना प्रभावित होती है।")
            actions.append(f"मंडी सलाह: {mrec}")
        else:
            recs.append(f"Mandi Price Analysis: Average price ₹{avg_price}/q, Max price ₹{max_price}/q. Weekly Trend: **{trend}**.")
            reasons.append(f"Analyzing mandi csv logs shows a weekly price trend of '{trend}'.")
            actions.append(f"Market Action: {mrec}")

    # Fallback if nothing matched
    if not recs:
        if lang == "hi":
            recs.append("कृपया अपनी क्वेरी में विशिष्ट फसल नाम, मौसम, लक्षण या मंडी का उल्लेख करें (जैसे 'गेहूं की बुवाई', 'आलू के लक्षण', या 'मंडी भाव')।")
            reasons.append("क्वेरी से किसी भी विशिष्ट कृषि श्रेणी (फसल, मौसम, रोग, या बाजार) का पता नहीं चल पाया है।")
            sources.append("Query Routing Agent (intent rules)")
            actions.append("विशिष्ट शब्दों के साथ पुनः प्रयास करें, या नीचे दिए गए डैशबोर्ड विगेट्स का उपयोग करके सीधे जानकारी देखें।")
        else:
            recs.append("Please specify a crop name, weather location, symptoms, or market in your query (e.g., 'sowing wheat', 'potato spot symptoms', or 'mandi price').")
            reasons.append("The Query Router could not map your input to crop, weather, disease, or market categories.")
            sources.append("Query Routing Agent (intent rules)")
            actions.append("Try querying again using specific agricultural terms, or browse the categories directly in the dashboard cards.")

    # Format the final response following the Explainable AI guidelines
    if lang == "hi":
        rec_section = "\n- ".join(recs)
        why_section = "\n- ".join(reasons)
        sources_section = ", ".join(sources)
        action_section = "\n- ".join(actions)
        
        explainable_ai = f"""### 🌾 मुख्य सलाह (Recommendation)
- {rec_section}

### 💡 कारण और विश्लेषण (Why?)
- {why_section}

### 📋 प्रयुक्त डेटा स्रोत (Data Sources Used)
- {sources_section}

### 🚜 अगला व्यावहारिक कदम (Next Action)
- {action_section}
"""
    else:
        rec_section = "\n- ".join(recs)
        why_section = "\n- ".join(reasons)
        sources_section = ", ".join(sources)
        action_section = "\n- ".join(actions)
        
        explainable_ai = f"""### 🌾 Recommendation
- {rec_section}

### 💡 Why? (Reasoning & Insights)
- {why_section}

### 📋 Data Sources Used
- {sources_section}

### 🚜 Next Action (Practical Farming Guide)
- {action_section}
"""
    return explainable_ai
