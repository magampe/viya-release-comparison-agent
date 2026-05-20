"""
FastAPI server for SAS Migration Advisor
"""
import json
import logging
from typing import Optional, Dict, Any
from pathlib import Path

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from migration_advisor import MigrationAdvisor, MigrationSummary

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="SAS Migration Advisor API",
    description="RAG-powered migration analysis for SAS Viya releases",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global migration advisor instance
advisor: Optional[MigrationAdvisor] = None

# Pydantic models
class MigrationRequest(BaseModel):
    product: str
    from_version: str
    to_version: str

class MigrationResponse(BaseModel):
    from_version: str
    to_version: str
    product: str
    summary: str
    key_changes: list[str]
    breaking_changes: list[str]
    migration_steps: list[str]
    estimated_effort: str
    risks: list[str]

class HealthResponse(BaseModel):
    status: str
    advisor_ready: bool
    ollama_model: str
    vector_db_items: Optional[int] = None

class ChatRequest(BaseModel):
    message: str
    
class ChatResponse(BaseModel):
    response: str
    context_used: bool

@app.on_event("startup")
async def startup_event():
    """Initialize the migration advisor on startup"""
    global advisor
    try:
        logger.info("Initializing Migration Advisor...")
        advisor = MigrationAdvisor()
        
        # Check if we have existing data
        data_file = Path("../SAS_Complete_Release_Data.js")  # Adjust path as needed
        if data_file.exists():
            logger.info("Loading existing release data...")
            # Convert JS to JSON format if needed
            # advisor.ingest_release_data(str(data_file))
        
        logger.info("✅ Migration Advisor ready")
        
    except Exception as e:
        logger.error(f"❌ Failed to initialize Migration Advisor: {e}")
        logger.info("Please ensure Ollama is running: 'ollama serve'")

