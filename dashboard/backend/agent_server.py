"""
Simple Agent Dashboard Server
Standalone server for the agent dashboard system
"""

import json
import time
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path
import sys
import os
import urllib.parse as urlparse

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.agent_manager import AgentManager
from agents.agent_api import create_agent_api_handler


class DashboardHandler(BaseHTTPRequestHandler):
    """
    HTTP handler for the dashboard
    """
    
    def __init__(self, agent_manager, *args, **kwargs):
        self.agent_manager = agent_manager
        super().__init__(*args, **kwargs)
    
    def do_GET(self):
        """Handle GET requests"""
        if self.path == '/':
            self._serve_dashboard()
        elif self.path.startswith('/agent/'):
            # Delegate to agent API
            self._handle_agent_request()
        elif self.path == '/health':
            self._send_json_response({"status": "healthy", "timestamp": time.time()})
        else:
            self._send_error_response(404, "Not Found")
    
    def do_POST(self):
        """Handle POST requests"""
        if self.path.startswith('/agent/'):
            self._handle_agent_request()
        else:
            self._send_error_response(404, "Not Found")
    
    def do_OPTIONS(self):
        """Handle OPTIONS requests for CORS"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def _serve_dashboard(self):
        """Serve the dashboard HTML"""
        html_content = """
