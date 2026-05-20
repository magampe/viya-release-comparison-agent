#!/usr/bin/env python3
"""
Script to create a distribution-ready package of the SAS Viya Migration Advisor
"""
import shutil
import os
import zipfile
from pathlib import Path
from datetime import datetime

def create_distribution():
    """Create a clean distribution package"""
    
    # Essential files for distribution
    essential_files = [
        'api_server.py',
        'migration_advisor.py', 
        'complete_release_data.json',
        'requirements.txt',
        'setup.py',
        'README.md'
    ]
    
    # Create distribution directory
    dist_name = f"SAS_Viya_Migration_Advisor_{datetime.now().strftime('%Y%m%d')}"
    dist_dir = Path(dist_name)
    
    # Clean up existing directory
    if dist_dir.exists():
        shutil.rmtree(dist_dir)
    
    dist_dir.mkdir()
    
    print(f"📦 Creating distribution package: {dist_name}")
    
    # Copy essential files
    copied_files = []
    missing_files = []
    
    for file in essential_files:
        if Path(file).exists():
            shutil.copy2(file, dist_dir / file)
            copied_files.append(file)
            print(f"✅ Copied: {file}")
        else:
            missing_files.append(file)
            print(f"❌ Missing: {file}")
    
    # Create a quick start guide
    quick_start = """# 🚀 Quick Start Guide

## Prerequisites
- Python 3.8+ installed
- Ollama installed and running (https://ollama.ai)

## Setup Steps
1. Run setup: `python setup.py`
2. Start server: `python api_server.py`
3. Open browser: http://localhost:8001

## Troubleshooting
- Ensure Ollama is running: `ollama serve`
- Check Python version: `python --version`
- Install dependencies manually if needed: `pip install -r requirements.txt`

For complete documentation, see README.md
"""
    
    with open(dist_dir / "QUICK_START.md", "w") as f:
        f.write(quick_start)
    
    print(f"✅ Created: QUICK_START.md")
    
    # Create zip archive
    zip_name = f"{dist_name}.zip"
    with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for file_path in dist_dir.rglob('*'):
            if file_path.is_file():
                arcname = file_path.relative_to(dist_dir.parent)
                zipf.write(file_path, arcname)
    
    print(f"📦 Created zip archive: {zip_name}")
    
    # Summary
    print(f"\n📋 Distribution Summary:")
    print(f"   Package: {dist_name}")
    print(f"   Archive: {zip_name}")
    print(f"   Files: {len(copied_files)}")
    
    if missing_files:
        print(f"   ⚠️  Missing files: {', '.join(missing_files)}")
    
    print(f"\n🚀 Ready to share!")
    print(f"   Send the {zip_name} file to others")
    print(f"   They can extract and run: python setup.py")
    
    return zip_name

if __name__ == "__main__":
    create_distribution()