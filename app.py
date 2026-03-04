from flask import Flask, render_template
import pandas as pd
import json

# ---------------------------------------------------
# Application Initialization
# ---------------------------------------------------

app = Flask(__name__)

# ---------------------------------------------------
# Load Dataset
# ---------------------------------------------------

DATA_FILE = "dataset.csv"
data = pd.read_csv(DATA_FILE)

# ---------------------------------------------------
# Helper Functions
# ---------------------------------------------------

def get_summary_metrics():
    """Calculate overall platform statistics"""

    total_students = len(data)

    avg_quiz_score = round(data["Quiz_Score"].mean(), 2)

    completion_rate = round(
        (data["Completion"] == "Completed").mean() * 100,
        2
    )

    return total_students, avg_quiz_score, completion_rate


def get_course_performance():
    """Average quiz score per course"""

    course_scores = data.groupby("Course")["Quiz_Score"].mean()

    labels = json.dumps(list(course_scores.index))
    values = json.dumps(list(course_scores.values))

    return labels, values


def get_completion_stats():
    """Course completion distribution"""

    completed = int((data["Completion"] == "Completed").sum())
    not_completed = int((data["Completion"] == "Not Completed").sum())

    labels = json.dumps(["Completed", "Not Completed"])
    values = json.dumps([completed, not_completed])

    return labels, values


def get_learning_analysis():
    """Learning time vs quiz score"""

    time_spent = json.dumps(list(data["Time_Spent"]))
    quiz_scores = json.dumps(list(data["Quiz_Score"]))

    return time_spent, quiz_scores


def get_top_students():
    """Top 5 performing students"""

    top_students = data.sort_values(
        by="Quiz_Score",
        ascending=False
    ).head(5)

    return top_students.to_dict(orient="records")


# ---------------------------------------------------
# Routes
# ---------------------------------------------------

@app.route("/")
def home():
    """Home page with summary statistics"""

    total_students, avg_score, completion_rate = get_summary_metrics()

    return render_template(
        "index.html",
        total_students=total_students,
        avg_score=avg_score,
        completion_rate=completion_rate
    )


@app.route("/dashboard")
def dashboard():
    """Analytics dashboard"""

    labels, values = get_course_performance()

    completion_labels, completion_values = get_completion_stats()

    time_spent, quiz_scores = get_learning_analysis()

    top_students = get_top_students()

    return render_template(
        "dashboard.html",
        labels=labels,
        values=values,
        completion_labels=completion_labels,
        completion_values=completion_values,
        time_spent=time_spent,
        quiz_scores=quiz_scores,
        top_students=top_students
    )


# ---------------------------------------------------
# Application Entry Point
# ---------------------------------------------------

if __name__ == "__main__":
    app.run(debug=True)