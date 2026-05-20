"""
Setup script for SAS Migration Advisor
"""
import subprocess
import sys
import os
import json
from pathlib import Path

def run_command(command, description=""):
    """Run a shell command and handle errors"""
    print(f"🔧 {description}")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed")
        if result.stdout:
            print(f"   Output: {result.stdout.strip()}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        if e.stderr:
            print(f"   Error: {e.stderr.strip()}")
        return False

def check_ollama():
    """Check if Ollama is installed and running"""
    print("🔍 Checking Ollama installation...")
    
    # Check if ollama command exists
    if not run_command("ollama --version", "Checking Ollama version"):
        print("❌ Ollama not found. Please install Ollama first:")
        print("   Visit: https://ollama.ai/")
        print("   Or run: curl -fsSL https://ollama.ai/install.sh | sh")
        return False
    
    # Check if Ollama is running
    if not run_command("ollama list", "Checking Ollama service"):
        print("❌ Ollama service not running. Please start it:")
        print("   Run: ollama serve")
        return False
    
    return True

def install_python_deps():
    """Install Python dependencies"""
    print("📦 Installing Python dependencies...")
    return run_command("pip install -r requirements.txt", "Installing requirements")

def pull_ollama_model():
    """Pull the Ollama model"""
    model_name = "llama3.1:8b"
    print(f"🤖 Pulling Ollama model: {model_name}")
    return run_command(f"ollama pull {model_name}", f"Pulling {model_name} model")

def create_sample_data():
    """Create sample release data for testing"""
    print("📄 Creating sample release data...")
    
    sample_data = {
        "ic": {
            "ltsReleases": [
                {
                    "id": "2023.03",
                    "month": "May 2023",
                    "url": "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/p180kj9rxnht9jn1byz5rmjta0pg.htm",
                    "items": [
                        {
                            "cat": "new",
                            "title": "Asset Tags",
                            "body": "You can add tags to one or more assets included in your SAS Information Catalog instance. These tags can help you collaborate with other users in your organization and improve your data discovery process."
                        },
                        {
                            "cat": "enhancement",
                            "title": "Topic Summaries",
                            "body": "The database asset summary now includes information about the topic of the data contained in the database. This information identifies a topic, a parent topic, and the most important keywords associated with the data."
                        }
                    ]
                },
                {
                    "id": "2024.03",
                    "month": "May 2024",
                    "url": "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/p1e9hsc2bg5mb0n1wu675zqi88gn.htm",
                    "items": [
                        {
                            "cat": "new",
                            "title": "Glossary for SAS Information Catalog",
                            "body": "Glossary is a component that enables you to manage business terms and associate them with SAS Information Catalog assets. It supports a collaborative approach to managing this information."
                        },
                        {
                            "cat": "breaking",
                            "title": "API Changes",
                            "body": "Some REST API endpoints have been deprecated. Update your integrations to use the new endpoints."
                        }
                    ]
                }
            ],
            "stableReleases": [
                {
                    "id": "2024.12",
                    "month": "December 2024",
                    "url": "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/n1plbrsgcgi89on1scgme6wduq1v.htm",
                    "items": [
                        {
                            "cat": "enhancement",
                            "title": "UI Improvements",
                            "body": "Enhanced user interface with improved navigation and accessibility features."
                        }
                    ]
                }
            ]
        },
        "va": {
            "ltsReleases": [
                {
                    "id": "2024.03",
                    "month": "May 2024",
                    "url": "https://go.documentation.sas.com/doc/en/vacdc/v_037/vawn/p0dn87a0j1jrzin1uk2j08j0b7k8.htm",
                    "items": [
                        {
                            "cat": "new",
                            "title": "Advanced Analytics Objects",
                            "body": "Machine learning models are now available as drag-and-drop objects in the report designer, making advanced analytics more accessible."
                        }
                    ]
                }
            ],
            "stableReleases": []
        }
    }
    
    with open("sample_release_data.json", "w") as f:
        json.dump(sample_data, f, indent=2)
    
    print("✅ Sample data created: sample_release_data.json")
    return True

def main():
    """Main setup process"""
    print("🚀 SAS Migration Advisor Setup")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required")
        return False
    
    print(f"✅ Python {sys.version} detected")
    
    # Step 1: Check Ollama
    if not check_ollama():
        print("\n⚠️  Setup incomplete. Please install and start Ollama first.")
        return False
    
    # Step 2: Install Python dependencies
    if not install_python_deps():
        print("\n⚠️  Failed to install Python dependencies.")
        return False
    
    # Step 3: Pull Ollama model
    if not pull_ollama_model():
        print("\n⚠️  Failed to pull Ollama model. You can try again later.")
    
    # Step 4: Create sample data
    create_sample_data()
    
    print("\n🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Start the server: python api_server.py")
    print("2. Open browser: http://localhost:8001")
    print("3. Test migration analysis with sample data")
    print("\nTo use your own data:")
    print("1. Create a JSON file with your release data")
    print("2. Use the /api/ingest-data endpoint to upload it")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)