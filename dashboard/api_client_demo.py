#!/usr/bin/env python3
"""
Simple API Client for Agent Dashboard
Demonstrates how to interact with the agent system via REST API
"""

import json
import urllib.request
import urllib.parse
import time


class AgentDashboardClient:
    """Client for interacting with the Agent Dashboard API"""
    
    def __init__(self, base_url="http://localhost:8000"):
        self.base_url = base_url
    
    def _make_request(self, endpoint, method="GET", data=None):
        """Make HTTP request to the API"""
        url = f"{self.base_url}{endpoint}"
        
        if method == "GET":
            response = urllib.request.urlopen(url)
        else:
            # POST request
            req_data = json.dumps(data).encode('utf-8') if data else None
            req = urllib.request.Request(
                url, 
                data=req_data, 
                headers={'Content-Type': 'application/json'}
            )
            response = urllib.request.urlopen(req)
        
        return json.loads(response.read().decode('utf-8'))
    
    def get_health(self):
        """Get health status"""
        return self._make_request("/agent/health")
    
    def list_agents(self):
        """List all agents"""
        return self._make_request("/agent/list")
    
    def get_stats(self):
        """Get system statistics"""
        return self._make_request("/agent/stats")
    
    def send_prompt(self, prompt, agent_id=None):
        """Send a prompt to an agent"""
        data = {"prompt": prompt}
        if agent_id:
            data["agent_id"] = agent_id
        return self._make_request("/agent/prompt", "POST", data)
    
    def create_agent(self, name, agent_type="prompt_processor"):
        """Create a new agent"""
        data = {"name": name, "type": agent_type}
        return self._make_request("/agent/create", "POST", data)
    
    def regenerate_system(self):
        """Regenerate the agent system"""
        return self._make_request("/agent/regenerate", "POST", {})
    
    def get_routes(self):
        """Get agent routes"""
        return self._make_request("/agent/routes")


def demo_api_client():
    """Demonstrate the API client"""
    print("🌐 Agent Dashboard API Client Demo")
    print("=" * 50)
    
    client = AgentDashboardClient()
    
    try:
        # Test 1: Health check
        print("1. Health Check")
        health = client.get_health()
        print(f"   Status: {health.get('status')}")
        print(f"   Timestamp: {health.get('timestamp')}")
        
        # Test 2: List agents
        print("\n2. List Agents")
        agents_response = client.list_agents()
        agents = agents_response.get('agents', [])
        print(f"   Found {len(agents)} agents:")
        for agent in agents:
            print(f"     - {agent['name']} ({agent['type']}) - {agent['state']}")
        
        # Test 3: Get system stats
        print("\n3. System Statistics")
        stats = client.get_stats()
        print(f"   Total agents: {stats.get('total_agents')}")
        print(f"   Active agents: {stats.get('active_agents')}")
        print(f"   Total routes: {stats.get('total_routes')}")
        
        # Test 4: Send prompts
        print("\n4. Send Prompts")
        prompts = [
            "Hallo via API!",
            "Zeige mir den Status",
            "Erstelle einen API-Test-Agent"
        ]
        
        for prompt in prompts:
            print(f"\n   Sending: {prompt}")
            response = client.send_prompt(prompt)
            if response.get('success'):
                print(f"   Response: {response.get('response')}")
            else:
                print(f"   Error: {response.get('error')}")
            time.sleep(0.5)
        
        # Test 5: Create agent
        print("\n5. Create Agent")
        agent_result = client.create_agent("APITestAgent")
        if agent_result.get('success'):
            print(f"   Created agent: {agent_result.get('agent_id')}")
            print(f"   Message: {agent_result.get('message')}")
        else:
            print(f"   Error: {agent_result.get('error')}")
        
        # Test 6: Get routes
        print("\n6. Agent Routes")
        routes_response = client.get_routes()
        routes = routes_response.get('routes', {})
        print(f"   Found routes for {len(routes)} agents:")
        for agent_id, route_info in routes.items():
            print(f"     - {route_info['agent_name']}: {route_info['routes']}")
        
        # Test 7: Regenerate system
        print("\n7. System Regeneration")
        regen_result = client.regenerate_system()
        if regen_result.get('success'):
            print(f"   Regeneration successful!")
            print(f"   Log: {regen_result.get('regeneration_log', [])}")
        else:
            print(f"   Error: {regen_result.get('error')}")
        
        # Test 8: Final stats
        print("\n8. Final Statistics")
        final_stats = client.get_stats()
        print(f"   Total agents: {final_stats.get('total_agents')}")
        print(f"   Active agents: {final_stats.get('active_agents')}")
        
        print("\n✅ API Client demo completed successfully!")
        
    except Exception as e:
        print(f"\n❌ API Client demo failed: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    demo_api_client()