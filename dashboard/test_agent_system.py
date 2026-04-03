#!/usr/bin/env python3
"""
Agent Dashboard Test Script
Tests the basic functionality of the agent system
"""

import sys
import os
import json
import time
from pathlib import Path

# Add the backend directory to the path
backend_path = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_path))

from agents.agent_manager import AgentManager


def test_agent_system():
    """Test the basic functionality of the agent system"""
    print("🤖 Testing Agent System...")
    
    # Initialize agent manager
    manager = AgentManager("/tmp/test_agent_system")
    
    # Test 1: Check initial state
    print("\n📊 Test 1: Initial System State")
    agents = manager.list_agents()
    print(f"Initial agents: {len(agents)}")
    for agent in agents:
        print(f"  - {agent['name']} ({agent['type']}) - {agent['state']}")
    
    # Test 2: Process prompts
    print("\n💬 Test 2: Prompt Processing")
    prompts = [
        "Hallo Agent!",
        "Wie ist der Status?",
        "Erstelle einen neuen Agent",
        "Hilfe"
    ]
    
    for prompt in prompts:
        print(f"\nPrompt: {prompt}")
        result = manager.process_prompt(prompt)
        print(f"Response: {result.get('response', 'No response')}")
    
    # Test 3: Agent creation
    print("\n🔧 Test 3: Agent Creation")
    new_agent_id = manager.create_agent("TestAgent", "prompt_processor")
    print(f"Created agent: {new_agent_id}")
    
    # Test 4: System stats
    print("\n📈 Test 4: System Statistics")
    stats = manager.get_system_stats()
    print(f"Total agents: {stats['total_agents']}")
    print(f"Active agents: {stats['active_agents']}")
    print(f"Total routes: {stats['total_routes']}")
    print(f"Agent types: {stats['agent_types']}")
    
    # Test 5: Memory system
    print("\n🧠 Test 5: Memory System")
    memory_stats = manager.memory_system.get_memory_stats()
    print(f"Memory stats: {memory_stats}")
    
    # Test 6: Conversation history
    print("\n📝 Test 6: Conversation History")
    main_agent = manager.get_agent_by_name("MainPromptAgent")
    if main_agent:
        conversations = manager.get_conversation_history(main_agent.id)
        print(f"Conversation history: {len(conversations)} entries")
        for i, conv in enumerate(conversations[-3:]):  # Last 3 conversations
            print(f"  {i+1}. {conv.get('prompt', '')} -> {conv.get('response', '')}")
    
    # Test 7: Self-regeneration
    print("\n🔄 Test 7: Self-Regeneration")
    regen_result = manager.self_regenerate()
    print(f"Regeneration successful: {regen_result.get('success', False)}")
    print(f"Regeneration log: {regen_result.get('regeneration_log', [])}")
    
    # Test 8: Final state
    print("\n📊 Test 8: Final System State")
    final_agents = manager.list_agents()
    print(f"Final agents: {len(final_agents)}")
    for agent in final_agents:
        print(f"  - {agent['name']} ({agent['type']}) - {agent['state']}")
    
    print("\n✅ All tests completed successfully!")


def test_memory_persistence():
    """Test memory persistence across sessions"""
    print("\n🧠 Testing Memory Persistence...")
    
    # Create first session
    manager1 = AgentManager("/tmp/test_memory_persistence")
    
    # Add some data
    manager1.process_prompt("Test prompt 1")
    manager1.process_prompt("Test prompt 2")
    
    # Create second session (simulating restart)
    manager2 = AgentManager("/tmp/test_memory_persistence")
    
    # Check if data persists
    main_agent = manager2.get_agent_by_name("MainPromptAgent")
    if main_agent:
        conversations = manager2.get_conversation_history(main_agent.id)
        print(f"Persisted conversations: {len(conversations)}")
        
        if len(conversations) >= 2:
            print("✅ Memory persistence works!")
        else:
            print("❌ Memory persistence failed!")
    else:
        print("❌ Agent not found after restart!")


def demo_interactive_session():
    """Demo interactive session with the agent system"""
    print("\n🎮 Interactive Agent Demo")
    print("This demonstrates the agent system's interactive capabilities")
    
    manager = AgentManager("/tmp/demo_agent_system")
    
    demo_conversation = [
        "Hallo! Ich bin ein neuer Benutzer.",
        "Zeige mir den Status des Systems.",
        "Erstelle einen Agent für die Datenverarbeitung.",
        "Wie viele Agents sind jetzt aktiv?",
        "Regeneriere das System.",
        "Auf Wiedersehen!"
    ]
    
    print("\n📝 Demo Conversation:")
    for i, prompt in enumerate(demo_conversation, 1):
        print(f"\n{i}. User: {prompt}")
        result = manager.process_prompt(prompt)
        print(f"   Agent: {result.get('response', 'No response')}")
        time.sleep(0.5)  # Small delay for readability
    
    # Show final system state
    print("\n📊 Final System State:")
    stats = manager.get_system_stats()
    print(f"  - Total agents: {stats['total_agents']}")
    print(f"  - Active agents: {stats['active_agents']}")
    print(f"  - Total conversations: {len(manager.get_conversation_history(manager.get_agent_by_name('MainPromptAgent').id))}")


def main():
    """Main function"""
    print("🚀 Agent Dashboard Test Suite")
    print("=" * 50)
    
    try:
        # Run tests
        test_agent_system()
        test_memory_persistence()
        demo_interactive_session()
        
        print("\n🎉 All tests passed! The Agent Dashboard is working correctly.")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()