# SAS Release Explorer - API Version

A lightweight, API-driven release comparison tool for SAS Viya products.

## 🚀 Quick Start

### 1. Install Dependencies
```bash
npm install
```

### 2. Start the API Server
```bash
npm start
```

### 3. Open the Frontend
Open `SAS_Release_Explorer_API.html` in your web browser.

## 📁 Files

- `SAS_Release_Explorer_API.html` - Frontend interface (API-driven)
- `api-server.js` - Express.js API server
- `package.json` - Node.js dependencies
- `release-data.json` - Full release database (create this for complete data)

## 🔧 API Endpoints

### Get Versions
```
GET /api/versions/:product
```
Returns list of available versions for a product (ic, va, vi).

### Compare Releases  
```
POST /api/compare
{
  "product": "ic",
  "fromVersion": "2023.03", 
  "toVersion": "2024.03",
  "mode": "both"
}
```
Returns comparison data between two versions.

### Get Single Release
```
GET /api/release/:product/:version
```
Returns detailed information for a specific release.

### Health Check
```
GET /api/health
```
Returns API status and statistics.

## 💾 Adding Full Data

Create `release-data.json` with the complete dataset:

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
    "stableReleases": [...],
    "docUrls": {...}
  }
}
```

## 🔄 Benefits of API Approach

✅ **Fast Loading** - No massive datasets in browser
✅ **Scalable** - Handle hundreds of releases efficiently  
✅ **Maintainable** - Easy to add new releases
✅ **Flexible** - Can add search, filtering, RAG later
✅ **Performance** - Only load data when needed

## 🛠️ Development

```bash
# Install with dev dependencies
npm install

# Run with auto-restart
npm run dev
```

## 🚀 Future Enhancements

- Add full release database
- Implement search functionality
- Add RAG for natural language queries
- Include database persistence (PostgreSQL, MongoDB)
- Add caching layer (Redis)
- Deploy to cloud (AWS, Azure, GCP)

## 🌐 Production Deployment

For production deployment:

1. Use a proper database (PostgreSQL, MongoDB)
2. Add authentication/authorization
3. Implement rate limiting
4. Add monitoring and logging  
5. Use process manager (PM2)
6. Set up reverse proxy (Nginx)
7. Enable HTTPS

## 📊 Sample Usage

1. **Select Product**: Choose from Information Catalog, Visual Analytics, or Visual Investigator
2. **Choose Mode**: Both, LTS Only, or Stable Only
3. **Pick Versions**: Select from and to versions
4. **Compare**: Click "Compare Releases" to see changes

The API will fetch only the relevant data and display a comprehensive comparison with change summaries and detailed release notes.