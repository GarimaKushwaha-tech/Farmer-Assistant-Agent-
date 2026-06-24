# Deployment Architecture & Guide - Farmer Assistant Agent

This document explains the offline-ready, cloud-deployable architecture of the **Farmer Assistant Agent** and outlines instructions for local and cloud environments.

---

## 1. Architecture Design

The architecture is built to run 100% offline, meaning the backend server handles all routing, diagnostics, data aggregations, and reasoning through local file read operations. The UI executes Speech Recognition using browser-native capabilities, avoiding cloud APIs completely.

```mermaid
graph TD
    subgraph Client-Side (Browser)
        BrowserUI[Streamlit UI Screen] -->|Records Audio| Mic[Browser Web Audio API]
        Mic -->|Local Transcription| STT[webkitSpeechRecognition]
        STT -->|Inject Query String| BrowserUI
    end
    
    subgraph Host-Side (Docker Container / Local Server)
        BrowserUI -->|HTTP requests| STApp[Streamlit Backend]
        STApp -->|Input check & sanitization| AntiWorkflow[Antigravity Workflow Orchestrator]
        
        subgraph ADK Multi-Agent System
            AntiWorkflow -->|Routing| Router[Query Routing Agent]
            AntiWorkflow -->|Parallel Thread execution| Crop[Crop Agent]
            AntiWorkflow -->|Parallel Thread execution| Weather[Weather Agent]
            AntiWorkflow -->|Parallel Thread execution| Disease[Disease Agent]
            AntiWorkflow -->|Parallel Thread execution| Market[Market Agent]
        end
        
        subgraph MCP Local Protocol
            Crop -->|Tool call| MCP[Local MCP Server]
            Weather -->|Tool call| MCP
            Disease -->|Tool call| MCP
            Market -->|Tool call| MCP
            
            MCP -->|Query JSON / read CSV| DB[(Local Datasets: JSON, CSV)]
        end
        
        Crop -.->|Results| Rec[Recommendation Agent]
        Weather -.->|Results| Rec
        Disease -.->|Results| Rec
        Market -.->|Results| Rec
        
        Rec -->|Formulate output| AntiWorkflow
        AntiWorkflow -->|Final response + timings trace| BrowserUI
    end
```

---

## 2. Local Setup & Deployment

### Prerequisites
- Python 3.10 or higher
- Git

### Step-by-Step Installation
1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/farmer-assistant-agent.git
   cd farmer-assistant-agent
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch the application:**
   ```bash
   streamlit run app.py
   ```
   Open your browser to [http://localhost:8501](http://localhost:8501).

---

## 3. Docker Deployment (Recommended)

To guarantee that all datasets and configurations are bundled together, use Docker.

1. **Build the image:**
   ```bash
   docker build -t farmer-assistant-agent .
   ```

2. **Run the container:**
   ```bash
   docker run -p 8501:8501 --name farmer_agent farmer-assistant-agent
   ```

3. **Or launch using Docker Compose:**
   ```bash
   docker compose up -d
   ```

---

## 4. Cloud Deployments

Since this system has zero external database dependencies or API key requirements, cloud deployment is straightforward and cost-efficient.

### A. Google Cloud Run (Recommended)
Google Cloud Run is ideal for containerized apps, scaling down to zero instances when not in use.

1. **Enable the container registry & Cloud Run APIs:**
   ```bash
   gcloud services enable artifactregistry.googleapis.com run.googleapis.com
   ```

2. **Configure docker credential helper:**
   ```bash
   gcloud auth configure-docker
   ```

3. **Build and push to Artifact Registry:**
   ```bash
   gcloud builds submit --tag gcr.io/your-project-id/farmer-assistant-agent
   ```

4. **Deploy to Cloud Run:**
   ```bash
   gcloud run deploy farmer-assistant-agent \
     --image gcr.io/your-project-id/farmer-assistant-agent \
     --platform managed \
     --region asia-south1 \
     --allow-unauthenticated
   ```

### B. Railway Deployment
1. Sign up on [Railway](https://railway.app).
2. Connect your GitHub repository.
3. Click "New Project" -> "Deploy from GitHub repo".
4. Railway will auto-detect the `Dockerfile` and launch the app. No environment variables are required!

### C. Render Deployment
1. Sign up on [Render](https://render.com).
2. Click "New" -> "Web Service".
3. Connect your repository.
4. Select Runtime as **Docker**.
5. Set build and start commands to default (handled by `Dockerfile`).
6. Click deploy.
