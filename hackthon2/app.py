from flask import Flask, render_template, request
import datetime
import random

app = Flask(__name__)

# Student Data
students = {
    "S001": {
        "name": "Kiranmai Das",
        "interests": ["AI", "Python", "Data Science"],
        "attendance": []
    }
}

# Timetable
timetable = {
    "09:00": "Math",
    "10:00": "Physics",
    "11:00": "FREE",
    "12:00": "Chemistry",
    "14:00": "FREE"
}

# Get current class
def get_current_slot():
    current_time = datetime.datetime.now().strftime("%H:%M")

    for time_slot, subject in timetable.items():
        if current_time <= time_slot:
            return time_slot, subject

    return None, "Day Over"

# Suggest activity
def suggest_activity(student_id):
    interests = students[student_id]["interests"]

    activities = {
        "AI": ["Watch ML video", "Practice TensorFlow"],
        "Python": ["Solve coding problems", "Build mini project"],
        "Data Science": ["Analyze dataset", "Learn Pandas"]
    }

    interest = random.choice(interests)
    return random.choice(activities.get(interest, ["Read something useful"]))

# Main route
@app.route("/", methods=["GET", "POST"])
def index():
    student_id = "S001"
    message = ""
    activity = ""

    time_slot, subject = get_current_slot()

    if request.method == "POST":
        students[student_id]["attendance"].append({
            "time": time_slot,
            "class": subject,
            "status": "Present"
        })

        message = f"Attendance marked for {subject}"

        if subject == "FREE":
            activity = suggest_activity(student_id)

    return render_template(
        "index.html",
        name=students[student_id]["name"],
        subject=subject,
        time_slot=time_slot,
        message=message,
        activity=activity
    )

if __name__ == "__main__":
    app.run(debug=True)