import streamlit as st
import pandas as pd
import json
import os

# Set page configuration first
st.set_page_config(
    page_title="Farmer Assistant Agent",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import local components and workflow
from frontend.components import (
    inject_custom_styles,
    render_weather_card,
    render_crop_card,
    render_disease_card,
    render_market_card,
    render_workflow_trace
)
from frontend.voice_input import render_voice_input_button
from utils.antigravity_workflow import AntigravityWorkflow

# Initialize workflow engine in session state
if "workflow" not in st.session_state:
    st.session_state.workflow = AntigravityWorkflow()

# Load styles
inject_custom_styles()

# ----------------- SESSION STATE & INITIALIZATION -----------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "current_response" not in st.session_state:
    st.session_state.current_response = None

# ----------------- PARSE VOICE PARAMETERS -----------------
# Check if parent iframe sent a transcribed voice query
if "voice_query" in st.query_params:
    voice_q = st.query_params["voice_query"]
    st.session_state.query_input = voice_q
    
    # Run the query instantly
    with st.spinner("Processing Voice Query..." if "voice_query" in st.query_params else "प्रक्रिया चल रही है..."):
        # Detect language and execute
        res = st.session_state.workflow.execute_workflow(voice_q)
        st.session_state.current_response = res
        
        # Save to chat history
        st.session_state.chat_history.append({
            "query": voice_q,
            "response": res
        })
    # Clean the query parameter so it does not keep triggering on refresh
    st.query_params.clear()

# ----------------- SIDEBAR & SETTINGS -----------------
st.sidebar.markdown("""
    <div style='text-align: center; margin-bottom: 20px;'>
        <h1 style='color: #4CAF50; margin: 0;'>🌾 Farmer AI</h1>
        <small style='color: #B0BEC5;'>Multi-Agent Agricultural System</small>
    </div>
""", unsafe_allow_html=True)

# Language Toggle
st.sidebar.subheader("🌐 Language / भाषा")
lang_option = st.sidebar.radio(
    "Choose Language",
    ["English", "हिन्दी (Hindi)"],
    index=0,
    label_visibility="collapsed"
)
lang = "hi" if "हिन्दी" in lang_option else "en"

# Navigation
st.sidebar.subheader("🧭 Navigation / नेविगेशन")
app_mode = st.sidebar.radio(
    "Go To",
    [
        "🚜 Farmer Dashboard",
        "📚 Crop Database",
        "🦠 Symptom Checker",
        "📊 Market Price Matrix",
        "🛡️ System Architecture & Security"
    ],
    label_visibility="collapsed"
)

# Reset Button
if st.sidebar.button("🧹 Clear Chat History" if lang == "en" else "🧹 चैट इतिहास साफ करें", use_container_width=True):
    st.session_state.chat_history = []
    st.session_state.current_response = None
    st.toast("History Cleared!" if lang == "en" else "इतिहास साफ कर दिया गया!")

# Info footer
st.sidebar.markdown("""
    <hr style="border-color: rgba(255,255,255,0.1)"/>
    <div style='font-size: 0.8rem; color: #78909C;'>
        💻 <b>System Mode:</b> 100% Offline (No Cloud APIs)<br/>
        📦 <b>Framework:</b> Google ADK & MCP Server<br/>
        ⚙️ <b>Orchestration:</b> Antigravity Engine
    </div>
""", unsafe_allow_html=True)


# ----------------- PAGE CONTENT -----------------
if app_mode == "🚜 Farmer Dashboard":
    # Header Banner
    title_text = "Farmer Assistant Agent" if lang == "en" else "किसान सहायक एजेंट"
    tagline = "AI-Powered Multi-Agent Agricultural Assistant for Indian Farmers" if lang == "en" else "भारतीय किसानों के लिए एआई-संचालित मल्टी-एजेंट कृषि सहायक"
    
    st.markdown(f"""
        <div style='background: linear-gradient(135deg, #0D47A1 0%, #1B5E20 100%); padding: 30px; border-radius: 24px; margin-bottom: 30px; border: 1px solid rgba(255,255,255,0.1);'>
            <h1 style='color: white; margin: 0; font-size: 2.5rem; font-weight: 800;'>🌾 {title_text}</h1>
            <p style='color: #FFEB3B; margin: 5px 0 0 0; font-size: 1.2rem; font-weight: 600;'>{tagline}</p>
        </div>
    """, unsafe_allow_html=True)
    
    # 2 Columns for Input: Voice and Text input
    col_input, col_voice = st.columns([3, 1])
    
    with col_input:
        query_placeholder = "Ask about sowing times, weather alerts, plant diseases, or crop prices..." if lang == "en" else "बुवाई के समय, मौसम की चेतावनी, पौधों के रोग, या फसल की कीमतों के बारे में पूछें..."
        user_query = st.text_input(
            "Enter Query" if lang == "en" else "अपनी समस्या दर्ज करें",
            placeholder=query_placeholder,
            key="query_text_box",
            label_visibility="collapsed"
        )
        
    with col_voice:
        st.markdown("<div style='margin-top: 2px;'></div>", unsafe_allow_html=True)
        render_voice_input_button(lang)
        
    submit_clicked = st.button("🔍 Search / खोजें" if lang == "en" else "🔍 खोज करें", type="primary", use_container_width=True)
    
    # Trigger execution if text submit is clicked
    if submit_clicked and user_query:
        with st.spinner("Processing..." if lang == "en" else "प्रक्रिया चल रही है..."):
            res = st.session_state.workflow.execute_workflow(user_query, override_lang=lang)
            st.session_state.current_response = res
            
            # Save to chat history
            st.session_state.chat_history.append({
                "query": user_query,
                "response": res
            })

    # Render results if present
    if st.session_state.current_response:
        res = st.session_state.current_response
        
        if not res["success"]:
            # Display safety validation error
            err_msg = res["error_hi"] if lang == "hi" else res["error_en"]
            st.error(f"⚠️ Validation Blocked: {err_msg}")
        else:
            # 2-Column layout for AI answer card and Agent outputs
            col_left, col_right = st.columns([5, 4])
            
            with col_left:
                st.markdown(f"""
                    <div class="glass-card" style="border-color: rgba(76, 175, 80, 0.4);">
                        <div class="card-title" style="color: #4CAF50;">💡 AI Recommendation / एआई सलाह</div>
                        <div style="line-height: 1.6; color: #ECEFF1; font-size: 1.05rem;">
                """, unsafe_allow_html=True)
                
                # Render markdown compiled response from recommendation agent
                st.markdown(res["final_answer"])
                
                st.markdown("</div></div>", unsafe_allow_html=True)
                
                # Render Routing & Timing trace
                render_workflow_trace(res["trace"], lang)
                
            with col_right:
                # Header showing which agents collaborated
                st.markdown(f"### 🤝 Collaborating Agents / सहयोगी एजेंट")
                
                # Render Crop card
                render_crop_card(res["crop_result"], lang)
                
                # Render Weather card
                render_weather_card(res["weather_result"], lang)
                
                # Render Disease card
                render_disease_card(res["disease_result"], lang)
                
                # Render Market card
                render_market_card(res["market_result"], lang)
                
    else:
        # Default dashboard landing page (if no query runs yet)
        st.markdown(f"### 📊 Live Regional Overview / लाइव क्षेत्रीय अवलोकन ({'North India' if lang == 'en' else 'उत्तर भारत'})")
        
        col_w, col_m = st.columns([1, 1])
        
        with col_w:
            # Render a default Northern Monsoon Weather overview
            default_weather = {
                "status": "success",
                "region": "north",
                "season": "monsoon",
                "data": {
                    "temperature": "30°C",
                    "humidity": "88%",
                    "rainfall": "15 mm",
                    "forecast_en": "Overcast clouds with scattered light showers",
                    "forecast_hi": "बादल छाए रहेंगे और छिटपुट हल्की बौछारें पड़ेंगी",
                    "advisory_en": "Monitor standing crops for water stagnation. Complete paddy transplantation.",
                    "advisory_hi": "खड़ी फसलों में जलभराव की निगरानी करें। धान की रोपाई पूरी करें।"
                }
            }
            render_weather_card(default_weather, lang)
            
        with col_m:
            # Render a default market index for Wheat in north (Punjab/Haryana)
            default_market = {
                "status": "success",
                "found": True,
                "summary": {
                    "avg_price": 2412,
                    "max_price": 2425,
                    "min_price": 2400,
                    "trend": "Upward",
                    "recommendation_en": "Wheat prices are stable to bullish. Favorable time for staggered sales.",
                    "recommendation_hi": "गेहूं की कीमतें स्थिर से तेज हैं। किश्तों में बिक्री के लिए अनुकूल समय है।"
                }
            }
            render_market_card(default_market, lang)

        # Quick Links / Suggested Queries
        st.markdown("💡 **Suggested Queries / सुझाए गए प्रश्न:**")
        sug_en = [
            "What is the best fertilizer for sowing wheat?",
            "गेहूं की बुवाई का सही समय क्या है?",
            "Potato leaves showing brown water spots, what is it?",
            "सरसों का मंडी भाव क्या है?"
        ]
        
        col_sug1, col_sug2 = st.columns([1, 1])
        with col_sug1:
            for s in sug_en[:2]:
                if st.button(s, key=f"sug_{s}", use_container_width=True):
                    st.session_state.query_input = s
                    st.query_params["voice_query"] = s
                    st.rerun()
        with col_sug2:
            for s in sug_en[2:]:
                if st.button(s, key=f"sug_{s}", use_container_width=True):
                    st.session_state.query_input = s
                    st.query_params["voice_query"] = s
                    st.rerun()

    # Chat history collapsible log
    if st.session_state.chat_history:
        with st.expander("💬 Query History Log / पूछताछ इतिहास लॉग", expanded=False):
            for i, item in enumerate(reversed(st.session_state.chat_history)):
                st.markdown(f"**Q: {item['query']}**")
                st.markdown(f"Language detected: `{item['response'].get('lang')}` | "
                            f"Extracted Crop: `{item['response']['routing'].get('crop') or 'None'}`")
                st.markdown("---")

elif app_mode == "📚 Crop Database":
    st.title("📚 Crop Reference Database" if lang == "en" else "📚 फसल संदर्भ डेटाबेस")
    
    # Load crop database
    path = os.path.join("datasets", "crop_data.json")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            cdata = json.load(f)
            
        crops = cdata.get("crops", {})
        
        crop_sel = st.selectbox(
            "Select Crop to view details" if lang == "en" else "विवरण देखने के लिए फसल चुनें",
            options=[crops[k]["name_en"] for k in crops],
            index=0
        )
        
        # Get matching crop key
        selected_key = next((k for k in crops if crops[k]["name_en"] == crop_sel), None)
        
        if selected_key:
            crop_info = {"status": "success", "data": crops[selected_key]}
            render_crop_card(crop_info, lang)
    else:
        st.error("Crop data file missing.")

elif app_mode == "🦠 Symptom Checker":
    st.title("🦠 Diagnostic Symptom Checker" if lang == "en" else "🦠 रोग निदान खोजक")
    st.write(
        "Diagnose crop disease instantly by selecting your crop and matching symptoms." 
        if lang == "en" else "अपनी फसल और लक्षणों का चयन करके तुरंत रोग की पहचान करें।"
    )
    
    col_c, col_s = st.columns([1, 2])
    
    with col_c:
        selected_crop = st.selectbox(
            "Crop / फसल",
            ["Wheat (गेहूं)", "Rice (धान)", "Mustard (सरसों)", "Potato (आलू)", "Cotton (कपास)", "Maize (मक्का)"]
        )
        # Normalize name
        crop_map = {
            "Wheat (गेहूं)": "wheat", "Rice (धान)": "rice", "Mustard (सरसों)": "mustard",
            "Potato (आलू)": "potato", "Cotton (कपास)": "cotton", "Maize (मक्का)": "maize"
        }
        crop_key = crop_map[selected_crop]
        
    with col_s:
        # Load common symptoms keywords for the crop
        symptom_choices = {
            "wheat": ["yellow stripes or spots on leaves", "black powdery heads instead of grain"],
            "rice": ["spindle or diamond spots with grey centers", "rusty brown patches on leaves"],
            "potato": ["dark brown water-soaked spots with white fuzz", "target-board circular rings"],
            "mustard": ["white/creamy pustules under leaves", "deformed flowers"],
            "cotton": ["leaves curling upward or downward with thick veins", "roots turning brown and plants wilting"],
            "maize": ["spots on leaves", "stunted growth"]
        }
        selected_symptom = st.selectbox(
            "Symptoms / लक्षण",
            options=symptom_choices[crop_key]
        )
        
    if st.button("Run Diagnostic Engine" if lang == "en" else "डायग्नोस्टिक इंजन चलाएं", type="primary"):
        # Run disease agent
        with st.spinner("Diagnosing..."):
            res = st.session_state.workflow.disease_agent.run(crop_name=crop_key, symptoms=selected_symptom)
            render_disease_card(res, lang)

elif app_mode == "📊 Market Price Matrix":
    st.title("📊 Mandi Price Matrix" if lang == "en" else "📊 मंडी मूल्य तालिका")
    st.write("Browse current price logs from offline mandi records." if lang == "en" else "ऑफ़लाइन मंडी रिकॉर्ड से वर्तमान मूल्य विवरण ब्राउज़ करें।")
    
    path = os.path.join("datasets", "mandi_prices.csv")
    if os.path.exists(path):
        df = pd.read_csv(path)
        
        # State Filter
        states_list = ["All States"] + list(df["State"].unique())
        selected_state = st.selectbox("Filter State / राज्य फ़िल्टर करें", states_list)
        
        # Crop Filter
        crops_list = ["All Crops"] + list(df["Crop"].unique())
        selected_crop = st.selectbox("Filter Crop / फसल फ़िल्टर करें", crops_list)
        
        filtered_df = df.copy()
        if selected_state != "All States":
            filtered_df = filtered_df[filtered_df["State"] == selected_state]
        if selected_crop != "All Crops":
            filtered_df = filtered_df[filtered_df["Crop"] == selected_crop]
            
        st.dataframe(filtered_df, use_container_width=True, hide_index=True)
        
        # Summary statistics
        if not filtered_df.empty:
            avg_p = int(filtered_df["Price_Per_Q"].mean())
            max_p = filtered_df["Price_Per_Q"].max()
            min_p = filtered_df["Price_Per_Q"].min()
            
            col_s1, col_s2, col_s3 = st.columns(3)
            col_s1.metric("Average Price / औसत मूल्य", f"₹{avg_p} / q")
            col_s2.metric("Max Price / अधिकतम मूल्य", f"₹{max_p} / q")
            col_s3.metric("Min Price / न्यूनतम मूल्य", f"₹{min_p} / q")
    else:
        st.error("Mandi prices file missing.")

elif app_mode == "🛡️ System Architecture & Security":
    st.title("🛡️ System Architecture & Offline Design")
    
    st.markdown("""
    The **Farmer Assistant Agent** is designed as a secure, high-speed, completely offline multi-agent architecture.
    It combines the rules and templates of **Google ADK** with the stdin/stdout standard **Model Context Protocol (MCP)**, orchestrated via **Antigravity**.
    
    ### 1. Multi-Agent Collaboration Workflow
    """)
    
    # Render system diagram
    # st.mermaid("""
    # graph TD
    #     User[Farmer Query] --> Router[Query Routing Agent]
    #     Router -->|Detects Language & Extract Terms| Workflow[Antigravity Orchestration Engine]
        
    #     subgraph Collab[Parallel Agent Execution]
    #         Workflow -->|Call Crop Tool| Crop[Crop Advisory Agent]
    #         Workflow -->|Call Weather Tool| Weather[Weather Intelligence Agent]
    #         Workflow -->|Call Disease Tool| Disease[Disease Detection Agent]
    #         Workflow -->|Call Market Tool| Market[Market Price Agent]
    #     end
        
    #     Crop -->|Guidance| Rec[Recommendation Agent]
    #     Weather -->|Forecast| Rec
    #     Disease -->|Diagnostics| Rec
    #     Market -->|Mandi Trend| Rec
        
    #     Rec -->|Construct structured Explainable AI Response| Answer[Final Answer UI Cards]
    # """)
    
    st.markdown("""
    ### 2. Implemented Security Controls
    - **Input Sanitization**: Query length is strict (between 3 and 400 characters). Special characters that resemble code/prompt injection vectors are scrubbed using regex patterns.
    - **Prompt Injection Defense**: Key bypass phrases are scrubbed and replaced with `[REDACTED]` prior to execution.
    - **Parallel Execution Safety**: Agent processes run inside concurrent thread pools. If an agent crashes or times out (5.0s cap), the workflow engine catches the exception and returns a graceful fallback model to prevent app crashes.
    - **Secure Offline Tools**: MCP tools execute locally within the python context. They only load designated JSON and CSV files and perform no external processes or networking calls, avoiding code execution exploits.
    
    ### 3. Explainable AI Structure
    Every response delivered to the farmer must provide transparency:
    1. **Recommendation**: Direct, clear actionable summaries.
    2. **Why?**: The logic, crop requirements, or market calculations that led to the recommendation.
    3. **Data Sources Used**: Explicit list of local agents or static datasets consulted.
    4. **Next Action**: Immediate practical tasks for the farmer to implement.
    """)
