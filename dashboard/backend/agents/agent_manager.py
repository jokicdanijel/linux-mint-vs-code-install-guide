"""
Agent Manager
Central management system for all agents
"""

import json
from datetime import datetime
from typing import Dict, List, Any, Optional
from pathlib import Path

from .agent_base import AgentBase
from .memory_system import MemorySystem


class PromptAgent(AgentBase):
    """
    Simple prompt processing agent
    """
    
    def __init__(self, name: str = "PromptAgent"):
        super().__init__(name, "prompt_processor")
        self.state = "active"
    
    def execute_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a task"""
        task_type = task.get("type", "unknown")
        
        if task_type == "process_prompt":
            return self._process_prompt_task(task)
        elif task_type == "generate_response":
            return self._generate_response_task(task)
        else:
            return {"error": f"Unknown task type: {task_type}"}
    
    def _process_prompt_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Process a prompt task"""
        prompt = task.get("prompt", "")
        context = task.get("context", {})
        
        # Store prompt in memory
        self.add_memory(f"prompt_{datetime.now().isoformat()}", {
            "prompt": prompt,
            "context": context
        })
        
        # Simple response generation
        response = self.process_prompt(prompt)
        
        return {
            "success": True,
            "response": response,
            "agent_id": self.id,
            "timestamp": datetime.now().isoformat()
        }
    
    def _generate_response_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Generate a response task"""
        input_data = task.get("input", "")
        
        # Process the input
        response = f"Processed input: {input_data}"
        
        return {
            "success": True,
            "response": response,
            "agent_id": self.id,
            "timestamp": datetime.now().isoformat()
        }
    
    def process_prompt(self, prompt: str) -> str:
        """Process a prompt and generate response"""
        # Simple prompt processing logic
        prompt_lower = prompt.lower()
        
        if "hallo" in prompt_lower or "hello" in prompt_lower:
            return f"Hallo! Ich bin {self.name}, ein Agent im Hyperdashboard-System. Wie kann ich helfen?"
        
        elif "agent" in prompt_lower and "erstellen" in prompt_lower:
            return "Ich kann neue Agents erstellen. Welchen Typ von Agent benötigen Sie?"
        
        elif "status" in prompt_lower:
            return f"Agent {self.name} ist aktiv. Speicher: {len(self.memory)} Einträge, Routen: {len(self.routes)}"
        
        elif "hilfe" in prompt_lower or "help" in prompt_lower:
            return """Verfügbare Befehle:
