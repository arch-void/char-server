from datetime import datetime

def get_period_of_day(hour):
    """Return the period of day based on the hour."""
    if 6 <= hour < 12:
        return "morning"
    elif 12 <= hour < 18:
        return "afternoon"
    elif 18 <= hour < 24:
        return "evening"
    else:
        return "night"

def get_humanized_time():
    """Display current time in a humanized format."""
    now = datetime.now()
    
    # Get time components
    hour = now.hour
    minute = now.minute
    
    # Format time as HH:MM
    time_str = f"{hour:02d}:{minute:02d}"
    
    # Get period of day
    period = get_period_of_day(hour)
    
    
    humanized_time = f"It's {time_str} in the {period}"
    # Create humanized message

    print(humanized_time)
    return humanized_time