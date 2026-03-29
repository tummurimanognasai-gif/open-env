import requests
import json

# API endpoint
ENV_URL = "http://localhost:7860"

def pretty_print(title, data):
    print(f"\n{'='*50}")
    print(f"  {title}")
    print(f"{'='*50}")
    print(json.dumps(data, indent=2))

def test_easy_task():
    print("\n" + "="*60)
    print("  TESTING EASY TASK")
    print("="*60)
    
    # Reset to easy task
    print("\n1. Resetting environment...")
    obs = requests.post(f"{ENV_URL}/reset?task_id=easy").json()
    pretty_print("Initial State", obs)
    
    incident_id = obs['incidents'][0]['id']
    
    # Step 1: Prioritize
    print("\n2. Prioritizing incident...")
    action = {"command": "PRIORITIZE", "incident_id": incident_id, "value": "P1"}
    response = requests.post(f"{ENV_URL}/step", json=action).json()
    pretty_print("After Prioritize", response['observation'])
    print(f"Reward: {response['reward']}")
    
    # Step 2: Route
    print("\n3. Routing incident to team...")
    action = {"command": "ROUTE", "incident_id": incident_id, "value": "Backend"}
    response = requests.post(f"{ENV_URL}/step", json=action).json()
    pretty_print("After Route", response['observation'])
    print(f"Reward: {response['reward']}")
    
    # Step 3: Resolve
    print("\n4. Resolving incident...")
    action = {"command": "RESOLVE", "incident_id": incident_id, "value": None}
    response = requests.post(f"{ENV_URL}/step", json=action).json()
    pretty_print("After Resolve", response['observation'])
    print(f"Reward: {response['reward']}")
    print(f"Done: {response['done']}")

def test_medium_task():
    print("\n\n" + "="*60)
    print("  TESTING MEDIUM TASK (Multiple Incidents)")
    print("="*60)
    
    # Reset to medium task
    print("\n1. Resetting environment...")
    obs = requests.post(f"{ENV_URL}/reset?task_id=medium").json()
    pretty_print("Initial State (2 incidents)", obs)
    
    # Handle all incidents
    for incident in obs['incidents']:
        print(f"\n\nProcessing {incident['id']}...")
        incident_id = incident['id']
        
        # Prioritize
        action = {"command": "PRIORITIZE", "incident_id": incident_id, "value": "P1"}
        response = requests.post(f"{ENV_URL}/step", json=action).json()
        print(f"  ✓ Prioritized - Reward: {response['reward']}")
        
        # Route
        action = {"command": "ROUTE", "incident_id": incident_id, "value": "Backend"}
        response = requests.post(f"{ENV_URL}/step", json=action).json()
        print(f"  ✓ Routed - Reward: {response['reward']}")
        
        # Resolve
        action = {"command": "RESOLVE", "incident_id": incident_id, "value": None}
        response = requests.post(f"{ENV_URL}/step", json=action).json()
        print(f"  ✓ Resolved - Reward: {response['reward']}")
        print(f"  Task Complete: {response['done']}")

if __name__ == "__main__":
    test_easy_task()
    test_medium_task()
    print("\n\n" + "="*60)
    print("  ALL TESTS COMPLETED!")
    print("="*60 + "\n")
