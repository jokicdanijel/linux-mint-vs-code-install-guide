"""
Agent Base Class
Base class for all agents in the system
"""

import uuid
import json
from datetime import datetime
from typing import Dict, List, Any, Optional
from abc import ABC, abstractmethod


class AgentBase(ABC):
    """
    Base class for all agents in the system
    
    Provides common functionality for:
    - Agent identification
    - State management
    - Communication with other agents
    - Memory integration
    """
    
    def __init__(self, name: str, agent_type: str = "generic"):
        self.id = str(uuid.uuid4())
        self.name = name
        self.agent_type = agent_type
        self.created_at = datetime.now()
        self.last_activity = datetime.now()
        self.state = "inactive"
        self.memory = {}
        self.routes = []
        self.parent_agent = None
        self.child_agents = []
        
    def get_info(self) -> Dict[str, Any]:
        """Get agent information"""
        return {
            "id": self.id,
            "name": self.name,
            "type": self.agent_type,
            "created_at": self.created_at.isoformat(),
            "last_activity": self.last_activity.isoformat(),
            "state": self.state,
            "memory_size": len(self.memory),
            "routes": self.routes,
            "child_agents": len(self.child_agents)
        }
    
    def update_activity(self):
        """Update last activity timestamp"""
        self.last_activity = datetime.now()
    
    def add_memory(self, key: str, value: Any):
        """Add information to agent memory"""
        self.memory[key] = {
            "value": value,
            "timestamp": datetime.now().isoformat()
        }
        self.update_activity()
    
    def get_memory(self, key: str) -> Any:
        """Retrieve information from agent memory"""
        self.update_activity()
        return self.memory.get(key, {}).get("value")
    
    def add_route(self, route: str):
        """Add a route/path to this agent"""
        if route not in self.routes:
            self.routes.append(route)
            self.update_activity()
    
    def set_parent(self, parent_agent: 'AgentBase'):
        """Set parent agent"""
        self.parent_agent = parent_agent
        if self not in parent_agent.child_agents:
            parent_agent.child_agents.append(self)
        self.update_activity()
    
    def add_child(self, child_agent: 'AgentBase'):
        """Add child agent"""
        if child_agent not in self.child_agents:
            self.child_agents.append(child_agent)
            child_agent.parent_agent = self
        self.update_activity()
    
    @abstractmethod
    def execute_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a task - must be implemented by subclasses"""
        pass
    
    @abstractmethod
    def process_prompt(self, prompt: str) -> str:
        """Process a prompt - must be implemented by subclasses"""
        pass
    
    def serialize(self) -> Dict[str, Any]:
        """Serialize agent state for persistence"""
        return {
            "id": self.id,
            "name": self.name,
            "agent_type": self.agent_type,
            "created_at": self.created_at.isoformat(),
            "last_activity": self.last_activity.isoformat(),
            "state": self.state,
            "memory": self.memory,
            "routes": self.routes,
            "child_agent_ids": [child.id for child in self.child_agents]
        }
    
    @classmethod
    def deserialize(cls, data: Dict[str, Any]) -> 'AgentBase':
        """Deserialize agent state from persistence"""
        agent = cls(data["name"], data["agent_type"])
        agent.id = data["id"]
        agent.created_at = datetime.fromisoformat(data["created_at"])
        agent.last_activity = datetime.fromisoformat(data["last_activity"])
        agent.state = data["state"]
        agent.memory = data["memory"]
        agent.routes = data["routes"]
        return agent