const express = require('express');
const cors = require('cors');
const fs = require('fs');
const path = require('path');

const app = express();
const PORT = 3000;

// Middleware
app.use(cors());
app.use(express.json());
app.use(express.static('public'));

// In-memory database - replace with actual database in production
let releaseData = {};

// Load release data from JSON files
function loadReleaseData() {
  try {
    // Load data from the extracted complete data file
    const dataPath = path.join(__dirname, 'release-data.json');
    if (fs.existsSync(dataPath)) {
      releaseData = JSON.parse(fs.readFileSync(dataPath, 'utf8'));
      console.log('✅ Loaded release data from file');
    } else {
      console.log('📝 Using mock data - create release-data.json for full dataset');
      loadMockData();
    }
  } catch (error) {
    console.error('❌ Error loading release data:', error);
    loadMockData();
  }
}

function loadMockData() {
  releaseData = {
    ic: {
      ltsReleases: [
        {
          id: "2021.1", type: "lts", label: "LTS 2021.1", labelFull: "LTS 2021.1 (May 2021)", 
          month: "May 2021", url: "https://documentation.sas.com/...", 
          note: "Based on stable release 2020.1.4", 
          items: [
            { cat: "enhancement", title: "Locale for Discovery Agents", body: "Discovery agents can analyze columns with appropriate locale settings." },
            { cat: "new", title: "Privacy, Time, and Spatial Area for Assets", body: "Enhanced metadata attributes for data governance." }
          ]
        },
        {
          id: "2022.1", type: "lts", label: "LTS 2022.1", labelFull: "LTS 2022.1 (May 2022)", 
          month: "May 2022", url: "https://documentation.sas.com/...", 
          note: "Includes features from stable releases 2021.2.1 through 2021.2.6", 
          items: [
            { cat: "new", title: "Discovery Agent Rules", body: "Add rules to include or exclude assets from discovery crawling." },
            { cat: "enhancement", title: "Enhanced Catalog Home Page", body: "New asset metrics summary and collection filtering." }
          ]
        },
        {
          id: "2023.03", type: "lts", label: "LTS 2023.03", labelFull: "LTS 2023.03 (May 2023)", 
          month: "May 2023", url: "https://documentation.sas.com/...", 
          note: "Includes features from stable releases 2022.09 through 2023.02", 
          items: [
            { cat: "new", title: "Asset Tags", body: "Add tags to assets for better organization and collaboration." },
            { cat: "enhancement", title: "Topic Summaries", body: "Database asset summaries now include topic information and keywords." }
          ]
        },
        {
          id: "2024.03", type: "lts", label: "LTS 2024.03", labelFull: "LTS 2024.03 (May 2024)", 
          month: "May 2024", url: "https://documentation.sas.com/...", 
          note: "Includes features from stable releases 2023.10 through 2024.02", 
          items: [
            { cat: "new", title: "Glossary for SAS Information Catalog", body: "Manage business terms and associate them with catalog assets." },
            { cat: "new", title: "Analysis Options for Assets", body: "Set custom options before performing ad hoc analysis on assets." }
          ]
        }
      ],
      stableReleases: [
        {
          id: "2024.12", type: "stable", label: "2024.12", labelFull: "2024.12 (December 2024)", 
          month: "December 2024", url: "https://documentation.sas.com/...", 
          items: [
            { cat: "enhancement", title: "UI Improvements", body: "Enhanced user interface with better navigation and accessibility." }
          ]
        },
        {
          id: "2025.01", type: "stable", label: "2025.01", labelFull: "2025.01 (January 2025)", 
          month: "January 2025", url: "https://documentation.sas.com/...", 
          items: [
            { cat: "new", title: "Advanced Filtering", body: "New filtering capabilities for complex metadata searches." }
          ]
        },
        {
          id: "2025.02", type: "stable", label: "2025.02", labelFull: "2025.02 (February 2025)", 
          month: "February 2025", url: "https://documentation.sas.com/...", 
          items: [
            { cat: "enhancement", title: "Security Enhancements", body: "Improved security features and authentication mechanisms." }
          ]
        }
      ]
    },
    va: {
      ltsReleases: [
        {
          id: "2024.03", type: "lts", label: "LTS 2024.03", labelFull: "LTS 2024.03 (May 2024)", 
          month: "May 2024", url: "https://go.documentation.sas.com/...", 
          note: "Based on stable releases 2023.10 through 2024.02", 
          items: [
            { cat: "new", title: "Advanced Analytics Objects", body: "Machine learning models available as drag-and-drop report objects." },
            { cat: "enhancement", title: "Mobile Experience Improvements", body: "Enhanced responsive design and touch interactions for mobile devices." }
          ]
        }
      ],
      stableReleases: [
        {
          id: "2025.01", type: "stable", label: "2025.01", labelFull: "2025.01 (January 2025)", 
          month: "January 2025", url: "https://go.documentation.sas.com/...", 
          items: [
            { cat: "new", title: "Interactive Dashboards", body: "Enhanced interactivity features for dashboard creation and user engagement." }
          ]
        }
      ]
    },
    vi: {
      ltsReleases: [
        {
          version: "LTS 2024.03", label: "LTS 2024.03 (April 2024)", month: "April 2024", 
          sortKey: 2024040, type: "lts",
          items: [
            { cat: "new", title: "Machine Learning Models", desc: "Built-in ML models for anomaly detection and risk assessment in investigations." }
          ]
        }
      ],
      stableReleases: [
        {
          version: "2025.01", label: "2025.01 (January 2025)", month: "January 2025", 
          sortKey: 2025010, type: "stable",
          items: [
            { cat: "new", title: "Advanced Analytics Integration", desc: "Integration with SAS Visual Analytics for enhanced reporting capabilities." }
          ]
        }
      ]
    }
  };
}

