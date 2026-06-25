# 🌾 BharatAI Farmer Assistant Agent

### Offline Multi-Agent Agricultural Intelligence System

> Empowering Indian Farmers with AI-Driven Crop Advisory, Weather Insights, Disease Diagnosis, and Market Intelligence — Completely Offline.

---

## 🚀 Problem Statement

Millions of Indian farmers depend on timely information regarding crop management, weather conditions, disease prevention, and mandi prices. However, reliable internet access is not always available in rural regions.

The challenge is to build an intelligent assistant capable of providing agricultural guidance even in low-connectivity environments.

**BharatAI Farmer Assistant** solves this challenge through a fully offline multi-agent AI architecture that delivers actionable farming recommendations using local datasets and collaborative agent reasoning.

---

# 🌟 Project Vision

To create an accessible, explainable, and intelligent farming assistant that empowers farmers with accurate agricultural guidance without requiring internet connectivity, cloud APIs, or external AI services.

---

# 🎯 Key Features

✅ Crop Advisory & Best Farming Practices

✅ Offline Weather Intelligence

✅ Plant Disease Identification & Treatment Suggestions

✅ Mandi Price Analysis & Market Insights

✅ Hindi + English Language Support

✅ Voice-to-Text Query Input

✅ Explainable AI Recommendations

✅ Multi-Agent Collaboration

✅ Fully Offline Operation

✅ Zero API Dependency

---

# 🧠 System Architecture

The project follows a **Multi-Agent AI Architecture** inspired by Google ADK principles and coordinated using Antigravity workflows.

```text
                    User Query
                          │
                          ▼
               Query Routing Agent
                          │
     ┌────────────┬────────────┬────────────┐
     ▼            ▼            ▼            ▼
 Crop Agent   Weather Agent Disease Agent Market Agent
     │            │            │            │
     └────────────┴────────────┴────────────┘
                          │
                          ▼
                Recommendation Agent
                          │
                          ▼
                  Final AI Response
```
<img width="1667" height="822" alt="Image" src="https://github.com/user-attachments/assets/506033c4-dbcd-4491-a321-1109ec237e9a" />
---

# 🤖 Agent Responsibilities

## 1. Query Routing Agent

* Detects language (Hindi/English)
* Understands user intent
* Routes requests to appropriate agents

### Example Queries

* Wheat farming advice
* Tomato disease
* Weather forecast
* Mandi prices

---

## 🌱 2. Crop Agent

Provides crop-specific recommendations.

### Responsibilities

* Crop selection guidance
* Soil recommendations
* Fertilizer suggestions
* Irrigation practices
* Crop lifecycle information

### Dataset

```text
crop_data.json
```

---

## ☁️ 3. Weather Agent

Provides weather information using local datasets.

### Responsibilities

* Temperature prediction
* Rainfall analysis
* Humidity information
* Farming weather alerts

### Dataset

```text
weather_data.json
```

---

## 🦠 4. Disease Agent

Identifies plant diseases and recommends solutions.

### Responsibilities

* Disease detection
* Symptom matching
* Treatment recommendations
* Preventive measures

### Dataset

```text
disease_data.json
```

---

## 📈 5. Market Agent

Analyzes local mandi prices.

### Responsibilities

* Crop price lookup
* Price comparison
* Market trend insights
* Selling recommendations

### Dataset

```text
mandi_prices.csv
```

---

## 🎯 6. Recommendation Agent

Acts as the central decision-making intelligence.

### Responsibilities

* Aggregates outputs from all agents
* Generates explainable recommendations
* Produces final farmer-friendly responses

---

# 🔧 MCP Tools

The system utilizes local MCP tools for dataset access.

| Tool            | Purpose                       |
| --------------- | ----------------------------- |
| crop_tool.py    | Crop information retrieval    |
| weather_tool.py | Weather information retrieval |
| disease_tool.py | Disease diagnosis             |
| market_tool.py  | Market price analysis         |

---

