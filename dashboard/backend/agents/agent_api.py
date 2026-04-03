"""
Agent API Routes
FastAPI routes for agent management
"""

import json
from datetime import datetime
from typing import Dict, List, Any, Optional

# Since we can't install FastAPI, we'll create a simple HTTP handler
from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse as urlparse


class AgentAPIHandler(BaseHTTPRequestHandler):
    """
    Simple HTTP handler for agent API endpoints
    """
    
    def __init__(self, agent_manager, *args, **kwargs):
        self.agent_manager = agent_manager
        super().__init__(*args, **kwargs)
    
    def do_GET(self):
        """Handle GET requests"""
        parsed_path = urlparse.urlparse(self.path)
        path = parsed_path.path
        
        if path == '/agent/health':
            self._send_json_response({"status": "healthy", "timestamp": datetime.now().isoformat()})
        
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
    
    def do_POST(self):
        """Handle POST requests"""
        parsed_path = urlparse.urlparse(self.path)
        path = parsed_path.path
        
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
    
    def _send_json_response(self, data: Dict[str, Any], status_code: int = 200):
        """Send JSON response"""
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        
        response_data = json.dumps(data, indent=2, default=str)
        self.wfile.write(response_data.encode('utf-8'))
    
    def _send_error_response(self, status_code: int, message: str):
        """Send error response"""
        self._send_json_response({
            "error": message,
            "timestamp": datetime.now().isoformat()
        }, status_code)
    
    def do_OPTIONS(self):
        """Handle OPTIONS requests for CORS"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()


def create_agent_api_handler(agent_manager):
    """Create HTTP handler with agent manager"""
    def handler(*args, **kwargs):
        return AgentAPIHandler(agent_manager, *args, **kwargs)
    return handler