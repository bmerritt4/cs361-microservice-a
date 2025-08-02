from flask import Flask, request, jsonify
from utils import check_conflicts, suggest_time_slots, expand_recurring_events

app = Flask(__name__)

@app.route('/api/check_schedule', methods=['POST'])
def check_schedule():
    data = request.get_json()

    current_schedule = data.get("current_schedule", [])
    new_event = data.get("new_event", {})

    # Expand recurring events
    full_schedule = expand_recurring_events(current_schedule)

    # Step 1: Conflict check
    conflicts, overlapping = check_conflicts(full_schedule, new_event)

    # Step 2: Suggest slots if no conflict
    suggestions = []
    if not conflicts:
        preferred_ranges = new_event.get("preferred_ranges", [])
        duration = new_event.get("duration_minutes", 60)
        suggestions = suggest_time_slots(full_schedule, preferred_ranges, duration)

    return jsonify({
        "conflicts": conflicts,
        "overlapping_events": overlapping,
        "suggested_slots": suggestions
    })

if __name__ == '__main__':
    app.run(debug=True)