# 📂 Datasets

The project uses completely offline datasets.

## Crop Dataset

```text
crop_data.json
```

Contains:

* Crop name
* Soil type
* Water requirement
* Fertilizer recommendation

---

## Weather Dataset

```text
weather_data.json
```

Contains:

* Temperature
* Humidity
* Rainfall
* Weather conditions

---

## Disease Dataset

```text
disease_data.json
```

Contains:

* Disease name
* Symptoms
* Treatment
* Prevention

---

## Market Dataset

```text
mandi_prices.csv
```

Contains:

* Crop name
* Mandi name
* Price
* Date

---

# 🖥️ User Interface Features

### Modern Farmer Dashboard

🌾 Attractive Agriculture-Themed UI

🎤 Voice Input Support

🌐 Hindi & English Query Support

📊 Weather Information Cards

💡 AI Recommendation Panel

📈 Market Price Display

🦠 Disease Advisory Section

---

# 🏗️ Technology Stack

### AI & Agents

* Google ADK Concepts
* Multi-Agent Architecture
* Agent Collaboration Framework

### Orchestration

* Antigravity Workflow Engine

### Tools

* MCP Server

### Frontend

* Streamlit

### Backend

* Python

### Data Storage

* JSON
* CSV

---

# 📁 Project Structure

```text
capstone_project/
│
├── agents/
│   ├── crop_agent.py
│   ├── weather_agent.py
│   ├── disease_agent.py
│   ├── market_agent.py
│   ├── routing_agent.py
│   └── recommendation_agent.py
│
├── datasets/
│   ├── crop_data.json
│   ├── weather_data.json
│   ├── disease_data.json
│   └── mandi_prices.csv
│
├── mcp_server/
│   ├── crop_tool.py
│   ├── weather_tool.py
│   ├── disease_tool.py
│   └── market_tool.py
│
├── frontend/
│
├── utils/
│
├── tests/
│
├── app.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone <repository-url>
cd capstone_project
```

## Install Dependencies

```bash
python -m pip install -r requirements.txt
```

---

# ▶️ Run Application

```bash
streamlit run app.py
```

After launching:

```text
http://localhost:8501
```

Open the URL in your browser.

---

# 💬 Example Queries

### English

```text
What fertilizer is best for wheat?
```

```text
Tell me today's weather.
```

```text
Tomato leaves have yellow spots.
```

```text
What is the mandi price of rice?
```

### Hindi

```text
गेहूं के लिए कौन सा उर्वरक अच्छा है?
```

```text
आज मौसम कैसा रहेगा?
```

```text
टमाटर के पौधे में बीमारी है।
```

```text
धान का मंडी भाव क्या है?
```

---

# 📊 Impact

### Farmers Can

✔ Get instant farming advice

✔ Receive weather guidance

✔ Detect crop diseases early

✔ Make informed selling decisions

✔ Access AI support without internet

---

# 🔒 Offline-First Design

Unlike cloud-dependent AI systems, BharatAI Farmer Assistant:

* Requires No Internet
* Requires No API Keys
* Requires No Paid Services
* Protects Farmer Privacy
* Works in Rural Environments

---

# 🔮 Future Enhancements

* Mobile Application
* Regional Language Support
* Advanced Disease Diagnosis
* Image-Based Disease Detection
* Real-Time Weather Integration
* Government Scheme Recommendations
* Smart Irrigation Suggestions

---

# 🏆 Innovation Highlights

✅ Fully Offline AI Assistant

✅ Multi-Agent Collaboration

✅ Explainable Recommendations

✅ Voice Enabled Interface

✅ Rural Accessibility Focus

✅ Privacy-Preserving Architecture

✅ Scalable Agent Design

---

# 👩‍💻 Author

**Garima Kushwaha**

AI Intensive Course – Agents Capstone Project

Building AI Solutions for Real-World Agricultural Challenges 🌾

---

## "Empowering Farmers Through Accessible AI Innovation"
