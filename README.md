# Smarter Candidate Detail Check

A Streamlit app where a talking 2D avatar asks candidates for their details, checks each answer and saves them in a SQLite database.

## Features
- Asks one question at a time, with voice and animation
- Asks again when an answer is missing, wrong or incomplete
- Admin page, protected by a password, to add, edit and delete questions and view saved answers
- Checks address PIN codes using a local India Post file
- Uses no external APIs

## Setup
1. Install the requirement:
   ```
   pip install -r requirements.txt
   ```
2. Download the All India Pincode Directory CSV from
   https://www.data.gov.in/catalog/all-india-pincode-directory
   Save it as `pincode.csv` in the project folder.
3. Create a folder named `.streamlit`, and inside it a file named `secrets.toml`:
   ```
   admin_password = "your-password"
   ```
4. Run the app:
   ```
   streamlit run app.py
   ```

The database (`database.db`) is created automatically.

## Files
- `app.py`: interview and admin screens
- `backend.py`: answer checks and database
- `frontend.py`: avatar animation and voice

