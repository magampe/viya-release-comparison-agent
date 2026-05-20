# 🚀 SAS Viya Migration Advisor

A powerful AI-powered migration advisor for SAS Viya products using Retrieval-Augmented Generation (RAG) technology. This tool helps organizations plan and execute migrations between different versions of SAS Information Catalog, Visual Analytics, and Visual Investigator.

## ✨ Features

- **🤖 AI-Powered Analysis**: Uses Ollama + ChromaDB for intelligent migration guidance
- **💬 Interactive Chat**: Natural language conversations about migrations and features
- **📊 Detailed Migration Reports**: Comprehensive analysis of changes, breaking changes, and migration steps
- **🎨 Modern UI**: Professional SAS Viya-styled interface with side-by-side layout
- **📱 Responsive Design**: Works on desktop, tablet, and mobile devices
- **⚡ Real-time RAG**: Retrieves relevant information from comprehensive release database

## 🛠️ Prerequisites

Before installing, make sure you have:

1. **Python 3.8+** installed
2. **Ollama** installed and running ([https://ollama.ai](https://ollama.ai))
3. **Git** (to clone the repository)

### Installing Ollama

**macOS/Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**Windows:**
Download from [https://ollama.ai](https://ollama.ai)

**Start Ollama service:**
```bash
ollama serve
```

## 🚀 Quick Setup

### Option 1: Automated Setup (Recommended)

1. **Clone or Download** the project files
2. **Run the setup script:**
   ```bash
   python setup.py
   ```
   
   This will:
   - Check Python version
   - Verify Ollama installation
   - Install Python dependencies
   - Pull the required AI model (llama3.1:8b)
   - Create sample data
   - Provide next steps

3. **Start the server:**
   ```bash
   python api_server.py
   ```

4. **Open your browser:** http://localhost:8001

### Option 2: Manual Setup

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Pull the AI model:**
   ```bash
   ollama pull llama3.1:8b
   ```

3. **Start the server:**
   ```bash
   python api_server.py
   ```

4. **Open your browser:** http://localhost:8001

## 📁 Project Structure

```
├── api_server.py              # Main FastAPI server with HTML frontend
├── migration_advisor.py       # RAG implementation using ChromaDB + Ollama
├── complete_release_data.json # Comprehensive SAS Viya release database
├── requirements.txt           # Python dependencies
├── setup.py                  # Automated setup script
└── README.md                 # This file
```

## 💻 Usage

### Migration Analysis

1. **Select a Product**: Information Catalog, Visual Analytics, or Visual Investigator
2. **Choose Versions**: Pick your current version and target version
3. **Analyze**: Click "Analyze Migration" for a comprehensive AI-powered report

The system will provide:
- **Executive Summary**: High-level migration overview
- **Key Changes**: Important new features and improvements
- **Breaking Changes**: Critical items requiring attention
- **Migration Steps**: Detailed step-by-step guidance
- **Effort Estimation**: Low/Medium/High complexity assessment
- **Risks & Considerations**: Potential issues and mitigation strategies

### Interactive Chat

Use the chat advisor (right sidebar) to:
- Ask about specific features: *"What's new in Visual Analytics 2024.03?"*
- Get migration guidance: *"Should I migrate from IC 2023.03 to 2024.03?"*
- Understand breaking changes: *"What are the API changes in Visual Investigator 2024.03?"*
- Plan upgrade paths: *"What's the best path from VA 2022.03 to 2025.03?"*

## 🔧 Configuration

### Changing the AI Model

Edit `migration_advisor.py` to use a different model:
```python
def __init__(self, model_name: str = "llama3.1:8b"):  # Change model here
```

Popular alternatives:
- `llama3.1:8b` (default, good balance)
- `llama3.2:3b` (faster, less capable)
- `llama3.1:70b` (more capable, requires more RAM)

### Adding Custom Release Data

Replace `complete_release_data.json` with your own data:
```json
{
  "ic": {
    "ltsReleases": [...],
    "stableReleases": [...]
  },
  "va": {
    "ltsReleases": [...],
    "stableReleases": [...]
  },
  "vi": {
    "ltsReleases": [...],
    "stableReleases": [...]
  }
}
```

### Server Configuration

In `api_server.py`, you can modify:
- **Port**: Change `port=8001` in `uvicorn.run()`
- **Host**: Change `host="0.0.0.0"` for external access
- **CORS**: Modify origins in `CORSMiddleware`

## 🔍 API Endpoints

The server provides these REST endpoints:

- `GET /` - Main web interface
- `GET /api/health` - System health check
- `POST /api/analyze-migration` - Analyze migration between versions
- `POST /api/chat` - Chat with the AI advisor
- `POST /api/ingest-data` - Upload custom release data

### Example API Usage

```bash
# Health check
curl http://localhost:8001/api/health

# Migration analysis
curl -X POST http://localhost:8001/api/analyze-migration \
  -H "Content-Type: application/json" \
  -d '{
    "product": "ic",
    "from_version": "2023.03",
    "to_version": "2024.03"
  }'

# Chat with advisor
curl -X POST http://localhost:8001/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What changed in Visual Analytics 2024.03?"}'
```

## 🚨 Troubleshooting

### Common Issues

**"Ollama not found"**
- Install Ollama from https://ollama.ai
- Make sure `ollama serve` is running

**"Cannot connect to API server"**
- Check if Python server is running: `python api_server.py`
- Verify port 8001 is not in use: `lsof -i :8001`

**"Migration Advisor not ready"**
- Check server logs for ChromaDB/Ollama connection issues
- Ensure the llama3.1:8b model is pulled: `ollama pull llama3.1:8b`

**Memory issues with AI model**
- Switch to a smaller model like `llama3.2:3b`
- Increase system RAM or use cloud deployment

### Port Conflicts

If port 8001 is in use:
```bash
# Find what's using the port
lsof -i :8001

# Kill the process (replace PID)
kill -9 <PID>

# Or change port in api_server.py
```

## 🌐 Deployment Options

### Local Development
- Default setup works great for local use
- Access via http://localhost:8001

### Network Access
Change `host="0.0.0.0"` in `api_server.py`, then access via:
- http://YOUR-IP-ADDRESS:8001

### Cloud Deployment

**Docker Example:**
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8001

CMD ["python", "api_server.py"]
```

**Production Considerations:**
- Use a process manager (systemd, PM2)
- Add reverse proxy (Nginx)
- Enable HTTPS
- Set up monitoring
- Configure log aggregation

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is intended for internal SAS use and migration planning. Please respect SAS intellectual property and licensing terms.

## 🆘 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review server logs for error messages
3. Ensure all prerequisites are installed correctly
4. Test with sample data first before using custom data

---

**🎯 Built with:** Python, FastAPI, ChromaDB, Ollama, HTML/CSS/JavaScript

**🚀 Perfect for:** SAS Viya administrators, migration planning teams, and anyone upgrading SAS environments.