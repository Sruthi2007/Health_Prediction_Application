from flask import Flask, render_template, request, redirect
from datetime import datetime, date
import re
from groq import Groq
import pyodbc
import joblib
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

app = Flask(__name__)


conn = pyodbc.connect(
        'DRIVER={SQL Server};'
        'SERVER=localhost\SQLEXPRESS;'
        'DATABASE=HealthPredictionDB;'
        'Trusted_Connection=yes;'   
    )


cursor = conn.cursor()  

health_model = joblib.load("health_model.pkl")

@app.route('/')
def home():

    cursor.execute("SELECT * FROM Patients")

    rows = cursor.fetchall()

    patients = []

    for row in rows:

        patients.append({
            "Id": row.Id,
            "FullName": row.FullName,
            "Email": row.Email,
            "Glucose": row.Glucose,
            "Haemoglobin": row.Haemoglobin,
            "Cholesterol": row.Cholesterol,
            "Prediction": row.Prediction,
            "Remarks": row.Remarks
        })

    return render_template(
        "index.html",
        patients=patients
    )
@app.route('/add', methods=['GET', 'POST'])
def add_patient():

    if request.method == 'POST':

        fullname = request.form['fullname']

        dob = request.form['dob']
        dob_date = datetime.strptime(dob, "%Y-%m-%d").date()

        if dob_date > date.today():
            return "Date of Birth cannot be in the future.", 400

        email = request.form['email']

        email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

        if not re.match(email_pattern, email):
            return "Invalid Email Address", 400

        try:
            glucose = float(request.form['glucose'])
            haemoglobin = float(request.form['haemoglobin'])
            cholesterol = float(request.form['cholesterol'])

        except ValueError:
            return "Invalid input for health metrics", 400

        if glucose < 0 or haemoglobin < 0 or cholesterol < 0:
            return "Health metrics cannot be negative", 400

        # ML Prediction

        prediction = health_model.predict([
            [
                glucose,
                haemoglobin,
                cholesterol
            ]
        ])[0]

        # Generate AI Remark

        try:

            prompt = f"""
            A patient's health risk prediction is:

            {prediction}

            Generate a short professional medical remark.

            Maximum 20 words.
            """

            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            remarks = response.choices[0].message.content.strip()

        except Exception as e:

            print("Groq Error:", e)

            remarks = prediction

        cursor.execute("""
            INSERT INTO Patients
            (
                FullName,
                DateOfBirth,
                Email,
                Glucose,
                Haemoglobin,
                Cholesterol,
                Prediction,
                Remarks
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            fullname,
            dob,
            email,
            glucose,
            haemoglobin,
            cholesterol,
            prediction,
            remarks
        ))

        conn.commit()

        return redirect('/')

    return render_template(
        'add_patient.html',
        today=date.today().isoformat()
    )

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_patient(id):

    if request.method == 'POST':

        fullname = request.form['fullname']
        email = request.form['email']

        glucose = float(request.form['glucose'])
        haemoglobin = float(request.form['haemoglobin'])
        cholesterol = float(request.form['cholesterol'])

        # ML Prediction

        prediction = health_model.predict([
            [
                glucose,
                haemoglobin,
                cholesterol
            ]
        ])[0]

        # AI Remark

        try:

            prompt = f"""
            A patient's health risk prediction is:

            {prediction}

            Generate a short professional medical remark.

            Maximum 20 words.
            """

            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            remarks = response.choices[0].message.content.strip()

        except Exception as e:

            print("Groq Error:", e)

            remarks = prediction

        cursor.execute("""
            UPDATE Patients
            SET
                FullName=?,
                Email=?,
                Glucose=?,
                Haemoglobin=?,
                Cholesterol=?,
                Prediction=?,
                Remarks=?
            WHERE Id=?
        """,
        (
            fullname,
            email,
            glucose,
            haemoglobin,
            cholesterol,
            prediction,
            remarks,
            id
        ))

        conn.commit()

        return redirect('/')

    # GET Request

    cursor.execute(
        "SELECT * FROM Patients WHERE Id=?",
        (id,)
    )

    row = cursor.fetchone()

    patient = {
        "Id": row.Id,
        "FullName": row.FullName,
        "Email": row.Email,
        "Glucose": row.Glucose,
        "Haemoglobin": row.Haemoglobin,
        "Cholesterol": row.Cholesterol
    }

    return render_template(
        'edit_patient.html',
        patient=patient
    )

@app.route('/delete/<int:id>')
def delete_patient(id):

    cursor.execute(
        "DELETE FROM Patients WHERE Id=?",
        (id,)
    )

    conn.commit()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)