<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🤖 Agent Dashboard</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            color: #333;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }
        
        .header {
            text-align: center;
            margin-bottom: 30px;
            color: white;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .dashboard {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin-bottom: 30px;
        }
        
        .card {
            background: white;
            border-radius: 12px;
            padding: 20px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }
        
        .card h2 {
            color: #4a5568;
            margin-bottom: 15px;
            font-size: 1.2em;
        }
        
        .prompt-section {
            grid-column: 1 / -1;
        }
        
        .prompt-input {
            width: 100%;
            padding: 15px;
            border: 2px solid #e2e8f0;
            border-radius: 8px;
            font-size: 16px;
            margin-bottom: 15px;
            resize: vertical;
            min-height: 120px;
        }
        
        .prompt-input:focus {
            outline: none;
            border-color: #667eea;
        }
        
        .btn {
            background: #667eea;
            color: white;
            border: none;
            padding: 12px 24px;
            border-radius: 8px;
            font-size: 16px;
            cursor: pointer;
            transition: background 0.3s;
        }
        
        .btn:hover {
            background: #5a67d8;
        }
        
        .btn:disabled {
            background: #a0aec0;
            cursor: not-allowed;
        }
        
        .response {
            background: #f7fafc;
            border: 1px solid #e2e8f0;
            border-radius: 8px;
            padding: 15px;
            margin-top: 15px;
            white-space: pre-wrap;
            font-family: monospace;
            max-height: 300px;
            overflow-y: auto;
        }
        
        .agent-list {
            max-height: 400px;
            overflow-y: auto;
        }
        
        .agent-item {
            background: #f8f9fa;
            border: 1px solid #e9ecef;
            border-radius: 6px;
            padding: 10px;
            margin-bottom: 10px;
        }
        
        .agent-item h3 {
            color: #495057;
            margin-bottom: 5px;
        }
        
        .agent-item p {
            color: #6c757d;
            font-size: 14px;
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
        }
        
        .stat-item {
            text-align: center;
            background: #f8f9fa;
            padding: 15px;
            border-radius: 8px;
        }
        
        .stat-value {
            font-size: 2em;
            font-weight: bold;
            color: #667eea;
        }
        
        .stat-label {
            color: #6c757d;
            font-size: 14px;
        }
        
        .loading {
            text-align: center;
            color: #6c757d;
            font-style: italic;
        }
        
        .error {
            color: #dc3545;
            background: #f8d7da;
            border: 1px solid #f5c6cb;
            border-radius: 6px;
            padding: 10px;
            margin-top: 10px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🤖 Agent Dashboard</h1>
            <p>Selbst-regenerierendes Agent-System mit Long-Time-Gedächtnis</p>
        </div>
        
        <div class="dashboard">
            <div class="card prompt-section">
                <h2>💬 Prompt Eingabe</h2>
                <textarea id="promptInput" class="prompt-input" placeholder="Geben Sie hier Ihren Prompt ein..."></textarea>
                <button id="sendPrompt" class="btn">Prompt senden</button>
                <button id="regenerateSystem" class="btn" style="margin-left: 10px;">System regenerieren</button>
                <div id="promptResponse" class="response" style="display: none;"></div>
            </div>
            
            <div class="card">
                <h2>🤖 Aktive Agents</h2>
                <div id="agentList" class="agent-list">
                    <div class="loading">Lade Agents...</div>
                </div>
            </div>
            
            <div class="card">
                <h2>📊 System Statistiken</h2>
                <div id="systemStats" class="stats-grid">
                    <div class="loading">Lade Statistiken...</div>
                </div>
            </div>
        </div>
    </div>

    <script>
        // Agent Dashboard JavaScript
        class AgentDashboard {
            constructor() {
                this.init();
            }
            
            init() {
                this.bindEvents();
                this.loadAgents();
                this.loadStats();
                
                // Auto-refresh every 30 seconds
                setInterval(() => {
                    this.loadAgents();
                    this.loadStats();
                }, 30000);
            }
            
            bindEvents() {
                document.getElementById('sendPrompt').addEventListener('click', () => {
                    this.sendPrompt();
                });
                
                document.getElementById('regenerateSystem').addEventListener('click', () => {
                    this.regenerateSystem();
                });
                
                document.getElementById('promptInput').addEventListener('keydown', (e) => {
                    if (e.key === 'Enter' && e.ctrlKey) {
                        this.sendPrompt();
                    }
                });
            }
            
            async sendPrompt() {
                const input = document.getElementById('promptInput');
                const button = document.getElementById('sendPrompt');
                const response = document.getElementById('promptResponse');
                
                const prompt = input.value.trim();
                if (!prompt) return;
                
                button.disabled = true;
                button.textContent = 'Sende...';
                response.style.display = 'block';
                response.textContent = 'Verarbeite Prompt...';
                
                try {
                    const result = await this.apiCall('/agent/prompt', {
                        prompt: prompt
                    });
                    
                    response.textContent = result.response || 'Keine Antwort erhalten';
                    response.className = 'response';
                    
                    // Clear input
                    input.value = '';
                    
                    // Refresh agents and stats
                    this.loadAgents();
                    this.loadStats();
                    
                } catch (error) {
                    response.textContent = 'Fehler: ' + error.message;
                    response.className = 'response error';
                }
                
                button.disabled = false;
                button.textContent = 'Prompt senden';
            }
            
            async regenerateSystem() {
                const button = document.getElementById('regenerateSystem');
                const response = document.getElementById('promptResponse');
                
                button.disabled = true;
                button.textContent = 'Regeneriere...';
                response.style.display = 'block';
                response.textContent = 'Regeneriere System...';
                
                try {
                    const result = await this.apiCall('/agent/regenerate', {});
                    
                    response.textContent = 'System regeneriert:\\n' + result.regeneration_log.join('\\n');
                    response.className = 'response';
                    
                    // Refresh everything
                    this.loadAgents();
                    this.loadStats();
                    
                } catch (error) {
                    response.textContent = 'Regeneration fehlgeschlagen: ' + error.message;
                    response.className = 'response error';
                }
                
                button.disabled = false;
                button.textContent = 'System regenerieren';
            }
            
            async loadAgents() {
                const container = document.getElementById('agentList');
                
                try {
                    const result = await this.apiCall('/agent/list');
                    const agents = result.agents || [];
                    
                    container.innerHTML = '';
                    
                    agents.forEach(agent => {
                        const agentDiv = document.createElement('div');
                        agentDiv.className = 'agent-item';
                        agentDiv.innerHTML = `
                            <h3>${agent.name}</h3>
                            <p>Typ: ${agent.type}</p>
                            <p>Status: ${agent.state}</p>
                            <p>Speicher: ${agent.memory_size} Einträge</p>
                            <p>Routen: ${agent.routes.length}</p>
                        `;
                        container.appendChild(agentDiv);
                    });
                    
                    if (agents.length === 0) {
                        container.innerHTML = '<div class="loading">Keine Agents gefunden</div>';
                    }
                    
                } catch (error) {
                    container.innerHTML = '<div class="error">Fehler beim Laden der Agents</div>';
                }
            }
            
            async loadStats() {
                const container = document.getElementById('systemStats');
                
                try {
                    const stats = await this.apiCall('/agent/stats');
                    
                    container.innerHTML = `
                        <div class="stat-item">
                            <div class="stat-value">${stats.total_agents || 0}</div>
                            <div class="stat-label">Agents</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-value">${stats.active_agents || 0}</div>
                            <div class="stat-label">Aktive</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-value">${stats.total_routes || 0}</div>
                            <div class="stat-label">Routen</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-value">${stats.memory_stats?.total_agents || 0}</div>
                            <div class="stat-label">Speicher</div>
                        </div>
                    `;
                    
                } catch (error) {
                    container.innerHTML = '<div class="error">Fehler beim Laden der Statistiken</div>';
                }
            }
            
            async apiCall(endpoint, data = null) {
                const options = {
                    method: data ? 'POST' : 'GET',
                    headers: {
                        'Content-Type': 'application/json',
                    }
                };
                
                if (data) {
                    options.body = JSON.stringify(data);
                }
                
                const response = await fetch(endpoint, options);
                const result = await response.json();
                
                if (!response.ok) {
                    throw new Error(result.error || 'API request failed');
                }
                
                return result;
            }
        }
        
        // Initialize dashboard when page loads
        document.addEventListener('DOMContentLoaded', () => {
            new AgentDashboard();
        });
    </script>
</body>
</html>
        """
        
        self.send_response(200)
        self.send_header('Content-Type', 'text/html')
        self.end_headers()
        self.wfile.write(html_content.encode('utf-8'))
    
    def _handle_agent_request(self):
        """Handle agent API requests"""
        parsed_path = urlparse.urlparse(self.path)
        path = parsed_path.path
        
        if self.command == 'GET':
            if path == '/agent/health':
                self._send_json_response({"status": "healthy", "timestamp": time.time()})
            elif path == '/agent/list':
                agents = self.agent_manager.list_agents()
                self._send_json_response({"agents": agents})
            elif path == '/agent/stats':
                stats = self.agent_manager.get_system_stats()
                self._send_json_response(stats)
            elif path == '/agent/routes':
                routes = self.agent_manager.get_agent_routes()
                self._send_json_response({"routes": routes})
            elif path.startswith('/agent/') and path.endswith('/conversations'):
                # Extract agent ID from path
                agent_id = path.split('/')[2]
                conversations = self.agent_manager.get_conversation_history(agent_id)
                self._send_json_response({"conversations": conversations})
            else:
                self._send_error_response(404, "Not Found")
        
        elif self.command == 'POST':
            # Read request body
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length)
            
            try:
                data = json.loads(post_data.decode('utf-8'))
            except json.JSONDecodeError:
                self._send_error_response(400, "Invalid JSON")
                return
            
            if path == '/agent/create':
                name = data.get('name', 'NewAgent')
                agent_type = data.get('type', 'prompt_processor')
                
                try:
                    agent_id = self.agent_manager.create_agent(name, agent_type)
                    self._send_json_response({
                        "success": True,
                        "agent_id": agent_id,
                        "message": f"Agent '{name}' created successfully"
                    })
                except Exception as e:
                    self._send_error_response(500, f"Failed to create agent: {str(e)}")
            
            elif path == '/agent/prompt':
                prompt = data.get('prompt', '')
                agent_id = data.get('agent_id')
                
                if not prompt:
                    self._send_error_response(400, "Prompt is required")
                    return
                
                try:
                    result = self.agent_manager.process_prompt(prompt, agent_id)
                    self._send_json_response(result)
                except Exception as e:
                    self._send_error_response(500, f"Failed to process prompt: {str(e)}")
            
            elif path == '/agent/task':
                agent_id = data.get('agent_id')
                task = data.get('task', {})
                
                if not agent_id or not task:
                    self._send_error_response(400, "Agent ID and task are required")
                    return
                
                try:
                    result = self.agent_manager.execute_agent_task(agent_id, task)
                    self._send_json_response(result)
                except Exception as e:
                    self._send_error_response(500, f"Failed to execute task: {str(e)}")
            
            elif path == '/agent/regenerate':
                try:
                    result = self.agent_manager.self_regenerate()
                    self._send_json_response(result)
                except Exception as e:
                    self._send_error_response(500, f"Failed to regenerate: {str(e)}")
            
            else:
                self._send_error_response(404, "Not Found")
        
        elif self.command == 'OPTIONS':
            self.send_response(200)
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()
    
    def _send_json_response(self, data):
        """Send JSON response"""
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        
        response_data = json.dumps(data, indent=2, default=str)
        self.wfile.write(response_data.encode('utf-8'))
    
    def _send_error_response(self, status_code, message):
        """Send error response"""
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        
        error_data = {
            "error": message,
            "timestamp": time.time()
        }
        response_data = json.dumps(error_data, indent=2, default=str)
        self.wfile.write(response_data.encode('utf-8'))


def create_dashboard_handler(agent_manager):
    """Create HTTP handler with agent manager"""
    def handler(*args, **kwargs):
        return DashboardHandler(agent_manager, *args, **kwargs)
    return handler


def main():
    """Main function to start the server"""
    print("🤖 Starte Agent Dashboard Server...")
    
    # Initialize agent manager
    agent_manager = AgentManager()
    
    # Create HTTP server
    server_address = ('', 8000)
    handler = create_dashboard_handler(agent_manager)
    httpd = HTTPServer(server_address, handler)
    
    print(f"✅ Server läuft auf http://localhost:8000")
    print(f"📊 Dashboard: http://localhost:8000")
    print(f"🔧 API: http://localhost:8000/agent/")
    print(f"💾 Speicher: {agent_manager.storage_path}")
    
    # Start background regeneration
    def background_regeneration():
        while True:
            time.sleep(300)  # Every 5 minutes
            try:
                agent_manager.self_regenerate()
                print("🔄 System regeneriert")
            except Exception as e:
                print(f"❌ Regeneration fehlgeschlagen: {e}")
    
    regen_thread = threading.Thread(target=background_regeneration, daemon=True)
    regen_thread.start()
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 Server wird beendet...")
        httpd.shutdown()


if __name__ == '__main__':
    main()