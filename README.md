# Library Fine and Due-Date Calculator

A beginner-friendly website made with Python Flask, HTML and CSS.

## Requirements
- Python 3.9+
- Flask

## Run the project
1. Extract the ZIP file.
2. Open a terminal inside the project folder.
3. Install Flask:
   `pip install -r requirements.txt`
4. Start the website:
   `python app.py`
5. Open this address in your browser:
   `http://127.0.0.1:5000`

## Customize library rules
Open `app.py` and change:
- `LOAN_PERIOD_DAYS = 14`
- `FINE_PER_DAY = 5`

The calculator counts overdue days after the due date. Returning the book on the due date does not incur a fine.
