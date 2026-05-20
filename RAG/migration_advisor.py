"""
SAS Release Migration Advisor - RAG-powered migration analysis
"""
import json
import os
import logging
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
from pathlib import Path

import ollama
import chromadb
from chromadb.config import Settings
import pandas as pd
from sentence_transformers import SentenceTransformer

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class ReleaseChange:
    """Represents a single change in a release"""
    product: str
    version: str
    release_type: str
    category: str
    title: str
    description: str
    month: str
    url: Optional[str] = None

@dataclass
class MigrationSummary:
    """Migration analysis result"""
    from_version: str
    to_version: str
    product: str
    summary: str
    key_changes: List[str]
    breaking_changes: List[str]
    migration_steps: List[str]
    estimated_effort: str
    risks: List[str]

class MigrationAdvisor:
    """RAG-powered migration advisor using Ollama and ChromaDB"""
    
    def __init__(self, data_dir: str = "data", model_name: str = "llama3.1:8b"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)
        self.model_name = model_name
        
        # Initialize embedding model
        logger.info("Loading sentence transformer model...")
        self.embedder = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Initialize ChromaDB
        logger.info("Initializing ChromaDB...")
        self.chroma_client = chromadb.PersistentClient(
            path=str(self.data_dir / "chroma_db"),
            settings=Settings(anonymized_telemetry=False)
        )
        
        # Get or create collection
        self.collection = self.chroma_client.get_or_create_collection(
            name="sas_releases",
            metadata={"description": "SAS Viya release changes and documentation"}
        )
        
        # Initialize Ollama
        self.ollama_client = ollama.Client()
        self._ensure_model()
        
    def _ensure_model(self):
        """Ensure Ollama model is available"""
        try:
            models = self.ollama_client.list()
            model_names = [model['name'] for model in models['models']]
            
            if self.model_name not in model_names:
                logger.info(f"Pulling Ollama model: {self.model_name}")
                self.ollama_client.pull(self.model_name)
            else:
                logger.info(f"Ollama model {self.model_name} is ready")
                
        except Exception as e:
            logger.error(f"Error with Ollama setup: {e}")
            logger.info("Please ensure Ollama is installed and running: 'ollama serve'")
            raise
            
    def ingest_release_data(self, release_data_file: str):
        """Ingest release data from JSON file into vector database"""
        logger.info(f"Ingesting release data from {release_data_file}")
        
        with open(release_data_file, 'r') as f:
            data = json.load(f)
        
        changes = []
        
        # Process each product
        for product, product_data in data.items():
            logger.info(f"Processing {product} releases...")
            
            # Process LTS releases
            for release in product_data.get('ltsReleases', []):
                for item in release.get('items', []):
                    change = ReleaseChange(
                        product=product,
                        version=release.get('id') or release.get('version'),
                        release_type='lts',
                        category=item['cat'],
                        title=item['title'],
                        description=item.get('body') or item.get('desc', ''),
                        month=release['month'],
                        url=release.get('url')
                    )
                    changes.append(change)
            
            # Process Stable releases
            for release in product_data.get('stableReleases', []):
                for item in release.get('items', []):
                    change = ReleaseChange(
                        product=product,
                        version=release.get('id') or release.get('version'),
                        release_type='stable',
                        category=item['cat'],
                        title=item['title'],
                        description=item.get('body') or item.get('desc', ''),
                        month=release['month'],
                        url=release.get('url')
                    )
                    changes.append(change)
        
        # Clear existing data
        try:
            self.collection.delete()
            self.collection = self.chroma_client.create_collection(
                name="sas_releases",
                metadata={"description": "SAS Viya release changes and documentation"}
            )
        except:
            pass
        
        # Create embeddings and store
        logger.info(f"Creating embeddings for {len(changes)} changes...")
        
        documents = []
        metadatas = []
        ids = []
        
        for i, change in enumerate(changes):
            # Create rich document text for embedding
            doc_text = f"""
            Product: {change.product.upper()}
            Version: {change.version}
            Type: {change.release_type.upper()}
            Category: {change.category}
            Title: {change.title}
            Description: {change.description}
            Release Date: {change.month}
            """.strip()
            
            documents.append(doc_text)
            metadatas.append({
                'product': change.product,
                'version': change.version,
                'release_type': change.release_type,
                'category': change.category,
                'title': change.title,
                'description': change.description,
                'month': change.month,
                'url': change.url or ''
            })
            ids.append(f"{change.product}_{change.version}_{i}")
        
        # Add to ChromaDB in batches
        batch_size = 100
        for i in range(0, len(documents), batch_size):
            batch_docs = documents[i:i+batch_size]
            batch_metas = metadatas[i:i+batch_size]
            batch_ids = ids[i:i+batch_size]
            
            self.collection.add(
                documents=batch_docs,
                metadatas=batch_metas,
                ids=batch_ids
            )
            
        logger.info(f"Successfully ingested {len(changes)} release changes")
        
    def analyze_migration(self, product: str, from_version: str, to_version: str) -> MigrationSummary:
        """Analyze migration between two versions using RAG"""
        logger.info(f"Analyzing migration: {product} {from_version} → {to_version}")
        
        # Query for relevant changes
        query_text = f"Migration from {from_version} to {to_version} for {product}"
        
        # Get relevant documents
        results = self.collection.query(
            query_texts=[query_text],
            where={"product": product},
            n_results=50,
            include=['documents', 'metadatas', 'distances']
        )
        
        if not results['documents'] or not results['documents'][0]:
            return MigrationSummary(
                from_version=from_version,
                to_version=to_version,
                product=product,
                summary="No migration data available for this version range.",
                key_changes=[],
                breaking_changes=[],
                migration_steps=[],
                estimated_effort="Unknown",
                risks=[]
            )
        
        # Filter results to version range
        relevant_changes = self._filter_version_range(
            results['metadatas'][0], 
            from_version, 
            to_version
        )
        
        if not relevant_changes:
            return MigrationSummary(
                from_version=from_version,
                to_version=to_version,
                product=product,
                summary=f"No changes found between {from_version} and {to_version}.",
                key_changes=[],
                breaking_changes=[],
                migration_steps=[],
                estimated_effort="Minimal",
                risks=[]
            )
        
        # Generate migration summary using LLM
        context = self._prepare_context(relevant_changes)
        summary = self._generate_migration_summary(product, from_version, to_version, context)
        
        return summary
    
    def _filter_version_range(self, metadatas: List[Dict], from_version: str, to_version: str) -> List[Dict]:
        """Filter changes to those between version range"""
        relevant = []
        
        for meta in metadatas:
            version = meta['version']
            # Simple version comparison - could be enhanced
            if self._is_version_in_range(version, from_version, to_version):
                relevant.append(meta)
        
        return relevant
    
    def _is_version_in_range(self, version: str, from_version: str, to_version: str) -> bool:
        """Simple version range check - enhance for production"""
        try:
            # Extract numeric parts for comparison
            def version_key(v):
                parts = v.replace('LTS ', '').split('.')
                return tuple(int(p) for p in parts if p.isdigit())
            
            v_key = version_key(version)
            from_key = version_key(from_version)
            to_key = version_key(to_version)
            
            return from_key < v_key <= to_key
        except:
            return True  # Include if unsure
    
    def _prepare_context(self, changes: List[Dict]) -> str:
        """Prepare context string from relevant changes"""
        context_parts = []
        
        # Group by category
        by_category = {}
        for change in changes:
            cat = change['category']
            if cat not in by_category:
                by_category[cat] = []
            by_category[cat].append(change)
        
        for category, items in by_category.items():
            context_parts.append(f"\n## {category.upper()} CHANGES:")
            for item in items:
                context_parts.append(f"- {item['title']}: {item['description']}")
        
        return '\n'.join(context_parts)
    
    def _generate_migration_summary(self, product: str, from_version: str, to_version: str, context: str) -> MigrationSummary:
        """Generate migration summary using Ollama LLM"""
        
        prompt = f"""
You are a SAS Viya migration expert. Analyze the following release changes and provide a comprehensive migration summary.

PRODUCT: {product}
MIGRATION: {from_version} → {to_version}

RELEASE CHANGES:
{context}

Please provide a structured analysis with:

1. EXECUTIVE SUMMARY (2-3 sentences overview)
2. KEY CHANGES (bullet points of most important changes)
3. BREAKING CHANGES (changes that require action)
4. MIGRATION STEPS (recommended sequence of actions)
5. ESTIMATED EFFORT (Low/Medium/High with brief reasoning)
6. RISKS & CONSIDERATIONS (potential issues to watch for)

Format as clear sections with bullet points where appropriate.
"""

        try:
            response = self.ollama_client.generate(
                model=self.model_name,
                prompt=prompt,
                options={
                    'temperature': 0.3,
                    'top_p': 0.9,
                    'num_ctx': 4096
                }
            )
            
            # Parse the response (simple extraction - could be enhanced)
            content = response['response']
            
            # Extract sections (basic parsing)
            summary = self._extract_section(content, "EXECUTIVE SUMMARY", "KEY CHANGES")
            key_changes = self._extract_list_section(content, "KEY CHANGES", "BREAKING CHANGES")
            breaking_changes = self._extract_list_section(content, "BREAKING CHANGES", "MIGRATION STEPS")
            migration_steps = self._extract_list_section(content, "MIGRATION STEPS", "ESTIMATED EFFORT")
            effort = self._extract_section(content, "ESTIMATED EFFORT", "RISKS")
            risks = self._extract_list_section(content, "RISKS", None)
            
            return MigrationSummary(
                from_version=from_version,
                to_version=to_version,
                product=product,
                summary=summary or content[:500] + "...",
                key_changes=key_changes,
                breaking_changes=breaking_changes,
                migration_steps=migration_steps,
                estimated_effort=effort or "Medium",
                risks=risks
            )
            
        except Exception as e:
            logger.error(f"Error generating summary: {e}")
            return MigrationSummary(
                from_version=from_version,
                to_version=to_version,
                product=product,
                summary=f"Migration analysis from {from_version} to {to_version}",
                key_changes=["Analysis generation failed"],
                breaking_changes=[],
                migration_steps=["Please review release notes manually"],
                estimated_effort="Unknown",
                risks=["Unable to analyze risks automatically"]
            )
    
    def _extract_section(self, content: str, start_marker: str, end_marker: str = None) -> str:
        """Extract section content between markers"""
        start_idx = content.find(start_marker)
        if start_idx == -1:
            return ""
        
        start_idx += len(start_marker)
        
        if end_marker:
            end_idx = content.find(end_marker, start_idx)
            if end_idx != -1:
                return content[start_idx:end_idx].strip()
        
        return content[start_idx:].strip()
    
    def _extract_list_section(self, content: str, start_marker: str, end_marker: str = None) -> List[str]:
        """Extract bullet point list from section"""
        section = self._extract_section(content, start_marker, end_marker)
        
        # Extract bullet points
        lines = section.split('\n')
        items = []
        
        for line in lines:
            line = line.strip()
            if line.startswith('-') or line.startswith('•') or line.startswith('*'):
                items.append(line[1:].strip())
            elif line and len(items) > 0:  # Continue previous item
                items[-1] += " " + line
        
        return items

def main():
    """Test the migration advisor"""
    advisor = MigrationAdvisor()
    
    # Test with sample data file (you'll need to create this)
    sample_data = {
        "ic": {
            "ltsReleases": [
                {
                    "id": "2023.03",
                    "month": "May 2023",
                    "items": [
                        {
                            "cat": "new",
                            "title": "Asset Tags",
                            "body": "You can add tags to assets for better organization."
                        }
                    ]
                }
            ],
            "stableReleases": []
        }
    }
    
    # Save sample data
    with open("sample_data.json", "w") as f:
        json.dump(sample_data, f)
    
    # Ingest data
    advisor.ingest_release_data("sample_data.json")
    
    # Test migration analysis
    result = advisor.analyze_migration("ic", "2022.1", "2023.03")
    print(f"Migration Summary: {result.summary}")

if __name__ == "__main__":
    main()