// Utility functions
function sortKey(release) {
  const id = release.id || release.version;
  const parts = id.replace(/[a-zA-Z]/g, '').split('.');
  const year = parseInt(parts[0]) || 0;
  const major = parseInt(parts[1]) || 0;
  const minor = parseInt(parts[2]) || 0;
  const typeBonus = release.type === 'lts' ? 0.5 : 0;
  return year * 1000 + major + minor * 0.01 + typeBonus;
}

function normalizeRelease(release, type) {
  return {
    id: release.id || release.version,
    version: release.version || release.id,
    type: type || release.type,
    label: release.label,
    labelFull: release.labelFull || release.label,
    month: release.month,
    url: release.url,
    note: release.note,
    items: release.items.map(item => ({
      cat: item.cat,
      title: item.title,
      body: item.body || item.desc || '',
      desc: item.desc || item.body || ''
    })),
    sortKey: release.sortKey || sortKey(release)
  };
}

// API Routes

// Get all versions for a product
app.get('/api/versions/:product', (req, res) => {
  const { product } = req.params;
  
  if (!releaseData[product]) {
    return res.status(404).json({ error: 'Product not found' });
  }
  
  const productData = releaseData[product];
  const ltsReleases = (productData.ltsReleases || []).map(r => normalizeRelease(r, 'lts'));
  const stableReleases = (productData.stableReleases || []).map(r => normalizeRelease(r, 'stable'));
  
  const allReleases = [...ltsReleases, ...stableReleases]
    .sort((a, b) => a.sortKey - b.sortKey)
    .map(r => ({
      id: r.id,
      label: r.labelFull || r.label,
      type: r.type,
      sortKey: r.sortKey
    }));
  
  res.json(allReleases);
});

// Compare releases
app.post('/api/compare', (req, res) => {
  const { product, fromVersion, toVersion, mode } = req.body;
  
  if (!product || !fromVersion || !toVersion) {
    return res.status(400).json({ error: 'Missing required parameters' });
  }
  
  if (!releaseData[product]) {
    return res.status(404).json({ error: 'Product not found' });
  }
  
  const productData = releaseData[product];
  const ltsReleases = (productData.ltsReleases || []).map(r => normalizeRelease(r, 'lts'));
  const stableReleases = (productData.stableReleases || []).map(r => normalizeRelease(r, 'stable'));
  
  let allReleases = [...ltsReleases, ...stableReleases];
  
  // Filter by mode
  if (mode === 'lts') {
    allReleases = allReleases.filter(r => r.type === 'lts');
  } else if (mode === 'stable') {
    allReleases = allReleases.filter(r => r.type === 'stable');
  }
  
  // Sort releases
  allReleases.sort((a, b) => a.sortKey - b.sortKey);
  
  // Find version indices
  const fromIndex = allReleases.findIndex(r => r.id === fromVersion);
  const toIndex = allReleases.findIndex(r => r.id === toVersion);
  
  if (fromIndex === -1 || toIndex === -1) {
    return res.status(400).json({ error: 'Version not found' });
  }
  
  if (fromIndex >= toIndex) {
    return res.status(400).json({ error: 'Target version must be later than starting version' });
  }
  
  // Get releases in range (exclusive of fromVersion, inclusive of toVersion)
  const relevantReleases = allReleases.slice(fromIndex + 1, toIndex + 1);
  
  // Calculate summary statistics
  const summary = {};
  relevantReleases.forEach(release => {
    release.items.forEach(item => {
      summary[item.cat] = (summary[item.cat] || 0) + 1;
    });
  });
  
  res.json({
    product,
    fromVersion,
    toVersion,
    mode,
    summary,
    releases: relevantReleases,
    totalReleases: relevantReleases.length,
    totalChanges: Object.values(summary).reduce((a, b) => a + b, 0)
  });
});

// Get single release details
app.get('/api/release/:product/:version', (req, res) => {
  const { product, version } = req.params;
  
  if (!releaseData[product]) {
    return res.status(404).json({ error: 'Product not found' });
  }
  
  const productData = releaseData[product];
  const allReleases = [
    ...(productData.ltsReleases || []).map(r => normalizeRelease(r, 'lts')),
    ...(productData.stableReleases || []).map(r => normalizeRelease(r, 'stable'))
  ];
  
  const release = allReleases.find(r => r.id === version);
  
  if (!release) {
    return res.status(404).json({ error: 'Release not found' });
  }
  
  res.json(release);
});

// Health check endpoint
app.get('/api/health', (req, res) => {
  res.json({ 
    status: 'ok', 
    timestamp: new Date().toISOString(),
    products: Object.keys(releaseData),
    totalReleases: Object.values(releaseData).reduce((total, product) => {
      return total + (product.ltsReleases?.length || 0) + (product.stableReleases?.length || 0);
    }, 0)
  });
});

// Error handling middleware
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).json({ error: 'Something went wrong!' });
});

// 404 handler
app.use((req, res) => {
  res.status(404).json({ error: 'Endpoint not found' });
});

// Load data and start server
loadReleaseData();

app.listen(PORT, () => {
  console.log(`🚀 SAS Release Explorer API server running on http://localhost:${PORT}`);
  console.log(`📊 Loaded ${Object.keys(releaseData).length} products`);
  console.log(`🔗 Frontend available at: file://${path.resolve(__dirname, 'SAS_Release_Explorer_API.html')}`);
  console.log('\nAPI Endpoints:');
  console.log(`  GET  /api/health`);
  console.log(`  GET  /api/versions/:product`);
  console.log(`  POST /api/compare`);
  console.log(`  GET  /api/release/:product/:version`);
});

module.exports = app;