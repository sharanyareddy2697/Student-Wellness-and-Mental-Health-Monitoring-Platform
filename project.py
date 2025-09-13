# Basic input, stores daily responses
import datetime

wellness_data = []

def daily_checkin():
    mood = input("How do you feel today (happy/sad/stressed/neutral)? ")
    sleep = input("How many hours did you sleep last night? ")
    activity = input("Did you exercise today (yes/no)? ")
    wellness_data.append({
        "date": datetime.date.today(),
        "mood": mood,
        "sleep": sleep,
        "activity": activity
    })

daily_checkin()