@app.get("/", response_class=HTMLResponse)
async def root():
    """Serve the frontend interface"""
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>SAS Viya Migration Advisor</title>
        <style>
            *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
            body { font-family: 'Segoe UI', system-ui, sans-serif; background: #f4f6f9; color: #1a1a2e; min-height: 100vh; }

            header { 
                background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%); 
                color: #fff; 
                padding: 24px 32px; 
                display: flex; 
                align-items: center; 
                justify-content: space-between;
                flex-wrap: wrap;
                gap: 20px; 
            }
            header .logo { font-size: 2rem; font-weight: 700; letter-spacing: -0.5px; }
            header .subtitle { font-size: 0.85rem; opacity: 0.75; margin-top: 2px; }

            .controls-bar { 
                background: #fff; 
                border-bottom: 1px solid #e0e4ea; 
                padding: 18px 32px; 
                display: flex; 
                flex-wrap: wrap; 
                gap: 16px; 
                align-items: flex-end; 
            }

            .form-group { display: flex; flex-direction: column; gap: 6px; min-width: 200px; }
            .form-group label { font-size: 0.75rem; font-weight: 600; color: #6b7280; text-transform: uppercase; letter-spacing: 0.5px; }
            
            select, input { 
                padding: 7px 12px; 
                border: 1.5px solid #d1d5db; 
                border-radius: 6px; 
                font-size: 0.88rem; 
                color: #1f2937; 
                background: #fff; 
                appearance: none; 
                background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='12' viewBox='0 0 12 12'%3E%3Cpath fill='%236b7280' d='M6 8L1 3h10z'/%3E%3C/svg%3E"); 
                background-repeat: no-repeat; 
                background-position: right 10px center; 
                background-size: 12px; 
                padding-right: 32px; 
                cursor: pointer; 
            }
            select:focus, input:focus { outline: none; border-color: #6366f1; }

            button { 
                padding: 8px 22px; 
                background: #0f3460; 
                color: #fff; 
                border: none; 
                border-radius: 6px; 
                font-size: 0.88rem; 
                font-weight: 600; 
                cursor: pointer; 
                transition: background 0.15s; 
                align-self: flex-end; 
            }
            button:hover { background: #1a237e; }
            button:disabled { background: #9ca3af; cursor: not-allowed; }

            main { max-width: 1400px; margin: 32px auto; padding: 0 24px; }
            
            .main-content { 
                display: grid; 
                grid-template-columns: 1fr 400px; 
                gap: 24px; 
                align-items: start;
            }
            
            @media (max-width: 1200px) {
                .main-content { 
                    grid-template-columns: 1fr; 
                    gap: 32px;
                }
            }

            .container { 
                background: #fff; 
                border-radius: 12px; 
                border: 1px solid #e0e4ea; 
                padding: 24px; 
                margin-bottom: 24px; 
            }

            .result { 
                background: #fff; 
                border-radius: 12px; 
                border: 1px solid #e0e4ea; 
                margin-top: 20px; 
                overflow: hidden; 
            }

            .result-header { 
                padding: 16px 24px; 
                background: linear-gradient(90deg, #003366 0%, #1565c0 100%); 
                color: #fff; 
                display: flex; 
                align-items: center; 
                justify-content: space-between; 
                flex-wrap: wrap; 
                gap: 8px; 
            }
            .result-header .title { font-size: 1.1rem; font-weight: 700; }
            .result-header .meta { font-size: 0.8rem; opacity: 0.8; }

            .result-content { padding: 24px; }
            .loading { text-align: center; color: #666; padding: 40px; }
            .error { background: #fff1f2; border-color: #fecaca; color: #991b1b; }

            .section { 
                margin: 20px 0; 
                padding: 16px 0;
                border-bottom: 1px solid #f3f4f6;
            }
            .section:last-child { border-bottom: none; }
            .section h3 { 
                color: #1f2937; 
                margin-bottom: 12px; 
                font-size: 1rem; 
                font-weight: 700; 
                text-transform: uppercase; 
                letter-spacing: 0.5px; 
                color: #374151;
            }
            .section ul { margin: 8px 0 0 20px; }
            .section li { margin: 6px 0; line-height: 1.5; }

            .effort { 
                padding: 12px 16px; 
                background: #f8fafc; 
                border-radius: 8px; 
                margin: 10px 0; 
                font-weight: 600;
            }
            .effort-high { background: #fee2e2; color: #991b1b; }
            .effort-medium { background: #fef3c7; color: #92400e; }
            .effort-low { background: #d1fae5; color: #065f46; }

            .summary-content { line-height: 1.6; margin: 10px 0; color: #374151; }
            .breaking-changes li { color: #dc2626; font-weight: 500; }
            .migration-steps { counter-reset: step; }
            .migration-steps li { 
                margin: 12px 0; 
                padding: 8px 12px; 
                background: #f8fafc; 
                border-radius: 6px; 
                border-left: 3px solid #6366f1;
            }
            .risks li { color: #d97706; font-weight: 500; }

            .chat-section { 
                background: #fff; 
                border-radius: 12px; 
                border: 1px solid #e0e4ea; 
                overflow: hidden;
                height: fit-content;
                position: sticky;
                top: 32px;
            }
            .chat-header {
                background: linear-gradient(90deg, #1b5e20 0%, #2e7d32 100%);
                color: #fff;
                padding: 16px 24px;
                font-weight: 600;
            }
            .chat-container { 
                max-height: 400px; 
                overflow-y: auto; 
                padding: 20px; 
                background: #f8fafc;
            }
            .chat-message { margin-bottom: 16px; }
            .chat-message.user { text-align: right; }
            .chat-message.assistant { text-align: left; }
            .message-bubble { 
                display: inline-block; 
                padding: 12px 16px; 
                border-radius: 18px; 
                max-width: 75%; 
                word-wrap: break-word; 
                line-height: 1.4;
            }
            .message-bubble.user { 
                background: linear-gradient(135deg, #0f3460 0%, #1565c0 100%); 
                color: white; 
            }
            .message-bubble.assistant { 
                background: white; 
                border: 1px solid #e0e4ea; 
                color: #374151; 
                box-shadow: 0 1px 3px rgba(0,0,0,0.1);
            }
            .chat-input-container { 
                padding: 16px 24px; 
                background: #fff;
                border-top: 1px solid #e0e4ea;
                display: flex; 
                gap: 12px; 
            }
            .chat-input { 
                flex: 1; 
                padding: 10px 16px; 
                border: 1px solid #d1d5db; 
                border-radius: 20px; 
                font-size: 14px; 
            }
            .chat-send-btn { 
                padding: 10px 20px; 
                background: #2e7d32; 
                color: white; 
                border: none; 
                border-radius: 20px; 
                cursor: pointer; 
                font-weight: 600;
            }
            .chat-send-btn:hover { background: #1b5e20; }
            .chat-send-btn:disabled { background: #9ca3af; cursor: not-allowed; }
            .typing-indicator { font-style: italic; color: #6b7280; }

            footer { 
                background: #fff; 
                border-top: 1px solid #e0e4ea; 
                padding: 20px 32px; 
                text-align: center; 
                color: #6b7280; 
                font-size: 0.85rem; 
                margin-top: 40px; 
            }
        </style>
    </head>
    <body>
        <header>
            <div>
                <div class="logo">SAS Viya Migration Advisor</div>
                <div class="subtitle">AI-powered migration analysis using RAG and Ollama</div>
            </div>
        </header>

        <div class="controls-bar">
            <form onsubmit="analyzeMigration(event)" style="display: contents;">
                <div class="form-group">
                    <label for="product">Product</label>
                    <select id="product" required>
                        <option value="">Select a product...</option>
                        <option value="ic">Information Catalog</option>
                        <option value="va">Visual Analytics</option>
                        <option value="vi">Visual Investigator</option>
                    </select>
                </div>
                
                <div class="form-group">
                    <label for="from_version">From Version</label>
                    <select id="from_version" required>
                        <option value="">Select from version...</option>
                        <option value="2020.1">2020.1</option>
                        <option value="2020.1.1">2020.1.1</option>
                        <option value="2020.1.2">2020.1.2</option>
                        <option value="2020.1.3">2020.1.3</option>
                        <option value="2020.1.4">2020.1.4</option>
                        <option value="2020.1.5">2020.1.5</option>
                        <option value="2021.1">2021.1</option>
                        <option value="2021.1.1">2021.1.1</option>
                        <option value="2021.1.2">2021.1.2</option>
                        <option value="2021.1.3">2021.1.3</option>
                        <option value="2021.1.4">2021.1.4</option>
                        <option value="2021.1.5">2021.1.5</option>
                        <option value="2021.1.6">2021.1.6</option>
                        <option value="2021.2.1">2021.2.1</option>
                        <option value="2021.2.2">2021.2.2</option>
                        <option value="2021.2.3">2021.2.3</option>
                        <option value="2021.2.4">2021.2.4</option>
                        <option value="2021.2.5">2021.2.5</option>
                        <option value="2021.2.6">2021.2.6</option>
                        <option value="2022.01">2022.01</option>
                        <option value="2022.02">2022.02</option>
                        <option value="2022.03">2022.03</option>
                        <option value="2022.04">2022.04</option>
                        <option value="2022.05">2022.05</option>
                        <option value="2022.06">2022.06</option>
                        <option value="2022.07">2022.07</option>
                        <option value="2022.08">2022.08</option>
                        <option value="2022.09">2022.09</option>
                        <option value="2022.10">2022.10</option>
                        <option value="2022.11">2022.11</option>
                        <option value="2022.12">2022.12</option>
                        <option value="2023.01">2023.01</option>
                        <option value="2023.02">2023.02</option>
                        <option value="2023.03" selected>2023.03</option>
                        <option value="2023.04">2023.04</option>
                        <option value="2023.05">2023.05</option>
                        <option value="2023.06">2023.06</option>
                        <option value="2023.07">2023.07</option>
                        <option value="2023.08">2023.08</option>
                        <option value="2023.09">2023.09</option>
                        <option value="2023.10">2023.10</option>
                        <option value="2023.11">2023.11</option>
                        <option value="2023.12">2023.12</option>
                        <option value="2024.01">2024.01</option>
                        <option value="2024.02">2024.02</option>
                        <option value="2024.03">2024.03</option>
                        <option value="2024.04">2024.04</option>
                        <option value="2024.05">2024.05</option>
                        <option value="2024.06">2024.06</option>
                        <option value="2024.07">2024.07</option>
                        <option value="2024.08">2024.08</option>
                        <option value="2024.09">2024.09</option>
                        <option value="2024.10">2024.10</option>
                        <option value="2024.11">2024.11</option>
                        <option value="2024.12">2024.12</option>
                        <option value="2025.01">2025.01</option>
                        <option value="2025.02">2025.02</option>
                        <option value="2025.03">2025.03</option>
                    </select>
                </div>
                
                <div class="form-group">
                    <label for="to_version">To Version</label>
                    <select id="to_version" required>
                        <option value="">Select to version...</option>
                        <option value="2020.1">2020.1</option>
                        <option value="2020.1.1">2020.1.1</option>
                        <option value="2020.1.2">2020.1.2</option>
                        <option value="2020.1.3">2020.1.3</option>
                        <option value="2020.1.4">2020.1.4</option>
                        <option value="2020.1.5">2020.1.5</option>
                        <option value="2021.1">2021.1</option>
                        <option value="2021.1.1">2021.1.1</option>
                        <option value="2021.1.2">2021.1.2</option>
                        <option value="2021.1.3">2021.1.3</option>
                        <option value="2021.1.4">2021.1.4</option>
                        <option value="2021.1.5">2021.1.5</option>
                        <option value="2021.1.6">2021.1.6</option>
                        <option value="2021.2.1">2021.2.1</option>
                        <option value="2021.2.2">2021.2.2</option>
                        <option value="2021.2.3">2021.2.3</option>
                        <option value="2021.2.4">2021.2.4</option>
                        <option value="2021.2.5">2021.2.5</option>
                        <option value="2021.2.6">2021.2.6</option>
                        <option value="2022.01">2022.01</option>
                        <option value="2022.02">2022.02</option>
                        <option value="2022.03">2022.03</option>
                        <option value="2022.04">2022.04</option>
                        <option value="2022.05">2022.05</option>
                        <option value="2022.06">2022.06</option>
                        <option value="2022.07">2022.07</option>
                        <option value="2022.08">2022.08</option>
                        <option value="2022.09">2022.09</option>
                        <option value="2022.10">2022.10</option>
                        <option value="2022.11">2022.11</option>
                        <option value="2022.12">2022.12</option>
                        <option value="2023.01">2023.01</option>
                        <option value="2023.02">2023.02</option>
                        <option value="2023.03">2023.03</option>
                        <option value="2023.04">2023.04</option>
                        <option value="2023.05">2023.05</option>
                        <option value="2023.06">2023.06</option>
                        <option value="2023.07">2023.07</option>
                        <option value="2023.08">2023.08</option>
                        <option value="2023.09">2023.09</option>
                        <option value="2023.10">2023.10</option>
                        <option value="2023.11">2023.11</option>
                        <option value="2023.12">2023.12</option>
                        <option value="2024.01">2024.01</option>
                        <option value="2024.02">2024.02</option>
                        <option value="2024.03" selected>2024.03</option>
                        <option value="2024.04">2024.04</option>
                        <option value="2024.05">2024.05</option>
                        <option value="2024.06">2024.06</option>
                        <option value="2024.07">2024.07</option>
                        <option value="2024.08">2024.08</option>
                        <option value="2024.09">2024.09</option>
                        <option value="2024.10">2024.10</option>
                        <option value="2024.11">2024.11</option>
                        <option value="2024.12">2024.12</option>
                        <option value="2025.01">2025.01</option>
                        <option value="2025.02">2025.02</option>
                        <option value="2025.03">2025.03</option>
                    </select>
                </div>
                
                <button type="submit" id="analyzeBtn">Analyze Migration</button>
            </form>
        </div>

        <main>
            <div class="main-content">
                <div class="analysis-section">
                    <div id="result" style="display: none;"></div>
                    <div id="placeholder" class="container" style="text-align: center; padding: 60px 24px; color: #6b7280;">
                        <div style="font-size: 3rem; margin-bottom: 16px; opacity: 0.5;">📊</div>
                        <p style="font-size: 1rem; line-height: 1.6;">Select a product and version range to analyze migration changes.<br/>Your results will appear here alongside the chat advisor.</p>
                    </div>
                </div>
                
                <div class="chat-section">
                    <div class="chat-header">
                        Migration Advisor Chat
                    </div>
                    
                    <div id="chatContainer" class="chat-container">
                        <div class="chat-message assistant">
                            <div class="message-bubble assistant">
                                Hello! I'm your SAS Viya Migration Advisor. Ask me anything about migrations, version changes, or features. For example: "What's new in Visual Analytics 2024.03?" or "Should I migrate from IC 2023.03 to 2024.03?"
                            </div>
                        </div>
                    </div>
                    
                    <div class="chat-input-container">
                        <input type="text" id="chatInput" class="chat-input" placeholder="Ask about migrations, features, versions..." onkeypress="handleChatKeyPress(event)">
                        <button id="chatSendBtn" class="chat-send-btn" onclick="sendChatMessage()">Send</button>
                    </div>
                </div>
            </div>
        </main>
        
        <footer>
            Powered by Ollama + ChromaDB for intelligent SAS Viya migration guidance
        </footer>

        <script>
            async function analyzeMigration(event) {
                event.preventDefault();
                
                const product = document.getElementById('product').value;
                const fromVersion = document.getElementById('from_version').value;
                const toVersion = document.getElementById('to_version').value;
                
                const resultDiv = document.getElementById('result');
                const analyzeBtn = document.getElementById('analyzeBtn');
                
                // Show loading state
                resultDiv.style.display = 'block';
                document.getElementById('placeholder').style.display = 'none';
                resultDiv.className = 'result loading';
                resultDiv.innerHTML = '<p>Analyzing migration with AI... This may take a moment.</p>';
                analyzeBtn.disabled = true;
                
                try {
                    const response = await fetch('/api/analyze-migration', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({
                            product: product,
                            from_version: fromVersion,
                            to_version: toVersion
                        })
                    });
                    
                    if (!response.ok) {
                        throw new Error(`HTTP ${response.status}: ${response.statusText}`);
                    }
                    
                    const data = await response.json();
                    displayResult(data);
                    
                } catch (error) {
                    resultDiv.className = 'result error';
                    resultDiv.innerHTML = `<h3>Error</h3><p>${error.message}</p>
                        <p><small>Make sure the API server is running and Ollama is installed.</small></p>`;
                } finally {
                    analyzeBtn.disabled = false;
                }
            }
            
            function displayResult(data) {
                const resultDiv = document.getElementById('result');
                const effortClass = data.estimated_effort.toLowerCase().includes('high') ? 'effort-high' :
                                  data.estimated_effort.toLowerCase().includes('medium') ? 'effort-medium' : 'effort-low';
                
                // Clean up the content by removing asterisks and extra formatting
                const cleanText = (text) => {
                    return text.replace(/\*+/g, '').replace(/^\s*\*\s*/gm, '').trim();
                };
                
                const cleanList = (items) => {
                    return items.map(item => cleanText(item)).filter(item => item.length > 0);
                };
                
                resultDiv.className = 'result';
                resultDiv.innerHTML = `
                    <div class="result-header">
                        <div>
                            <div class="title">Migration Analysis</div>
                            <div class="meta">${data.product.toUpperCase()} ${data.from_version} → ${data.to_version}</div>
                        </div>
                    </div>
                    <div class="result-content">
                        <div class="section">
                            <h3>Executive Summary</h3>
                            <div class="summary-content">${cleanText(data.summary)}</div>
                        </div>
                    
                    ${cleanList(data.key_changes).length > 0 ? `
                    <div class="section">
                        <h3>Key Changes</h3>
                        <ul>
                            ${cleanList(data.key_changes).map(change => `<li>${change}</li>`).join('')}
                        </ul>
                    </div>
                    ` : ''}
                    
                    ${cleanList(data.breaking_changes).length > 0 ? `
                    <div class="section">
                        <h3>Breaking Changes</h3>
                        <ul class="breaking-changes">
                            ${cleanList(data.breaking_changes).map(change => `<li>${change}</li>`).join('')}
                        </ul>
                    </div>
                    ` : ''}
                    
                    ${cleanList(data.migration_steps).length > 0 ? `
                    <div class="section">
                        <h3>Migration Steps</h3>
                        <ol class="migration-steps">
                            ${cleanList(data.migration_steps).map(step => `<li>${step}</li>`).join('')}
                        </ol>
                    </div>
                    ` : ''}
                    
                    <div class="section">
                        <h3>Estimated Effort</h3>
                        <div class="effort ${effortClass}">${cleanText(data.estimated_effort)}</div>
                    </div>
                    
                        ${cleanList(data.risks).length > 0 ? `
                        <div class="section">
                            <h3>Risks & Considerations</h3>
                            <ul class="risks">
                                ${cleanList(data.risks).map(risk => `<li>${risk}</li>`).join('')}
                            </ul>
                        </div>
                        ` : ''}
                    </div>
                `;
            }
            
            // Check API health on page load
            fetch('/api/health')
                .then(response => response.json())
                .then(data => {
                    if (!data.advisor_ready) {
                        document.querySelector('.container').insertAdjacentHTML('afterbegin', 
                            '<div class="result error"><p>Migration Advisor not ready. Check server logs.</p></div>'
                        );
                    }
                })
                .catch(() => {
                    document.querySelector('.container').insertAdjacentHTML('afterbegin', 
                        '<div class="result error"><p>Cannot connect to API server.</p></div>'
                    );
                });
                
            // Chat functionality
            function handleChatKeyPress(event) {
                if (event.key === 'Enter') {
                    sendChatMessage();
                }
            }
            
            async function sendChatMessage() {
                const chatInput = document.getElementById('chatInput');
                const chatContainer = document.getElementById('chatContainer');
                const sendBtn = document.getElementById('chatSendBtn');
                
                const message = chatInput.value.trim();
                if (!message) return;
                
                // Add user message to chat
                addChatMessage(message, 'user');
                
                // Clear input and disable send button
                chatInput.value = '';
                sendBtn.disabled = true;
                sendBtn.textContent = 'Thinking...';
                
                // Show typing indicator
                const typingIndicator = addTypingIndicator();
                
                try {
                    const response = await fetch('/api/chat', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ message: message })
                    });
                    
                    // Remove typing indicator
                    typingIndicator.remove();
                    
                    if (response.ok) {
                        const data = await response.json();
                        addChatMessage(data.response, 'assistant');
                    } else {
                        addChatMessage('Sorry, I encountered an error processing your request. Please try again.', 'assistant');
                    }
                } catch (error) {
                    typingIndicator.remove();
                    addChatMessage('Sorry, I couldn\\'t connect to the server. Please check your connection and try again.', 'assistant');
                } finally {
                    sendBtn.disabled = false;
                    sendBtn.textContent = 'Send';
                    chatInput.focus();
                }
            }
            
            function addChatMessage(message, sender) {
                const chatContainer = document.getElementById('chatContainer');
                const messageDiv = document.createElement('div');
                messageDiv.className = `chat-message ${sender}`;
                
                const bubbleDiv = document.createElement('div');
                bubbleDiv.className = `message-bubble ${sender}`;
                bubbleDiv.textContent = message;
                
                messageDiv.appendChild(bubbleDiv);
                chatContainer.appendChild(messageDiv);
                
                // Scroll to bottom
                chatContainer.scrollTop = chatContainer.scrollHeight;
            }
            
            function addTypingIndicator() {
                const chatContainer = document.getElementById('chatContainer');
                const typingDiv = document.createElement('div');
                typingDiv.className = 'chat-message assistant';
                
                const bubbleDiv = document.createElement('div');
                bubbleDiv.className = 'message-bubble assistant typing-indicator';
                bubbleDiv.textContent = 'Thinking...';
                
                typingDiv.appendChild(bubbleDiv);
                chatContainer.appendChild(typingDiv);
                chatContainer.scrollTop = chatContainer.scrollHeight;
                
                return typingDiv;
            }
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

@app.get("/api/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    advisor_ready = advisor is not None
    
    vector_db_items = None
    if advisor_ready:
        try:
            # Get collection count
            vector_db_items = advisor.collection.count()
        except:
            vector_db_items = 0
    
    return HealthResponse(
        status="healthy" if advisor_ready else "initializing",
        advisor_ready=advisor_ready,
        ollama_model=advisor.model_name if advisor_ready else "unknown",
        vector_db_items=vector_db_items
    )

@app.post("/api/analyze-migration", response_model=MigrationResponse)
async def analyze_migration(request: MigrationRequest):
    """Analyze migration between two versions"""
    if not advisor:
        raise HTTPException(status_code=503, detail="Migration advisor not ready")
    
    try:
        result = advisor.analyze_migration(
            product=request.product,
            from_version=request.from_version,
            to_version=request.to_version
        )
        
        return MigrationResponse(
            from_version=result.from_version,
            to_version=result.to_version,
            product=result.product,
            summary=result.summary,
            key_changes=result.key_changes,
            breaking_changes=result.breaking_changes,
            migration_steps=result.migration_steps,
            estimated_effort=result.estimated_effort,
            risks=result.risks
        )
        
    except Exception as e:
        logger.error(f"Migration analysis error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/ingest-data")
async def ingest_data(file: UploadFile = File(...)):
    """Upload and ingest release data file"""
    if not advisor:
        raise HTTPException(status_code=503, detail="Migration advisor not ready")
    
    try:
        # Save uploaded file
        file_path = Path("temp_data.json")
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        # Ingest data
        advisor.ingest_release_data(str(file_path))
        
        # Clean up
        file_path.unlink()
        
        return {"message": "Data ingested successfully"}
        
    except Exception as e:
        logger.error(f"Data ingestion error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/chat", response_model=ChatResponse)
async def chat_with_advisor(request: ChatRequest):
    """Chat with the migration advisor using natural language"""
    if not advisor:
        raise HTTPException(status_code=503, detail="Migration advisor not ready")
    
    try:
        # Use RAG to find relevant context with enhanced search
        results = advisor.collection.query(
            query_texts=[request.message],
            n_results=15,  # Get more results for better context
            include=['documents', 'metadatas']
        )
        
        context_used = False
        context = ""
        
        if results['documents'] and results['documents'][0]:
            context_used = True
            # Prepare context from search results with full descriptions
            context_parts = []
            for i, doc in enumerate(results['documents'][0][:8]):  # Use top 8 results
                meta = results['metadatas'][0][i]
                # Include full description for better context
                context_parts.append(f"• {meta['product'].upper()} {meta['version']} - {meta['category'].upper()}: {meta['title']}\n  Description: {meta['description']}")
            context = "\n\n".join(context_parts)
        
        # Create chat prompt
        context_section = "Here's what I found in the SAS Viya release data:\n" + context if context else "I don't have specific release data for this question, but I can provide general guidance."
        
        chat_prompt = f"""You are a knowledgeable and friendly SAS Viya expert. Answer the user's question using the specific release information provided.

User Question: {request.message}

{context_section}

Guidelines:
- Use the specific information from the context when available - mention exact features, versions, and changes
- Be conversational and natural, like talking to a colleague
- If you see specific features or changes in the context, describe them clearly
- For migration questions, give practical advice based on what you see in the releases
- If the context has breaking changes, enhancements, or new features, mention them specifically
- Don't be overly formal or robotic
- No need for disclaimers - just give helpful, direct answers
- Keep it friendly but informative

Response:"""

        # Get response from Ollama
        response = advisor.ollama_client.generate(
            model=advisor.model_name,
            prompt=chat_prompt,
            options={
                'temperature': 0.7,
                'top_p': 0.9,
                'num_ctx': 4096
            }
        )
        
        return ChatResponse(
            response=response['response'].strip(),
            context_used=context_used
        )
        
    except Exception as e:
        logger.error(f"Chat error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)