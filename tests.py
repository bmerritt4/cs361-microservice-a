#!/usr/bin/env python3
"""
Test Program for Schedule Conflict Microservice
Demonstrates how to request and receive data from the microservice
"""

import requests
import json
from datetime import datetime

def test_microservice():
    """Test the schedule conflict microservice with various scenarios"""
    
    base_url = "http://localhost:5000/api/check_schedule"
    headers = {"Content-Type": "application/json"}
    
    print("=" * 60)
    print("SCHEDULE CONFLICT MICROSERVICE TEST PROGRAM")
    print("=" * 60)
    
    # Test Case 1: No Conflicts - Should suggest time slots
    print("\n📅 TEST 1: No Conflicts (Empty Schedule)")
    print("-" * 40)
    
    test_data_1 = {
        "current_schedule": [],
        "new_event": {
            "event_name": "Team Meeting",
            "start": "2023-11-20T14:00:00Z",
            "duration_minutes": 60,
            "preferred_ranges": [["2023-11-20T09:00:00Z", "2023-11-20T17:00:00Z"]],
            "recurrence": None
        }
    }
    
    print(f"REQUEST: POST {base_url}")
    print(f"PAYLOAD: {json.dumps(test_data_1, indent=2)}")
    
    try:
        response = requests.post(base_url, json=test_data_1, headers=headers)
        print(f"\nRESPONSE STATUS: {response.status_code}")
        print(f"RESPONSE DATA: {json.dumps(response.json(), indent=2)}")
        
        result = response.json()
        if not result['conflicts']:
            print("✅ SUCCESS: No conflicts detected, time slots suggested")
        else:
            print("❌ UNEXPECTED: Conflicts found in empty schedule")
            
    except Exception as e:
        print(f"❌ ERROR: {e}")
    
    # Test Case 2: Conflict Detection
    print("\n\n⚠️  TEST 2: Conflict Detection")
    print("-" * 40)
    
    test_data_2 = {
        "current_schedule": [
            {
                "event_name": "Existing Meeting",
                "start": "2023-11-20T09:00:00Z",
                "end": "2023-11-20T11:00:00Z"
            }
        ],
        "new_event": {
            "event_name": "New Interview",
            "start": "2023-11-20T10:00:00Z",
            "duration_minutes": 90,
            "preferred_ranges": [["2023-11-20T09:00:00Z", "2023-11-20T17:00:00Z"]],
            "recurrence": None
        }
    }
    
    print(f"REQUEST: POST {base_url}")
    print(f"PAYLOAD: {json.dumps(test_data_2, indent=2)}")
    
    try:
        response = requests.post(base_url, json=test_data_2, headers=headers)
        print(f"\nRESPONSE STATUS: {response.status_code}")
        print(f"RESPONSE DATA: {json.dumps(response.json(), indent=2)}")
        
        result = response.json()
        if result['conflicts']:
            print("✅ SUCCESS: Conflict correctly detected")
            print(f"   Overlapping with: {result['overlapping_events'][0]['event_name']}")
        else:
            print("❌ UNEXPECTED: No conflict detected when there should be one")
            
    except Exception as e:
        print(f"❌ ERROR: {e}")
    
    # Test Case 3: Recurring Events
    print("\n\n🔄 TEST 3: Recurring Event Conflict")
    print("-" * 40)
    
    test_data_3 = {
        "current_schedule": [
            {
                "event_name": "Weekly Standup",
                "start": "2023-11-20T09:00:00Z",
                "end": "2023-11-20T10:00:00Z",
                "recurrence": "weekly"
            }
        ],
        "new_event": {
            "event_name": "One-time Meeting",
            "start": "2023-11-27T09:30:00Z",
            "duration_minutes": 60,
            "preferred_ranges": [["2023-11-27T09:00:00Z", "2023-11-27T17:00:00Z"]],
            "recurrence": None
        }
    }
    
    print(f"REQUEST: POST {base_url}")
    print(f"PAYLOAD: {json.dumps(test_data_3, indent=2)}")
    
    try:
        response = requests.post(base_url, json=test_data_3, headers=headers)
        print(f"\nRESPONSE STATUS: {response.status_code}")
        print(f"RESPONSE DATA: {json.dumps(response.json(), indent=2)}")
        
        result = response.json()
        if result['conflicts']:
            print("✅ SUCCESS: Recurring event conflict correctly detected")
            print(f"   Conflicts with recurring: {result['overlapping_events'][0]['event_name']}")
        else:
            print("❌ UNEXPECTED: Recurring event conflict not detected")
            
    except Exception as e:
        print(f"❌ ERROR: {e}")
    
    print("\n" + "=" * 60)
    print("TEST PROGRAM COMPLETED")
    print("=" * 60)

if __name__ == "__main__":
    print("Starting microservice test...")
    print("Make sure your Flask server is running on http://localhost:5000")
    print("Press Enter to continue or Ctrl+C to exit...")
    input()
    
    test_microservice()