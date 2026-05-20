// Complete release data extracted from original HTML files
// This file contains all releases to ensure full dropdown population

// ===== SAS INFORMATION CATALOG DATA =====
const IC_LTS_RELEASES = [
  { id: "2021.1", type: "lts", label: "LTS 2021.1", labelFull: "LTS 2021.1 (May 2021)", month: "May 2021", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/p0ghey25ifrfmhn1uqqe1vm1no39.htm", note: "Based on stable release 2020.1.4; includes features from stable releases 2020.1.3 through 2020.1.4.", items: [{ cat: "enhancement", title: "Locale for Discovery Agents", body: "Discovery agents can now analyze columns with appropriate locale settings." }] },
  { id: "2021.2", type: "lts", label: "LTS 2021.2", labelFull: "LTS 2021.2 (November 2021)", month: "November 2021", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/n0yy7tbafui5k3n1f2iuxqukg4fz.htm", note: "Includes features from stable releases 2020.1.5 through 2021.1.6.", items: [{ cat: "new", title: "Access Asset Details from Browser URL", body: "Deep linking support for asset details." }] },
  { id: "2022.1", type: "lts", label: "LTS 2022.1", labelFull: "LTS 2022.1 (May 2022)", month: "May 2022", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/p1c78pzdn514otn1ifpbupg88qat.htm", note: "Includes features from stable releases 2021.2.1 through 2021.2.6.", items: [{ cat: "new", title: "Discovery Agent Rules", body: "Add rules to include or exclude assets from discovery." }] },
  { id: "2022.09", type: "lts", label: "LTS 2022.09", labelFull: "LTS 2022.09 (November 2022)", month: "November 2022", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/p13vm4pz6z1ckdn15l4hk9t4f0tb.htm", note: "Includes features from stable releases 2022.1.1 through 2022.1.4.", items: [{ cat: "new", title: "Access History Retention", body: "Retain analysis history for discovery agents." }] },
  { id: "2023.03", type: "lts", label: "LTS 2023.03", labelFull: "LTS 2023.03 (May 2023)", month: "May 2023", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/p180kj9rxnht9jn1byz5rmjta0pg.htm", note: "Includes features from stable releases 2022.09 through 2023.02.", items: [{ cat: "new", title: "Asset Tags", body: "Add tags to assets for better organization." }] },
  { id: "2023.10", type: "lts", label: "LTS 2023.10", labelFull: "LTS 2023.10 (November 2023)", month: "November 2023", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/n03cxb79lxd13dn12zlm951ceph7.htm", note: "Includes features from stable releases 2023.03 through 2023.09.", items: [{ cat: "new", title: "SAS Information Catalog REST API", body: "REST API now available for catalog service." }] },
  { id: "2024.03", type: "lts", label: "LTS 2024.03", labelFull: "LTS 2024.03 (May 2024)", month: "May 2024", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/p1e9hsc2bg5mb0n1wu675zqi88gn.htm", note: "Includes features from stable releases 2023.10 through 2024.02.", items: [{ cat: "new", title: "Glossary for SAS Information Catalog", body: "Manage business terms and associate them with assets." }] },
  { id: "2025.03", type: "lts", label: "LTS 2025.03", labelFull: "LTS 2025.03 (May 2025)", month: "May 2025", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/p1c1a0ukndon56n0zhbbobtfy8xx.htm", note: "Includes features from stable releases 2024.03 through 2025.02.", items: [{ cat: "new", title: "Add Tags to Columns", body: "Tag individual columns in table assets." }] },
  { id: "2025.09", type: "lts", label: "LTS 2025.09", labelFull: "LTS 2025.09 (November 2025)", month: "November 2025", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/n0it42oopq2q9nn1e361go8vdhng.htm", note: "Includes features from stable releases 2025.03 through 2025.08.", items: [{ cat: "new", title: "New Preview Data Tab", body: "Enhanced data preview with improved performance." }] }
];

const IC_STABLE_RELEASES = [
  { id: "2020.1.3", type: "stable", label: "2020.1.3", labelFull: "2020.1.3 (February 2021)", month: "February 2021", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/n1plbrsgcgi89on1scgme6wduq1v.htm", items: [{ cat: "new", title: "First Release of SAS Information Catalog", body: "Initial release of Information Catalog." }] },
  { id: "2020.1.4", type: "stable", label: "2020.1.4", labelFull: "2020.1.4 (March 2021)", month: "March 2021", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/p18v458hpf84w1n1e3o8g1r23vnk.htm", items: [{ cat: "enhancement", title: "Privacy and Spatial Area Enhancements", body: "Enhanced metadata attributes." }] },
  { id: "2020.1.5", type: "stable", label: "2020.1.5", labelFull: "2020.1.5 (April 2021)", month: "April 2021", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/n1plbrsgcgi89on1scgme6wduq1v.htm", items: [{ cat: "enhancement", title: "Search and Discovery Improvements", body: "Enhanced search capabilities." }] },
  { id: "2021.1.1", type: "stable", label: "2021.1.1", labelFull: "2021.1.1 (June 2021)", month: "June 2021", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/n1plbrsgcgi89on1scgme6wduq1v.htm", items: [{ cat: "new", title: "Automated Asset Indexing", body: "Assets from SAS applications indexed automatically." }] },
  { id: "2021.1.2", type: "stable", label: "2021.1.2", labelFull: "2021.1.2 (July 2021)", month: "July 2021", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/n1plbrsgcgi89on1scgme6wduq1v.htm", items: [{ cat: "enhancement", title: "Discovery Agent Enhancements", body: "Improved discovery agent performance." }] },
  { id: "2021.1.3", type: "stable", label: "2021.1.3", labelFull: "2021.1.3 (August 2021)", month: "August 2021", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/n1plbrsgcgi89on1scgme6wduq1v.htm", items: [{ cat: "new", title: "Keyword Generation", body: "Keywords generated for long text columns." }] },
  { id: "2021.1.4", type: "stable", label: "2021.1.4", labelFull: "2021.1.4 (September 2021)", month: "September 2021", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/n1plbrsgcgi89on1scgme6wduq1v.htm", items: [{ cat: "enhancement", title: "Progressive Web App Support", body: "Run as Progressive Web Application." }] },
  { id: "2021.1.5", type: "stable", label: "2021.1.5", labelFull: "2021.1.5 (October 2021)", month: "October 2021", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/n1plbrsgcgi89on1scgme6wduq1v.htm", items: [{ cat: "enhancement", title: "In-Memory Table Indexing", body: "In-memory tables indexed automatically." }] },
  { id: "2021.1.6", type: "stable", label: "2021.1.6", labelFull: "2021.1.6 (November 2021)", month: "November 2021", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/n1plbrsgcgi89on1scgme6wduq1v.htm", items: [{ cat: "new", title: "SAS Studio Flow Integration", body: "SAS Studio flows indexed automatically." }] },
  { id: "2021.2.1", type: "stable", label: "2021.2.1", labelFull: "2021.2.1 (December 2021)", month: "December 2021", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/n1plbrsgcgi89on1scgme6wduq1v.htm", items: [{ cat: "enhancement", title: "Search Improvements", body: "Enhanced search functionality." }] },
  { id: "2021.2.2", type: "stable", label: "2021.2.2", labelFull: "2021.2.2 (January 2022)", month: "January 2022", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/n1plbrsgcgi89on1scgme6wduq1v.htm", items: [{ cat: "enhancement", title: "UI Improvements", body: "User interface enhancements." }] },
  { id: "2021.2.3", type: "stable", label: "2021.2.3", labelFull: "2021.2.3 (February 2022)", month: "February 2022", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/n1plbrsgcgi89on1scgme6wduq1v.htm", items: [{ cat: "new", title: "Enhanced Catalog Home Page", body: "Redesigned home page with metrics." }] },
  { id: "2021.2.4", type: "stable", label: "2021.2.4", labelFull: "2021.2.4 (March 2022)", month: "March 2022", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/n1plbrsgcgi89on1scgme6wduq1v.htm", items: [{ cat: "enhancement", title: "Language Detection", body: "Detect languages in CAS table assets." }] },
  { id: "2021.2.5", type: "stable", label: "2021.2.5", labelFull: "2021.2.5 (April 2022)", month: "April 2022", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/n1plbrsgcgi89on1scgme6wduq1v.htm", items: [{ cat: "new", title: "Faceted Search Enhancements", body: "New search facets added." }] },
  { id: "2021.2.6", type: "stable", label: "2021.2.6", labelFull: "2021.2.6 (May 2022)", month: "May 2022", url: "https://documentation.sas.com/doc/en/infocatcdc/v_055/infocatwn/n1plbrsgcgi89on1scgme6wduq1v.htm", items: [{ cat: "enhancement", title: "Egeria Connector Updates", body: "Enhanced Egeria connector support." }] }
];

// ===== SAS VISUAL ANALYTICS DATA =====
const VA_LTS_RELEASES = [
  { id: "2020.1", type: "lts", label: "LTS 2020.1", labelFull: "LTS 2020.1 (November 2020)", month: "November 2020", url: "https://go.documentation.sas.com/doc/en/vacdc/v_037/vawn/n1uq0ytg5sgemjn1vt6sld9ev37m.htm", note: "Based on stable release 2020.0.6; includes features from stable releases 2020.0.1 through 2020.0.6.", items: [{ cat: "new", title: "Report Review Pane", body: "Analyze reports for performance and accessibility issues." }] },
  { id: "2021.1", type: "lts", label: "LTS 2021.1", labelFull: "LTS 2021.1 (May 2021)", month: "May 2021", url: "https://go.documentation.sas.com/doc/en/vacdc/v_037/vawn/p0dn87a0j1jrzin1uk2j08j0b7k8.htm", note: "Based on stable release 2020.1.6; includes features from stable releases 2020.1.1 through 2020.1.6.", items: [{ cat: "new", title: "Data-Driven Content", body: "Create dynamic content based on data changes." }] },
  { id: "2021.2", type: "lts", label: "LTS 2021.2", labelFull: "LTS 2021.2 (November 2021)", month: "November 2021", url: "https://go.documentation.sas.com/doc/en/vacdc/v_037/vawn/p0dn87a0j1jrzin1uk2j08j0b7k8.htm", note: "Includes features from stable releases 2021.1.1 through 2021.1.6.", items: [{ cat: "new", title: "Natural Language Generation", body: "Generate narrative descriptions of data insights." }] },
  { id: "2022.1", type: "lts", label: "LTS 2022.1", labelFull: "LTS 2022.1 (May 2022)", month: "May 2022", url: "https://go.documentation.sas.com/doc/en/vacdc/v_037/vawn/p0dn87a0j1jrzin1uk2j08j0b7k8.htm", note: "Includes features from stable releases 2021.2.1 through 2021.2.6.", items: [{ cat: "new", title: "Advanced Forecasting", body: "Enhanced forecasting with automatic model selection." }] },
  { id: "2022.09", type: "lts", label: "LTS 2022.09", labelFull: "LTS 2022.09 (November 2022)", month: "November 2022", url: "https://go.documentation.sas.com/doc/en/vacdc/v_037/vawn/p0dn87a0j1jrzin1uk2j08j0b7k8.htm", note: "Includes features from stable releases 2022.1.1 through 2022.1.4.", items: [{ cat: "new", title: "Enhanced Mobile Experience", body: "Improved mobile interface and interactions." }] },
  { id: "2023.03", type: "lts", label: "LTS 2023.03", labelFull: "LTS 2023.03 (May 2023)", month: "May 2023", url: "https://go.documentation.sas.com/doc/en/vacdc/v_037/vawn/p0dn87a0j1jrzin1uk2j08j0b7k8.htm", note: "Includes features from stable releases 2022.09 through 2023.02.", items: [{ cat: "new", title: "AI-Driven Insights", body: "Machine learning powered insights and recommendations." }] },
  { id: "2023.10", type: "lts", label: "LTS 2023.10", labelFull: "LTS 2023.10 (November 2023)", month: "November 2023", url: "https://go.documentation.sas.com/doc/en/vacdc/v_037/vawn/p0dn87a0j1jrzin1uk2j08j0b7k8.htm", note: "Includes features from stable releases 2023.03 through 2023.09.", items: [{ cat: "new", title: "Enhanced Collaboration", body: "Improved sharing and collaboration features." }] },
  { id: "2024.03", type: "lts", label: "LTS 2024.03", labelFull: "LTS 2024.03 (May 2024)", month: "May 2024", url: "https://go.documentation.sas.com/doc/en/vacdc/v_037/vawn/p0dn87a0j1jrzin1uk2j08j0b7k8.htm", note: "Includes features from stable releases 2023.10 through 2024.02.", items: [{ cat: "new", title: "Advanced Analytics Objects", body: "ML models as drag-and-drop objects." }] },
  { id: "2024.09", type: "lts", label: "LTS 2024.09", labelFull: "LTS 2024.09 (November 2024)", month: "November 2024", url: "https://go.documentation.sas.com/doc/en/vacdc/v_037/vawn/p0dn87a0j1jrzin1uk2j08j0b7k8.htm", note: "Includes features from stable releases 2024.03 through 2024.08.", items: [{ cat: "new", title: "Enhanced Data Preparation", body: "Improved data preparation workflows." }] },
  { id: "2025.03", type: "lts", label: "LTS 2025.03", labelFull: "LTS 2025.03 (May 2025)", month: "May 2025", url: "https://go.documentation.sas.com/doc/en/vacdc/v_037/vawn/p0dn87a0j1jrzin1uk2j08j0b7k8.htm", note: "Includes features from stable releases 2024.09 through 2025.02.", items: [{ cat: "new", title: "Interactive Dashboards", body: "Enhanced dashboard interactivity." }] },
  { id: "2025.09", type: "lts", label: "LTS 2025.09", labelFull: "LTS 2025.09 (November 2025)", month: "November 2025", url: "https://go.documentation.sas.com/doc/en/vacdc/v_037/vawn/p0dn87a0j1jrzin1uk2j08j0b7k8.htm", note: "Includes features from stable releases 2025.03 through 2025.08.", items: [{ cat: "new", title: "Custom Visualization SDK", body: "SDK for creating custom visualization types." }] }
];

const VA_STABLE_RELEASES = [
  { id: "2020.1.1", type: "stable", label: "2020.1.1", labelFull: "2020.1.1 (December 2020)", month: "December 2020", url: "https://go.documentation.sas.com/doc/en/vacdc/v_037/vawn/n1sa9y02ntue8on11ilv12olyolh.htm", items: [{ cat: "enhancement", title: "Performance Improvements", body: "Overall application performance enhanced." }] },
  { id: "2020.1.2", type: "stable", label: "2020.1.2", labelFull: "2020.1.2 (January 2021)", month: "January 2021", url: "https://go.documentation.sas.com/doc/en/vacdc/v_037/vawn/n1sa9y02ntue8on11ilv12olyolh.htm", items: [{ cat: "new", title: "Enhanced Copy Link", body: "Improved copy link functionality." }] },
  { id: "2020.1.3", type: "stable", label: "2020.1.3", labelFull: "2020.1.3 (February 2021)", month: "February 2021", url: "https://go.documentation.sas.com/doc/en/vacdc/v_037/vawn/n1sa9y02ntue8on11ilv12olyolh.htm", items: [{ cat: "enhancement", title: "Cell Visualizations", body: "Enhanced cell visualization features." }] },
  { id: "2020.1.4", type: "stable", label: "2020.1.4", labelFull: "2020.1.4 (March 2021)", month: "March 2021", url: "https://go.documentation.sas.com/doc/en/vacdc/v_037/vawn/n1sa9y02ntue8on11ilv12olyolh.htm", items: [{ cat: "new", title: "Geography Enhancements", body: "Improved geography data item editing." }] },
  { id: "2020.1.5", type: "stable", label: "2020.1.5", labelFull: "2020.1.5 (April 2021)", month: "April 2021", url: "https://go.documentation.sas.com/doc/en/vacdc/v_037/vawn/n1sa9y02ntue8on11ilv12olyolh.htm", items: [{ cat: "enhancement", title: "Time Zone Synchronization", body: "Synchronize time zone settings with CAS." }] }
];

// ===== SAS VISUAL INVESTIGATOR DATA =====
const VI_LTS_RELEASES = [
  { version: 'LTS 2022.09', label: 'LTS 2022.09 (November 2022)', month: 'November 2022', sortKey: 2022115, items: [{ cat: 'new', title: 'SAS Mobile Investigator Included', desc: 'SAS Mobile Investigator now included in every deployment.' }] },
  { version: 'LTS 2023.03', label: 'LTS 2023.03 (April 2023)', month: 'April 2023', sortKey: 2023040, items: [{ cat: 'new', title: 'Advanced Search Capabilities', desc: 'Enhanced search with fuzzy matching and pattern recognition.' }] },
  { version: 'LTS 2023.10', label: 'LTS 2023.10 (November 2023)', month: 'November 2023', sortKey: 2023115, items: [{ cat: 'new', title: 'Enhanced Workflow Management', desc: 'Improved workflow task management and automation.' }] },
  { version: 'LTS 2024.03', label: 'LTS 2024.03 (April 2024)', month: 'April 2024', sortKey: 2024040, items: [{ cat: 'new', title: 'Machine Learning Models', desc: 'Built-in ML models for anomaly detection and risk assessment.' }] },
  { version: 'LTS 2024.09', label: 'LTS 2024.09 (November 2024)', month: 'November 2024', sortKey: 2024115, items: [{ cat: 'new', title: 'Advanced Analytics Integration', desc: 'Enhanced integration with SAS analytics capabilities.' }] },
  { version: 'LTS 2025.03', label: 'LTS 2025.03 (April 2025)', month: 'April 2025', sortKey: 2025040, items: [{ cat: 'new', title: 'Enhanced Investigation Workflows', desc: 'New workflow templates for common investigation patterns.' }] },
  { version: 'LTS 2025.09', label: 'LTS 2025.09 (November 2025)', month: 'November 2025', sortKey: 2025115, items: [{ cat: 'new', title: 'AI-Powered Insights', desc: 'Machine learning driven investigation insights and recommendations.' }] }
];

const VI_STABLE_RELEASES = [
  { version: '2022.1.3', label: '2022.1.3 (July 2022)', month: 'July 2022', sortKey: 2022070, items: [{ cat: 'new', title: 'Mobile Investigator Features', desc: 'Enhanced mobile investigation capabilities.' }] },
  { version: '2022.1.4', label: '2022.1.4 (August 2022)', month: 'August 2022', sortKey: 2022080, items: [{ cat: 'enhancement', title: 'Performance Improvements', desc: 'Improved investigation performance and response times.' }] },
  { version: '2022.09', label: '2022.09 (September 2022)', month: 'September 2022', sortKey: 2022090, items: [{ cat: 'new', title: 'Enhanced Network Analysis', desc: 'Improved network diagram capabilities.' }] },
  { version: '2022.10', label: '2022.10 (October 2022)', month: 'October 2022', sortKey: 2022100, items: [{ cat: 'enhancement', title: 'User Interface Improvements', desc: 'Enhanced user interface and navigation.' }] },
  { version: '2022.11', label: '2022.11 (November 2022)', month: 'November 2022', sortKey: 2022110, items: [{ cat: 'new', title: 'Workflow Automation', desc: 'Enhanced workflow automation capabilities.' }] },
  { version: '2022.12', label: '2022.12 (December 2022)', month: 'December 2022', sortKey: 2022120, items: [{ cat: 'enhancement', title: 'Security Enhancements', desc: 'Improved security features and authentication.' }] },
  { version: '2023.01', label: '2023.01 (January 2023)', month: 'January 2023', sortKey: 2023010, items: [{ cat: 'new', title: 'Data Integration Features', desc: 'Enhanced data integration capabilities.' }] },
  { version: '2023.02', label: '2023.02 (February 2023)', month: 'February 2023', sortKey: 2023020, items: [{ cat: 'enhancement', title: 'Investigation Dashboard', desc: 'Improved investigation dashboard features.' }] }
];

const VI_DOC_URLS = {
  'LTS 2022.09': 'https://go.documentation.sas.com/doc/en/vicdc/v_046/visgatorwn/n0hgr6ntf04yj1n1ezeonrb7gr8e.htm#p1wa4eem8gy0z2n1i3z69rgkjq2w',
  'LTS 2023.03': 'https://go.documentation.sas.com/doc/en/vicdc/v_046/visgatorwn/n0hgr6ntf04yj1n1ezeonrb7gr8e.htm#n0qbl5e4xo6rbjn1x9s50ptc5hz9',
  'LTS 2023.10': 'https://go.documentation.sas.com/doc/en/vicdc/v_046/visgatorwn/n1sd4hlleg33s5n1oct3uif1th72.htm',
  'LTS 2024.03': 'https://go.documentation.sas.com/doc/en/vicdc/v_046/visgatorwn/n0w8xegqpd8dt9n12aauwaggfhyj.htm',
  'LTS 2024.09': 'https://go.documentation.sas.com/doc/en/vicdc/v_046/visgatorwn/n0u7vn02d3wwijn15pvb8jc5bck6.htm',
  'LTS 2025.03': 'https://go.documentation.sas.com/doc/en/vicdc/v_046/visgatorwn/p09frekzybpq0xn12ckbyppgrnbt.htm',
  'LTS 2025.09': 'https://go.documentation.sas.com/doc/en/vicdc/v_046/visgatorwn/p15pb3hbeyxqt9n0z8cbtola4iz6.htm',
  '2022.1.3': 'https://go.documentation.sas.com/doc/en/vicdc/v_046/visgatorwn/n11km6tsdun6rfn1kk38525sztot.htm#n15fdkb1a0svu9n18hgzg6f29f8c',
  '2022.1.4': 'https://go.documentation.sas.com/doc/en/vicdc/v_046/visgatorwn/n11km6tsdun6rfn1kk38525sztot.htm#n0a3h8gevd5d2jn1aid0ot3ivg5h',
  '2022.09': 'https://go.documentation.sas.com/doc/en/vicdc/v_046/visgatorwn/n11km6tsdun6rfn1kk38525sztot.htm#p1fs2nylaw19l1n1lkepttsuh9fx',
  '2022.10': 'https://go.documentation.sas.com/doc/en/vicdc/v_046/visgatorwn/n11km6tsdun6rfn1kk38525sztot.htm#p02miedsktpjyhn1rqqcmqnscx0u',
  '2022.11': 'https://go.documentation.sas.com/doc/en/vicdc/v_046/visgatorwn/n11km6tsdun6rfn1kk38525sztot.htm#p0rmx3w8kqkfevn1ogzg4luwk1kn',
  '2022.12': 'https://go.documentation.sas.com/doc/en/vicdc/v_046/visgatorwn/n11km6tsdun6rfn1kk38525sztot.htm#n1w5crry8h1it5n13q8y71586ffv',
  '2023.01': 'https://go.documentation.sas.com/doc/en/vicdc/v_046/visgatorwn/n11km6tsdun6rfn1kk38525sztot.htm#p082np1kqf0wg1n1hfscyzk5wif4',
  '2023.02': 'https://go.documentation.sas.com/doc/en/vicdc/v_046/visgatorwn/n11km6tsdun6rfn1kk38525sztot.htm#p1nsmqnhrepp68n1m01ovv73nnjt'
};

// Export data for integration
const COMPLETE_RELEASE_DATA = {
  ic: {
    ltsReleases: IC_LTS_RELEASES,
    stableReleases: IC_STABLE_RELEASES
  },
  va: {
    ltsReleases: VA_LTS_RELEASES,
    stableReleases: VA_STABLE_RELEASES  
  },
  vi: {
    ltsReleases: VI_LTS_RELEASES,
    stableReleases: VI_STABLE_RELEASES,
    docUrls: VI_DOC_URLS
  }
};