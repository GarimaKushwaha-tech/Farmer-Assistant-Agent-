import streamlit as st
import streamlit.components.v1 as components
import urllib.parse

def render_voice_input_button(lang="en"):
    """Renders a custom HTML/JS iframe component that triggers browser-native offline Speech Recognition for Hindi and English."""
    
    # Translations
    btn_text = "🎙️ Speak Query" if lang == "en" else "🎙️ बोलकर पूछें"
    listening_text = "Listening... Speak now!" if lang == "en" else "सुन रहा हूँ... अब बोलें!"
    lang_code = "en-US" if lang == "en" else "hi-IN"
    
    html_code = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            .voice-btn {{
                background-color: #2E7D32;
                color: white;
                border: none;
                padding: 12px 24px;
                font-size: 16px;
                font-weight: bold;
                border-radius: 30px;
                cursor: pointer;
                display: flex;
                align-items: center;
                gap: 8px;
                transition: all 0.3s ease;
                box-shadow: 0 4px 15px rgba(46, 125, 50, 0.4);
                font-family: system-ui, -apple-system, sans-serif;
            }}
            .voice-btn:hover {{
                background-color: #388E3C;
                transform: translateY(-2px);
                box-shadow: 0 6px 20px rgba(56, 142, 60, 0.6);
            }}
            .voice-btn:active {{
                transform: translateY(1px);
            }}
            .listening {{
                background-color: #D32F2F !important;
                box-shadow: 0 0 0 0 rgba(211, 47, 47, 0.7);
                animation: pulse 1.5s infinite;
            }}
            @keyframes pulse {{
                0% {{
                    box-shadow: 0 0 0 0 rgba(211, 47, 47, 0.7);
                }}
                70% {{
                    box-shadow: 0 0 0 10px rgba(211, 47, 47, 0);
                }}
                100% {{
                    box-shadow: 0 0 0 0 rgba(211, 47, 47, 0);
                }}
            }}
            #status {{
                margin-top: 8px;
                font-size: 14px;
                color: #B0BEC5;
                font-family: system-ui, -apple-system, sans-serif;
                font-weight: 500;
            }}
        </style>
    </head>
    <body>
        <button id="mic-btn" class="voice-btn" onclick="startRecognition()">
            <span id="btn-icon">🎙️</span>
            <span id="btn-text">{btn_text}</span>
        </button>
        <div id="status"></div>

        <script>
            function startRecognition() {{
                const micBtn = document.getElementById('mic-btn');
                const btnIcon = document.getElementById('btn-icon');
                const btnText = document.getElementById('btn-text');
                const statusDiv = document.getElementById('status');
                
                const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
                
                if (!SpeechRecognition) {{
                    statusDiv.innerHTML = "❌ Browser Speech Recognition not supported. Please use Chrome/Edge.";
                    return;
                }}
                
                const recognition = new SpeechRecognition();
                recognition.lang = "{lang_code}";
                recognition.interimResults = false;
                recognition.maxAlternatives = 1;
                
                recognition.onstart = function() {{
                    micBtn.classList.add('listening');
                    btnIcon.innerHTML = "🛑";
                    btnText.innerHTML = "{listening_text}";
                    statusDiv.innerHTML = "🎙️ Microhpone active...";
                }};
                
                recognition.onspeechend = function() {{
                    recognition.stop();
                }};
                
                recognition.onresult = function(event) {{
                    const transcript = event.results[0][0].transcript;
                    statusDiv.innerHTML = "✅ Transcribed: '" + transcript + "'";
                    
                    // Inject parameters into the parent frame URL query search string
                    setTimeout(() => {{
                        try {{
                            // Update url on parent stream-lit app page to trigger rerun with voice parameter
                            const parentUrl = new URL(window.parent.location.href);
                            parentUrl.searchParams.set("voice_query", transcript);
                            window.parent.location.href = parentUrl.toString();
                        }} catch (e) {{
                            console.error("URL write blocked: ", e);
                            statusDiv.innerHTML = "⚠️ Result: " + transcript + " (Copy to input box manually if page doesn't reload)";
                        }}
                    }}, 800);
                }};
                
                recognition.onerror = function(event) {{
                    micBtn.classList.remove('listening');
                    btnIcon.innerHTML = "🎙️";
                    btnText.innerHTML = "{btn_text}";
                    statusDiv.innerHTML = "❌ Error occurred: " + event.error;
                }};
                
                recognition.onend = function() {{
                    micBtn.classList.remove('listening');
                    btnIcon.innerHTML = "🎙️";
                    btnText.innerHTML = "{btn_text}";
                }};
                
                recognition.start();
            }}
        </script>
    </body>
    </html>
    """
    
    # We render this inside a small component frame of height 100
    components.html(html_code, height=100)
