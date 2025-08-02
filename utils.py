from datetime import datetime, timedelta
import dateutil.parser

def parse_time(tstr):
    return dateutil.parser.parse(tstr)

def check_conflicts(schedule, new_event):
    new_start = parse_time(new_event["start"])
    new_end = new_start + timedelta(minutes=new_event["duration_minutes"])
    overlapping = []

    for event in schedule:
        start = parse_time(event["start"])
        end = parse_time(event["end"])
        if max(start, new_start) < min(end, new_end):
            overlapping.append(event)

    return len(overlapping) > 0, overlapping

def suggest_time_slots(schedule, preferred_ranges, duration_minutes):
    suggestions = []
    schedule_ranges = sorted(
        [(parse_time(ev["start"]), parse_time(ev["end"])) for ev in schedule],
        key=lambda x: x[0]
    )

    for pr_start_str, pr_end_str in preferred_ranges:
        pr_start = parse_time(pr_start_str)
        pr_end = parse_time(pr_end_str)
        cursor = pr_start

        while cursor + timedelta(minutes=duration_minutes) <= pr_end:
            slot_ok = True
            for busy_start, busy_end in schedule_ranges:
                if max(cursor, busy_start) < min(cursor + timedelta(minutes=duration_minutes), busy_end):
                    slot_ok = False
                    break

            if slot_ok:
                score = 1.0  # Placeholder for smarter scoring
                suggestions.append({
                    "start": cursor.isoformat(),
                    "score": round(score, 2)
                })
                if len(suggestions) == 3:
                    break
            cursor += timedelta(minutes=15)

    return suggestions

def expand_recurring_events(events):
    expanded = []
    for ev in events:
        if ev.get("recurrence") == "weekly":
            start = parse_time(ev["start"])
            end = parse_time(ev["end"])
            for i in range(12):
                offset = timedelta(weeks=i)
                expanded.append({
                    "event_name": ev["event_name"],
                    "start": (start + offset).isoformat(),
                    "end": (end + offset).isoformat()
                })
        else:
            expanded.append(ev)
    return expanded
