import streamlit as st

def inject_custom_styles():
    """Injects custom CSS to style the Streamlit application with premium glassmorphic cards and dynamic micro-animations."""
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');
        
        html, body, [class*="css"] {
            font-family: 'Outfit', sans-serif;
        }
        
        /* Glassmorphism card style */
        .glass-card {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 20px;
            border: 1px solid rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            padding: 24px;
            margin: 16px 0;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.2);
            transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
        }
        
        .glass-card:hover {
            transform: translateY(-4px);
            border-color: rgba(76, 175, 80, 0.5); /* Ag Green hover highlight */
            box-shadow: 0 12px 40px 0 rgba(76, 175, 80, 0.15);
        }
        
        /* Specific header colors matching user guidelines */
        .card-title {
            color: #4CAF50; /* Ag Green */
            font-weight: 800;
            font-size: 1.4rem;
            margin-bottom: 12px;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .card-subtitle {
            color: #FFEB3B; /* Yellow accent */
            font-weight: 600;
            font-size: 1rem;
            margin-top: -6px;
            margin-bottom: 14px;
        }
        
        /* Stat Badge styling */
        .stat-badge {
            background: rgba(76, 175, 80, 0.15);
            color: #81C784;
            padding: 6px 12px;
            border-radius: 30px;
            font-size: 0.9rem;
            font-weight: 600;
            display: inline-block;
            margin: 4px;
            border: 1px solid rgba(76, 175, 80, 0.3);
        }
        
        .stat-badge-yellow {
            background: rgba(251, 192, 45, 0.15);
            color: #FDD835;
            padding: 6px 12px;
            border-radius: 30px;
            font-size: 0.9rem;
            font-weight: 600;
            display: inline-block;
            margin: 4px;
            border: 1px solid rgba(251, 192, 45, 0.3);
        }
        
        /* Timing trace list */
        .trace-container {
            background: rgba(13, 71, 161, 0.15);
            border-left: 4px solid #1E88E5;
            padding: 16px;
            border-radius: 0 16px 16px 0;
            margin-top: 15px;
        }
        
        .trace-item {
            font-family: monospace;
            font-size: 0.9rem;
            margin: 6px 0;
            color: #E3F2FD;
            display: flex;
            justify-content: space-between;
        }
        
        .trace-badge {
            background: #0D47A1;
            padding: 2px 8px;
            border-radius: 8px;
            font-weight: bold;
        }
        
        /* Pulse Animation for Voice Button */
        @keyframes pulse {
            0% { transform: scale(1); box-shadow: 0 0 0 0 rgba(76, 175, 80, 0.7); }
            70% { transform: scale(1.05); box-shadow: 0 0 0 10px rgba(76, 175, 80, 0); }
            100% { transform: scale(1); box-shadow: 0 0 0 0 rgba(76, 175, 80, 0); }
        }
        
        .pulse-button {
            animation: pulse 2s infinite;
        }
        
        /* Alerts styling */
        .warning-pill {
            background: rgba(244, 67, 54, 0.15);
            color: #EF5350;
            padding: 10px 16px;
            border-radius: 12px;
            font-weight: 600;
            border: 1px solid rgba(244, 67, 54, 0.3);
            margin: 10px 0;
        }
        </style>
    """, unsafe_allow_html=True)

def render_weather_card(weather_data, lang="en"):
    """Renders a beautiful glassmorphic card for weather results."""
    if not weather_data or weather_data.get("status") != "success":
        st.info("🌦️ Weather data skipped or unavailable." if lang == "en" else "🌦️ मौसम डेटा अनुपलब्ध है।")
        return
        
    wdata = weather_data["data"]
    region = weather_data["region"].upper()
    season = weather_data["season"].upper()
    
    forecast = wdata["forecast_hi"] if lang == "hi" else wdata["forecast_en"]
    adv = wdata["advisory_hi"] if lang == "hi" else wdata["advisory_en"]
    
    title_text = "🌤️ Weather Intelligence" if lang == "en" else "🌤️ मौसम पूर्वानुमान"
    subtitle_text = f"Region: {region} | Season: {season}" if lang == "en" else f"क्षेत्र: {region} | सीजन: {season}"
    
    temp_lbl = "Temp" if lang == "en" else "तापमान"
    hum_lbl = "Humidity" if lang == "en" else "आर्द्रता"
    rain_lbl = "Rainfall" if lang == "en" else "वर्षा"
    
    st.markdown(f"""
        <div class="glass-card">
            <div class="card-title">{title_text}</div>
            <div class="card-subtitle">{subtitle_text}</div>
            <div style="display: flex; flex-wrap: wrap; margin-bottom: 15px;">
                <div class="stat-badge">{temp_lbl}: <b>{wdata['temperature']}</b></div>
                <div class="stat-badge">{hum_lbl}: <b>{wdata['humidity']}</b></div>
                <div class="stat-badge">{rain_lbl}: <b>{wdata['rainfall']}</b></div>
            </div>
            <p style="font-size: 1.1rem; font-weight: bold; margin-bottom: 8px;">
                {forecast}
            </p>
            <p style="font-size: 0.95rem; color: #B0BEC5; line-height: 1.4;">
                💡 <b>{"Advisory" if lang == "en" else "सलाह"}:</b> {adv}
            </p>
        </div>
    """, unsafe_allow_html=True)

def render_crop_card(crop_data, lang="en"):
    """Renders a beautiful glassmorphic card for crop advice."""
    if not crop_data or crop_data.get("status") != "success":
        st.info("🌱 Crop advisory skipped or unavailable." if lang == "en" else "🌱 फसल सलाह अनुपलब्ध है।")
        return
        
    cdata = crop_data["data"]
    crop_name = cdata["name_hi"] if lang == "hi" else cdata["name_en"]
    sowing = cdata["sowing_hi"] if lang == "hi" else cdata["sowing_en"]
    temp = cdata["temperature_hi"] if lang == "hi" else cdata["temperature_en"]
    rain = cdata["rainfall_hi"] if lang == "hi" else cdata["rainfall_en"]
    soil = cdata["soil_hi"] if lang == "hi" else cdata["soil_en"]
    fertilizer = cdata["fertilizer_hi"] if lang == "hi" else cdata["fertilizer_en"]
    irrigation = cdata["irrigation_hi"] if lang == "hi" else cdata["irrigation_en"]
    tips = cdata["tips_hi"] if lang == "hi" else cdata["tips_en"]
    
    title_text = "🌾 Crop Advisory" if lang == "en" else "🌾 फसल सलाह"
    subtitle_text = f"Farming Guide for {crop_name}" if lang == "en" else f"{crop_name} के लिए कृषि गाइड"
    
    st.markdown(f"""
        <div class="glass-card">
            <div class="card-title">{title_text}</div>
            <div class="card-subtitle">{subtitle_text}</div>
            
            <p>📅 <b>{"Sowing Window" if lang == "en" else "बुवाई का समय"}:</b> {sowing}</p>
            <p>🌡️ <b>{"Ideal Temperature" if lang == "en" else "आदर्श तापमान"}:</b> {temp}</p>
            <p>💧 <b>{"Rainfall Required" if lang == "en" else "वर्षा की आवश्यकता"}:</b> {rain}</p>
            <p>⛰️ <b>{"Soil Suitability" if lang == "en" else "उपयुक्त मिट्टी"}:</b> {soil}</p>
            
            <div style="border-top: 1px solid rgba(255,255,255,0.1); margin-top: 10px; padding-top: 10px;">
                <p style="color: #FFEB3B;">🧪 <b>{"Fertilizer Plan" if lang == "en" else "उर्वरक कार्यक्रम"}:</b></p>
                <p style="font-size: 0.95rem; line-height: 1.4; color: #CFD8DC;">{fertilizer}</p>
            </div>
            
            <div style="border-top: 1px solid rgba(255,255,255,0.1); margin-top: 10px; padding-top: 10px;">
                <p style="color: #81C784;">🚰 <b>{"Irrigation Schedule" if lang == "en" else "सिंचाई अनुसूची"}:</b></p>
                <p style="font-size: 0.95rem; line-height: 1.4; color: #CFD8DC;">{irrigation}</p>
            </div>
            
            <div style="border-top: 1px solid rgba(255,255,255,0.1); margin-top: 10px; padding-top: 10px;">
                <p style="color: #81D4FA;">💡 <b>{"Pro Tip" if lang == "en" else "विशेष सुझाव"}:</b> {tips}</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

def render_disease_card(disease_data, lang="en"):
    """Renders a beautiful glassmorphic card for disease detection."""
    if not disease_data or disease_data.get("status") != "success":
        st.info("🦠 Disease diagnostics skipped or unavailable." if lang == "en" else "🦠 रोग निदान अनुपलब्ध है।")
        return
        
    title_text = "🦠 Disease Diagnostics" if lang == "en" else "🦠 रोग पहचान और निदान"
    
    if not disease_data.get("detected", False):
        msg = disease_data["message_hi"] if lang == "hi" else disease_data["message_en"]
        st.markdown(f"""
            <div class="glass-card">
                <div class="card-title">{title_text}</div>
                <div class="card-subtitle">{"No infection patterns matched" if lang == "en" else "संक्रमण पैटर्न नहीं मिले"}</div>
                <p style="color: #81C784; line-height: 1.4;">✅ {msg}</p>
            </div>
        """, unsafe_allow_html=True)
        return
        
    ddata = disease_data["disease"]
    dname = ddata["disease_hi"] if lang == "hi" else ddata["disease_en"]
    dsymp = ddata["symptoms_hi"] if lang == "hi" else ddata["symptoms_en"]
    dtreat = ddata["treatment_hi"] if lang == "hi" else ddata["treatment_en"]
    dprev = ddata["prevention_hi"] if lang == "hi" else ddata["prevention_en"]
    conf = ddata["confidence"]
    
    st.markdown(f"""
        <div class="glass-card">
            <div class="card-title" style="color: #EF5350;">{title_text}</div>
            <div class="card-subtitle" style="color: #FFEB3B;">🚨 Suspected: {dname} (Confidence: {conf})</div>
            
            <p>🔍 <b>{"Symptoms" if lang == "en" else "लक्षण"}:</b> {dsymp}</p>
            
            <div class="warning-pill">
                🛡️ <b>{"Recommended Treatment" if lang == "en" else "उपचार नुस्खा"}:</b><br/>
                <span style="font-weight: normal; font-size: 0.95rem;">{dtreat}</span>
            </div>
            
            <p style="font-size: 0.95rem; line-height: 1.4; color: #CFD8DC; margin-top: 10px;">
                🌱 <b>{"Prevention" if lang == "en" else "रोकथाम"}:</b> {dprev}
            </p>
        </div>
    """, unsafe_allow_html=True)

def render_market_card(market_data, lang="en"):
    """Renders a beautiful glassmorphic card for mandi market analysis."""
    if not market_data or market_data.get("status") != "success":
        st.info("📈 Market prices skipped or unavailable." if lang == "en" else "📈 बाजार मूल्य अनुपलब्ध हैं।")
        return
        
    title_text = "💰 Mandi Price Insights" if lang == "en" else "💰 मंडी भाव विश्लेषण"
    
    if not market_data.get("found", False):
        msg = market_data["message_hi"] if lang == "hi" else market_data["message_en"]
        st.markdown(f"""
            <div class="glass-card">
                <div class="card-title">{title_text}</div>
                <div class="card-subtitle">{"No local mandi log" if lang == "en" else "स्थानीय मंडी रिकॉर्ड नहीं"}</div>
                <p style="color: #B0BEC5;">{msg}</p>
            </div>
        """, unsafe_allow_html=True)
        return
        
    summary = market_data["summary"]
    trend = summary["trend"]
    avg = summary["avg_price"]
    max_p = summary["max_price"]
    min_p = summary["min_price"]
    mrec = summary["recommendation_hi"] if lang == "hi" else summary["recommendation_en"]
    
    trend_color = "#66BB6A" if trend == "Upward" else ("#EF5350" if trend == "Downward" else "#FFCA28")
    trend_arrow = "▲" if trend == "Upward" else ("▼" if trend == "Downward" else "●")
    
    st.markdown(f"""
        <div class="glass-card">
            <div class="card-title">{title_text}</div>
            <div class="card-subtitle">{"Live Mandi Trends" if lang == "en" else "लाइव मंडी रुझान"}</div>
            
            <div style="display: flex; flex-wrap: wrap; margin-bottom: 15px;">
                <div class="stat-badge">{"Avg Price" if lang == "en" else "औसत भाव"}: <b>₹{avg}/q</b></div>
                <div class="stat-badge">{"Max Price" if lang == "en" else "अधिकतम भाव"}: <b>₹{max_p}/q</b></div>
                <div class="stat-badge">{"Min Price" if lang == "en" else "न्यूनतम भाव"}: <b>₹{min_p}/q</b></div>
            </div>
            
            <div style="font-size: 1.2rem; font-weight: bold; margin-bottom: 12px;">
                {"Weekly Trend" if lang == "en" else "साप्ताहिक रुझान"}: 
                <span style="color: {trend_color};">{trend_arrow} {trend}</span>
            </div>
            
            <p style="font-size: 0.95rem; line-height: 1.4; color: #CFD8DC; border-left: 3px solid {trend_color}; padding-left: 10px;">
                📢 <b>{"Market Advisory" if lang == "en" else "बाजार सलाह"}:</b> {mrec}
            </p>
        </div>
    """, unsafe_allow_html=True)

def render_workflow_trace(trace_data, lang="en"):
    """Displays the execution traces of the agents and routing parameters inside a detailed tech card."""
    if not trace_data:
        return
        
    title = "⚙️ Antigravity Agent Orchestration Trace" if lang == "en" else "⚙️ एंटीग्रेविटी एजेंट ऑर्केस्ट्रेशन ट्रेस"
    st.markdown(f"""
        <div class="glass-card" style="border-color: rgba(13, 71, 161, 0.4);">
            <div class="card-title" style="color: #90CAF9;">{title}</div>
            <p style="font-size: 0.9rem; margin-top: -6px; color: #B0BEC5;">
                {"Real-time Agent Workflow Diagnostics (100% Offline)" if lang == "en" else "वास्तविक समय एजेंट वर्कफ़्लो डायग्नोस्टिक्स (100% ऑफ़लाइन)"}
            </p>
            <div class="trace-container">
    """, unsafe_allow_html=True)
    
    for agent_key, ms in trace_data.items():
        if agent_key == "total_time_ms":
            continue
        agent_name = agent_key.replace("_", " ").title()
        st.markdown(f"""
            <div class="trace-item">
                <span>🔄 {agent_name}</span>
                <span class="trace-badge">{ms} ms</span>
            </div>
        """, unsafe_allow_html=True)
        
    total = trace_data.get("total_time_ms", 0)
    st.markdown(f"""
            </div>
            <div style="margin-top: 12px; font-weight: bold; text-align: right; color: #FFEB3B; font-size: 1.05rem;">
                {"Total Latency" if lang == "en" else "कुल विलंबता"}: {total} ms
            </div>
        </div>
    """, unsafe_allow_html=True)
