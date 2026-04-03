"""
Memory System
Long-term memory management for agents
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Any, Optional
from pathlib import Path


class MemorySystem:
    """
    Long-term memory system for agent data persistence
    
    Features:
    - Persistent storage of agent memories
    - Conversation history
    - Agent relationships
    - Performance metrics
    - Automatic cleanup of old memories
    """
    
    def __init__(self, storage_path: str = "/tmp/agent_memory"):
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(parents=True, exist_ok=True)
        self.memory_file = self.storage_path / "agent_memories.json"
        self.conversation_file = self.storage_path / "conversations.json"
        self.relationships_file = self.storage_path / "relationships.json"
        self.metrics_file = self.storage_path / "metrics.json"
        
        # Initialize storage files
        self._initialize_storage()
    
    def _initialize_storage(self):
        """Initialize storage files if they don't exist"""
        for file_path in [self.memory_file, self.conversation_file, 
                         self.relationships_file, self.metrics_file]:
            if not file_path.exists():
                self._save_json(file_path, {})
    
    def _load_json(self, file_path: Path) -> Dict[str, Any]:
        """Load JSON data from file"""
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}
    
    def _save_json(self, file_path: Path, data: Dict[str, Any]):
        """Save JSON data to file"""
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=2, default=str)
    
    def store_agent_memory(self, agent_id: str, memory_data: Dict[str, Any]):
        """Store agent memory data"""
        memories = self._load_json(self.memory_file)
        
        if agent_id not in memories:
            memories[agent_id] = {
                "created_at": datetime.now().isoformat(),
                "memories": {}
            }
        
        memories[agent_id]["memories"].update(memory_data)
        memories[agent_id]["last_updated"] = datetime.now().isoformat()
        
        self._save_json(self.memory_file, memories)
    
    def get_agent_memory(self, agent_id: str) -> Dict[str, Any]:
        """Retrieve agent memory data"""
        memories = self._load_json(self.memory_file)
        return memories.get(agent_id, {}).get("memories", {})
    
    def store_conversation(self, agent_id: str, prompt: str, response: str):
        """Store conversation history"""
        conversations = self._load_json(self.conversation_file)
        
        if agent_id not in conversations:
            conversations[agent_id] = []
        
        conversation_entry = {
            "timestamp": datetime.now().isoformat(),
            "prompt": prompt,
            "response": response
        }
        
        conversations[agent_id].append(conversation_entry)
        
        # Keep only last 100 conversations per agent
        if len(conversations[agent_id]) > 100:
            conversations[agent_id] = conversations[agent_id][-100:]
        
        self._save_json(self.conversation_file, conversations)
    
    def get_conversation_history(self, agent_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Get conversation history for an agent"""
        conversations = self._load_json(self.conversation_file)
        agent_conversations = conversations.get(agent_id, [])
        
        # Return last 'limit' conversations
        return agent_conversations[-limit:] if agent_conversations else []
    
    def store_relationship(self, parent_agent_id: str, child_agent_id: str, relationship_type: str = "parent-child"):
        """Store agent relationship"""
        relationships = self._load_json(self.relationships_file)
        
        if parent_agent_id not in relationships:
            relationships[parent_agent_id] = {
                "children": [],
                "relationships": {}
            }
        
        if child_agent_id not in relationships[parent_agent_id]["children"]:
            relationships[parent_agent_id]["children"].append(child_agent_id)
        
        relationships[parent_agent_id]["relationships"][child_agent_id] = {
            "type": relationship_type,
            "created_at": datetime.now().isoformat()
        }
        
        self._save_json(self.relationships_file, relationships)
    
    def get_agent_relationships(self, agent_id: str) -> Dict[str, Any]:
        """Get agent relationships"""
        relationships = self._load_json(self.relationships_file)
        return relationships.get(agent_id, {"children": [], "relationships": {}})
    
    def store_metric(self, agent_id: str, metric_name: str, value: Any):
        """Store performance metric"""
        metrics = self._load_json(self.metrics_file)
        
        if agent_id not in metrics:
            metrics[agent_id] = {}
        
        if metric_name not in metrics[agent_id]:
            metrics[agent_id][metric_name] = []
        
        metric_entry = {
            "timestamp": datetime.now().isoformat(),
            "value": value
        }
        
        metrics[agent_id][metric_name].append(metric_entry)
        
        # Keep only last 1000 metrics per agent per metric type
        if len(metrics[agent_id][metric_name]) > 1000:
            metrics[agent_id][metric_name] = metrics[agent_id][metric_name][-1000:]
        
        self._save_json(self.metrics_file, metrics)
    
    def get_metrics(self, agent_id: str) -> Dict[str, List[Dict[str, Any]]]:
        """Get performance metrics for an agent"""
        metrics = self._load_json(self.metrics_file)
        return metrics.get(agent_id, {})
    
    def get_all_agent_ids(self) -> List[str]:
        """Get all agent IDs that have stored data"""
        all_ids = set()
        
        # Check all storage files
        for file_path in [self.memory_file, self.conversation_file, 
                         self.relationships_file, self.metrics_file]:
            data = self._load_json(file_path)
            all_ids.update(data.keys())
        
        return list(all_ids)
    
    def cleanup_old_data(self, days_old: int = 30):
        """Clean up data older than specified days"""
        from datetime import timedelta
        
        cutoff_date = datetime.now() - timedelta(days=days_old)
        
        # Clean up conversations
        conversations = self._load_json(self.conversation_file)
        for agent_id, conv_list in conversations.items():
            conversations[agent_id] = [
                conv for conv in conv_list 
                if datetime.fromisoformat(conv["timestamp"]) > cutoff_date
            ]
        self._save_json(self.conversation_file, conversations)
        
        # Clean up metrics
        metrics = self._load_json(self.metrics_file)
        for agent_id, agent_metrics in metrics.items():
            for metric_name, metric_list in agent_metrics.items():
                metrics[agent_id][metric_name] = [
                    metric for metric in metric_list 
                    if datetime.fromisoformat(metric["timestamp"]) > cutoff_date
                ]
        self._save_json(self.metrics_file, metrics)
    
    def export_agent_data(self, agent_id: str) -> Dict[str, Any]:
        """Export all data for a specific agent"""
        return {
            "agent_id": agent_id,
            "memory": self.get_agent_memory(agent_id),
            "conversations": self.get_conversation_history(agent_id, limit=1000),
            "relationships": self.get_agent_relationships(agent_id),
            "metrics": self.get_metrics(agent_id),
            "exported_at": datetime.now().isoformat()
        }
    
    def get_memory_stats(self) -> Dict[str, Any]:
        """Get memory system statistics"""
        stats = {
            "total_agents": len(self.get_all_agent_ids()),
            "storage_path": str(self.storage_path),
            "files": {}
        }
        
        # Get file sizes
        for file_path in [self.memory_file, self.conversation_file, 
                         self.relationships_file, self.metrics_file]:
            if file_path.exists():
                stats["files"][file_path.name] = {
                    "size_bytes": file_path.stat().st_size,
                    "entries": len(self._load_json(file_path))
                }
        
        return stats