- Agent erstellen
- Status abfragen
- Speicher verwalten
- Routen konfigurieren
- Andere Agents einleiten"""
        
        else:
            return f"Prompt empfangen: '{prompt}'. Verarbeitet von {self.name} um {datetime.now().strftime('%H:%M:%S')}"


class AgentManager:
    """
    Central management system for all agents
    
    Features:
    - Agent registration and lifecycle management
    - Agent orchestration and communication
    - Self-regeneration capabilities
    - Path/route management
    - Integration with memory system
    """
    
    def __init__(self, storage_path: str = "/tmp/agent_system"):
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(parents=True, exist_ok=True)
        
        self.agents: Dict[str, AgentBase] = {}
        self.memory_system = MemorySystem(str(self.storage_path / "memory"))
        self.agent_registry_file = self.storage_path / "agent_registry.json"
        
        # Initialize with a default prompt agent
        self._initialize_system()
    
    def _initialize_system(self):
        """Initialize the agent system with default agents"""
        # Create main prompt processing agent
        main_agent = PromptAgent("MainPromptAgent")
        main_agent.add_route("/prompt")
        main_agent.add_route("/dashboard")
        
        self.register_agent(main_agent)
        
        # Load any previously saved agents
        self._load_agent_registry()
    
    def register_agent(self, agent: AgentBase) -> str:
        """Register a new agent"""
        agent_id = agent.id
        self.agents[agent_id] = agent
        
        # Store in memory system
        self.memory_system.store_agent_memory(agent_id, {
            "registered_at": datetime.now().isoformat(),
            "agent_info": agent.get_info()
        })
        
        # Save registry
        self._save_agent_registry()
        
        return agent_id
    
    def get_agent(self, agent_id: str) -> Optional[AgentBase]:
        """Get agent by ID"""
        return self.agents.get(agent_id)
    
    def get_agent_by_name(self, name: str) -> Optional[AgentBase]:
        """Get agent by name"""
        for agent in self.agents.values():
            if agent.name == name:
                return agent
        return None
    
    def list_agents(self) -> List[Dict[str, Any]]:
        """List all registered agents"""
        return [agent.get_info() for agent in self.agents.values()]
    
    def remove_agent(self, agent_id: str) -> bool:
        """Remove an agent from the system"""
        if agent_id in self.agents:
            agent = self.agents[agent_id]
            
            # Remove from parent/child relationships
            if agent.parent_agent:
                agent.parent_agent.child_agents.remove(agent)
            
            for child in agent.child_agents:
                child.parent_agent = None
            
            # Remove from registry
            del self.agents[agent_id]
            
            # Save registry
            self._save_agent_registry()
            
            return True
        return False
    
    def create_agent(self, name: str, agent_type: str = "prompt_processor") -> str:
        """Create a new agent"""
        if agent_type == "prompt_processor":
            agent = PromptAgent(name)
        else:
            # For now, default to prompt agent
            agent = PromptAgent(name)
        
        return self.register_agent(agent)
    
    def process_prompt(self, prompt: str, agent_id: Optional[str] = None) -> Dict[str, Any]:
        """Process a prompt through the agent system"""
        # Use specific agent or default to main agent
        if agent_id:
            agent = self.get_agent(agent_id)
        else:
            agent = self.get_agent_by_name("MainPromptAgent")
        
        if not agent:
            return {
                "error": "No suitable agent found",
                "timestamp": datetime.now().isoformat()
            }
        
        # Process the prompt
        response = agent.process_prompt(prompt)
        
        # Store conversation in memory
        self.memory_system.store_conversation(agent.id, prompt, response)
        
        # Update agent metrics
        self.memory_system.store_metric(agent.id, "prompts_processed", 1)
        
        return {
            "success": True,
            "response": response,
            "agent_id": agent.id,
            "agent_name": agent.name,
            "timestamp": datetime.now().isoformat()
        }
    
    def execute_agent_task(self, agent_id: str, task: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a task on a specific agent"""
        agent = self.get_agent(agent_id)
        
        if not agent:
            return {
                "error": f"Agent {agent_id} not found",
                "timestamp": datetime.now().isoformat()
            }
        
        try:
            result = agent.execute_task(task)
            
            # Store task execution in memory
            self.memory_system.store_metric(agent_id, "tasks_executed", 1)
            
            return result
            
        except Exception as e:
            return {
                "error": f"Task execution failed: {str(e)}",
                "agent_id": agent_id,
                "timestamp": datetime.now().isoformat()
            }
    
    def get_agent_routes(self) -> Dict[str, List[str]]:
        """Get all agent routes"""
        routes = {}
        for agent_id, agent in self.agents.items():
            routes[agent_id] = {
                "agent_name": agent.name,
                "routes": agent.routes
            }
        return routes
    
    def add_agent_route(self, agent_id: str, route: str) -> bool:
        """Add a route to an agent"""
        agent = self.get_agent(agent_id)
        if agent:
            agent.add_route(route)
            self._save_agent_registry()
            return True
        return False
    
    def create_agent_relationship(self, parent_id: str, child_id: str) -> bool:
        """Create parent-child relationship between agents"""
        parent = self.get_agent(parent_id)
        child = self.get_agent(child_id)
        
        if parent and child:
            parent.add_child(child)
            
            # Store relationship in memory
            self.memory_system.store_relationship(parent_id, child_id)
            
            return True
        return False
    
    def get_conversation_history(self, agent_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Get conversation history for an agent"""
        return self.memory_system.get_conversation_history(agent_id, limit)
    
    def get_system_stats(self) -> Dict[str, Any]:
        """Get system statistics"""
        stats = {
            "total_agents": len(self.agents),
            "active_agents": len([a for a in self.agents.values() if a.state == "active"]),
            "memory_stats": self.memory_system.get_memory_stats(),
            "agent_types": {},
            "total_routes": 0
        }
        
        # Count agent types and routes
        for agent in self.agents.values():
            agent_type = agent.agent_type
            stats["agent_types"][agent_type] = stats["agent_types"].get(agent_type, 0) + 1
            stats["total_routes"] += len(agent.routes)
        
        return stats
    
    def self_regenerate(self) -> Dict[str, Any]:
        """Self-regeneration function - maintains system health"""
        regeneration_log = []
        
        # Check for inactive agents
        for agent_id, agent in self.agents.items():
            if agent.state == "inactive":
                # Reactivate agent
                agent.state = "active"
                regeneration_log.append(f"Reactivated agent {agent.name}")
        
        # Ensure we have at least one prompt agent
        prompt_agents = [a for a in self.agents.values() if a.agent_type == "prompt_processor"]
        if not prompt_agents:
            new_agent_id = self.create_agent("RegeneratedPromptAgent")
            regeneration_log.append(f"Created new prompt agent: {new_agent_id}")
        
        # Clean up old memory data
        self.memory_system.cleanup_old_data(days_old=7)
        regeneration_log.append("Cleaned up old memory data")
        
        # Save current state
        self._save_agent_registry()
        regeneration_log.append("Saved agent registry")
        
        return {
            "success": True,
            "regeneration_log": regeneration_log,
            "timestamp": datetime.now().isoformat()
        }
    
    def _save_agent_registry(self):
        """Save agent registry to file"""
        registry_data = {
            "agents": {
                agent_id: agent.serialize() 
                for agent_id, agent in self.agents.items()
            },
            "last_saved": datetime.now().isoformat()
        }
        
        with open(self.agent_registry_file, 'w') as f:
            json.dump(registry_data, f, indent=2, default=str)
    
    def _load_agent_registry(self):
        """Load agent registry from file"""
        if not self.agent_registry_file.exists():
            return
        
        try:
            with open(self.agent_registry_file, 'r') as f:
                registry_data = json.load(f)
            
            # Reload agents (for now, just keep the ones we have)
            # In a full implementation, we would deserialize saved agents
            
        except (json.JSONDecodeError, FileNotFoundError):
            # If loading fails, continue with current agents
            pass