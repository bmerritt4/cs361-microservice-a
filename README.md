# Schedule Conflict Microservice

This microservice is designed to analyze user schedules for potential conflicts and suggest optimal time slots for new events. It supports:
- Conflict detection – Checks whether a new event overlaps with existing events in the schedule.
- Time slot suggestions – If no conflict exists, suggests up to three available time slots that match the user's preferred time ranges.
- Recurring event support – Expands weekly recurring events for 12 weeks and evaluates them for conflicts.

It communicates with other programs over a REST API, exchanging JSON requests and responses. Your main program can call this microservice to validate scheduling operations without having to implement complex conflict detection itself.

## Communication Contract

## How to REQUEST Data

**Endpoint**: `POST /api/check_schedule`  
**URL**: `http://localhost:5000/api/check_schedule`  
**Content-Type**: `application/json`

### Request Format
Send a JSON object with your current schedule and the new event to check:

```json
{
  "current_schedule": [
    {
      "event_name": "Team Meeting",
      "start": "2023-11-20T08:00:00Z",
      "end": "2023-11-20T09:00:00Z",
      "recurrence": "weekly"
    }
  ],
  "new_event": {
    "event_name": "Interview",
    "start": "2023-11-20T09:00:00Z",
    "duration_minutes": 60,
    "preferred_ranges": [["2023-11-20T09:00:00Z", "2023-11-20T17:00:00Z"]],
    "recurrence": null
  }
}
```

### Example Request Code
```python
import requests
import json

# Prepare your data
data = {
    "current_schedule": [
        {
            "event_name": "Existing Meeting",
            "start": "2023-11-20T09:00:00Z",
            "end": "2023-11-20T10:00:00Z"
        }
    ],
    "new_event": {
        "event_name": "New Event",
        "start": "2023-11-20T14:00:00Z",
        "duration_minutes": 60,
        "preferred_ranges": [["2023-11-20T09:00:00Z", "2023-11-20T17:00:00Z"]],
        "recurrence": null
    }
}

# Make the request
response = requests.post(
    "http://localhost:5000/api/check_schedule",
    json=data,
    headers={"Content-Type": "application/json"}
)
```

## How to RECEIVE Data

The microservice returns a JSON response with conflict status and suggestions.

### Response Format
```json
{
  "conflicts": false,
  "overlapping_events": [],
  "suggested_slots": [
    {"start": "2023-11-20T14:00:00+00:00", "score": 1.0},
    {"start": "2023-11-20T14:15:00+00:00", "score": 1.0},
    {"start": "2023-11-20T14:30:00+00:00", "score": 1.0}
  ]
}
```

### Example Response Handling Code
```python
# Process the response
if response.status_code == 200:
    result = response.json()
    
    if result["conflicts"]:
        print("Conflict detected!")
        for event in result["overlapping_events"]:
            print(f"Conflicts with: {event['event_name']}")
            print(f"  Time: {event['start']} to {event['end']}")
    else:
        print("No conflicts found.")
        for slot in result["suggested_slots"]:
            print(f"Suggested time: {slot['start']} (score: {slot['score']})")
else:
    print(f"Error: HTTP {response.status_code}")
```

## UML Sequence Diagram

```
Your Program          HTTP                Microservice           Utils Module
     |                 |                       |                      |
     |   POST request  |                       |                      |
     |---------------->|                       |                      |
     |                 |   parse JSON data     |                      |
     |                 |---------------------> |                      |
     |                 |                       |  expand_recurring()  |
     |                 |                       |--------------------->|
     |                 |                       |   expanded_schedule  |
     |                 |                       |<---------------------|
     |                 |                       |  check_conflicts()   |
     |                 |                       |--------------------->|
     |                 |                       | conflicts, overlaps  |
     |                 |                       |<---------------------|
     |                 |                       | suggest_time_slots() |
     |                 |                       |--------------------->|
     |                 |                       |    suggestions       |
     |                 |                       |<---------------------|
     |                 |   JSON response       |                      |
     |    response     |<--------------------- |                      |
     |<----------------|                       |                      |
```

### Required Parameters
- `current_schedule`: Array of existing events
- `new_event`: Object containing the event to schedule
- `new_event.duration_minutes`: Integer (required)
- `new_event.preferred_ranges`: Array of [start, end] time pairs

### Response Fields
- `conflicts`: Boolean indicating if conflicts exist
- `overlapping_events`: Array of conflicting events (if any)
- `suggested_slots`: Array of up to 3 suggested time slots with scores

---

Run `python app.py` to start the microservice on localhost:5000. Requires Flask, requests, and python-dateutil (install with `pip install -r requirements.txt`).