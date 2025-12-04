import re
from sqlalchemy.orm import Session
from sqlalchemy.sql import func
from sqlalchemy.dialects.mysql import insert
import models

# Import tools
from . import weather_agent
from . import wikipedia_agent
from . import event_agent 
from . import navigation_agent

CAMPUS_LAT = 14.444
CAMPUS_LNG = 75.903

def format_time_and_distance(seconds, meters):
    minutes = round(seconds / 60)
    km = round(meters / 1000, 1)
    return f"{km} km, {minutes} min walk"

def log_unanswered_query(db: Session, question: str):
    try:
        stmt = insert(models.UnansweredQuery).values(
            question_text=question, ask_count=1
        ).on_duplicate_key_update(
            ask_count=models.UnansweredQuery.ask_count + 1,
            last_asked_at=func.now()
        )
        db.execute(stmt)
        db.commit()
    except Exception:
        db.rollback()

# --- MAIN AGENT FUNCTION ---
# Returns a Dict: { "text": str, "action": str|None, "data": dict|None }
def get_support_response(db: Session, message: str) -> dict:
    msg_lower = message.lower()
    
    # --- 1. INTENT: NAVIGATION ---
    if " to " in msg_lower or "from " in msg_lower or "distance" in msg_lower:
        # (Using the simple logic for brevity, assume you have extract_locations helper)
        # For this demo, let's look for the keywords directly to be safe
        location_keywords = ["admin block", "main gate", "canteen", "central library", "cse block", "ece block"]
        found_locations = [kw for kw in location_keywords if kw in msg_lower]

        if len(found_locations) >= 2:
            origin = found_locations[0].title()
            destination = found_locations[1].title()
            
            route_info = navigation_agent.get_simple_route_info(db, origin, destination)
            if route_info:
                time_dist = format_time_and_distance(route_info['duration'], route_info['distance'])
                return {
                    "text": f"The route from {origin} to {destination} is {time_dist}. Would you like to see it on the map?",
                    "action": "navigate",
                    "data": { "destination": destination }
                }

    # --- 2. INTENT: EVENTS ---
    if "event" in msg_lower or "fest" in msg_lower:
        # VVV CALL THE CORRECT FUNCTION VVV
        events = event_agent.get_all_events(db, category=None, sort_by='date')
        if events:
            next_event = events[0]
            return {
                "text": f"The next event is '{next_event.title}' on {next_event.event_date}. Venue: {next_event.location.name if next_event.location else 'Online'}.",
                "action": "view_events",
                "data": {}
            }
        return {"text": "No upcoming events found.", "action": None}

    # --- 3. INTENT: WEATHER ---
    if re.search(r'\b(weather|temperature|hot|cold|rain)\b', msg_lower):
        text = weather_agent.get_current_weather(CAMPUS_LAT, CAMPUS_LNG)
        return {"text": text, "action": None}

    # --- 4. FALLBACK ---
    # Check DB FAQs
    faq = db.query(models.FAQ).filter(models.FAQ.question.like(f"%{message}%")).first()
    if faq:
         return {"text": faq.answer, "action": None}

    log_unanswered_query(db, message)
    return {
        "text": "I'm sorry, I don't have that info. I've logged your question for the admin.",
        "action": None
    }