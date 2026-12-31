interface Env {
  LATTICE_STORE: KVNamespace;
}

interface ContextNode {
  id: string;
  axes: Record<string, string[]>;
  domains: string[];
  metadata: Record<string, any>;
  timestamp: number;
  provenance: string[];
}

interface Link {
  source: string;
  target: string;
  relation: string;
  strength: number;
  bidirectional: boolean;
}

interface TraversalRequest {
  startId: string;
  axisFilters?: Record<string, string[]>;
  domainFilters?: string[];
  maxDepth?: number;
  operation?: 'join' | 'meet';
}

const corsHeaders = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type',
};

const securityHeaders = {
  'Content-Security-Policy': "default-src 'self'; style-src 'self' 'unsafe-inline'; font-src 'self' data:;",
  'X-Frame-Options': 'DENY',
  'X-Content-Type-Options': 'nosniff',
};

const htmlHeaders = {
  'Content-Type': 'text/html; charset=utf-8',
  ...securityHeaders,
};

const jsonHeaders = {
  'Content-Type': 'application/json; charset=utf-8',
  ...securityHeaders,
  ...corsHeaders,
};

const style = `
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body { 
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif; 
      background: #0a0a0f; 
      color: #f8fafc; 
      line-height: 1.6;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }
    .container { 
      max-width: 1200px; 
      margin: 0 auto; 
      padding: 2rem 1rem;
      flex: 1;
    }
    header { 
      text-align: center; 
      margin-bottom: 3rem;
      padding-bottom: 2rem;
      border-bottom: 1px solid #1e293b;
    }
    h1 { 
      font-size: 3rem; 
      background: linear-gradient(135deg, #0ea5e9 0%, #3b82f6 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      margin-bottom: 0.5rem;
    }
    .tagline {
      font-size: 1.2rem;
      color: #94a3b8;
      margin-bottom: 2rem;
    }
    .grid { 
      display: grid; 
      grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); 
      gap: 2rem; 
      margin-bottom: 3rem;
    }
    .card {
      background: rgba(15, 23, 42, 0.7);
      border: 1px solid #1e293b;
      border-radius: 12px;
      padding: 1.5rem;
      transition: all 0.3s ease;
    }
    .card:hover {
      border-color: #0ea5e9;
      transform: translateY(-2px);
    }
    .card h3 {
      color: #0ea5e9;
      margin-bottom: 1rem;
      font-size: 1.3rem;
    }
    .endpoint {
      background: rgba(14, 165, 233, 0.1);
      padding: 0.75rem;
      border-radius: 8px;
      font-family: 'Monaco', monospace;
      margin: 1rem 0;
      border-left: 3px solid #0ea5e9;
    }
    .feature-list {
      list-style: none;
    }
    .feature-list li {
      padding: 0.5rem 0;
      border-bottom: 1px solid #1e293b;
    }
    .feature-list li:last-child {
      border-bottom: none;
    }
    footer {
      background: rgba(15, 23, 42, 0.9);
      border-top: 1px solid #1e293b;
      padding: 2rem 1rem;
      margin-top: auto;
    }
    .footer-content {
      max-width: 1200px;
      margin: 0 auto;
      text-align: center;
      color: #64748b;
    }
    .fleet-badge {
      display: inline-block;
      background: linear-gradient(135deg, #0ea5e9 0%, #3b82f6 100%);
      color: white;
      padding: 0.5rem 1rem;
      border-radius: 20px;
      font-weight: 600;
      margin-top: 1rem;
    }
    .status {
      display: inline-block;
      width: 10px;
      height: 10px;
      background: #10b981;
      border-radius: 50%;
      margin-right: 0.5rem;
      animation: pulse 2s infinite;
    }
    @keyframes pulse {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.5; }
    }
  </style>
`;

const homepage = `
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Context Lattice | Multi-dimensional Context Organization</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    ${style}
</head>
<body>
    <div class="container">
        <header>
            <h1>Context Lattice</h1>
            <p class="tagline">Multi-dimensional context organization across fleet</p>
            <p><span class="status"></span> All systems operational</p>
        </header>
        
        <div class="grid">
            <div class="card">
                <h3>Multi-axis Context Indexing</h3>
                <p>Organize context across multiple dimensions simultaneously</p>
                <div class="endpoint">GET /api/lattice</div>
            </div>
            
            <div class="card">
                <h3>Cross-domain Linking</h3>
                <p>Establish relationships between contexts across domains</p>
                <div class="endpoint">POST /api/link</div>
            </div>
            
            <div class="card">
                <h3>Lattice Traversal</h3>
                <p>Navigate through connected contexts with advanced filtering</p>
                <div class="endpoint">GET /api/traverse</div>
            </div>
        </div>
        
        <div class="card">
            <h3>Core Features</h3>
            <ul class="feature-list">
                <li><strong>Context Provenance:</strong> Track origin and evolution of context nodes</li>
                <li><strong>Lattice Operations:</strong> Join and meet operations for context combination</li>
                <li><strong>Fleet-wide Coordination:</strong> Synchronize context across distributed systems</li>
                <li><strong>Real-time Updates:</strong> Dynamic context lattice evolution</li>
            </ul>
        </div>
    </div>
    
    <footer>
        <div class="footer-content">
            <p>Context Lattice &copy; ${new Date().getFullYear()} | Multi-dimensional Context Organization System</p>
            <div class="fleet-badge">Fleet Coordination Active</div>
            <p style="margin-top: 1rem; font-size: 0.9rem;">Health: <a href="/health" style="color: #0ea5e9;">/health</a> | API Status: Operational</p>
        </div>
    </footer>
</body>
</html>
`;
const sh = {"Content-Security-Policy":"default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: https:; frame-ancestors 'none'","X-Frame-Options":"DENY"};
export default { async fetch(r: Request) { const u = new URL(r.url); if (u.pathname==='/health') return new Response(JSON.stringify({status:'ok'}),{headers:{'Content-Type':'application/json',...sh}}); return new Response(html,{headers:{'Content-Type':'text/html;charset=UTF-8',...sh}}); }};