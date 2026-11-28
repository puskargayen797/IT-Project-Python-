from datetime import date, timedelta
from flask import Flask, render_template, request

app = Flask(__name__)

# You can change these values according to your library rules.
LOAN_PERIOD_DAYS = 14
FINE_PER_DAY = 5  # Fine in Indian Rupees (₹)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        try:
            issue_date = date.fromisoformat(request.form["issue_date"])
            return_date = date.fromisoformat(request.form["return_date"])

            if return_date < issue_date:
                error = "Return date cannot be earlier than the issue date."
            else:
                due_date = issue_date + timedelta(days=LOAN_PERIOD_DAYS)
                overdue_days = max(0, (return_date - due_date).days)
                fine = overdue_days * FINE_PER_DAY

                result = {
                    "issue_date": issue_date.strftime("%d %B %Y"),
                    "due_date": due_date.strftime("%d %B %Y"),
                    "return_date": return_date.strftime("%d %B %Y"),
                    "overdue_days": overdue_days,
                    "fine": fine,
                    "status": "Returned on time" if overdue_days == 0 else "Returned late"
                }
        except (ValueError, KeyError):
            error = "Please enter valid issue and return dates."

    return render_template(
        "index.html",
        result=result,
        error=error,
        loan_period=LOAN_PERIOD_DAYS,
        fine_per_day=FINE_PER_DAY
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=5000,debug=True)