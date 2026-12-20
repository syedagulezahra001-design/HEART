# Student Performance Prediction App

A beginner-friendly Streamlit project that estimates a student's final score from study habits, attendance, and previous scores.

## Project files
- `app.py` — Streamlit application and machine-learning model
- `student_performance.csv` — small illustrative sample dataset
- `requirements.txt` — Python packages needed to run the app

## Run on your computer
1. Install Python 3.10 or newer.
2. Extract this project ZIP.
3. Open a terminal in the project folder.
4. Create and activate a virtual environment (recommended):

   **Windows**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

5. Install packages:
   ```bash
   pip install -r requirements.txt
   ```
6. Start the app:
   ```bash
   streamlit run app.py
   ```

Streamlit will open the app in your browser.

## Upload to GitHub
1. Sign in to GitHub and create a new repository, for example `student-performance-prediction`.
2. Upload `app.py`, `student_performance.csv`, `requirements.txt`, and `README.md` to the repository.
3. Keep the repository public if you want the easiest deployment setup.

You can also use Git from the project folder:
```bash
git init
git add .
git commit -m "Add student performance prediction app"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/student-performance-prediction.git
git push -u origin main
```
Replace `YOUR-USERNAME` with your GitHub username.

## Deploy with Streamlit Community Cloud
1. Sign in at https://share.streamlit.io/ using GitHub.
2. Choose **Create app** and select your repository.
3. Set the main file path to `app.py`.
4. Deploy. Streamlit Cloud installs packages from `requirements.txt`.

## Important note
The included CSV is a tiny illustrative dataset created for learning and testing. The model is trained on only 20 sample rows and is not validated for real-world use. Replace it with a larger, representative, ethically collected dataset before drawing conclusions about actual students.
