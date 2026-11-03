# SnapClass — AI Intelligent Attendance System

SnapClass is a smart attendance management project I built using Python and Streamlit. The idea is to make classroom attendance easier by recognizing students from classroom photos and keeping attendance records organized for both teachers and students.

## Features

- **Face-based student registration and login** using a camera image.
- **Classroom attendance from photos** — teachers can capture or upload multiple images and review the recognized students.
- **Teacher dashboard** to create subjects, take attendance, and view previous attendance records.
- **Student dashboard** to enroll in subjects and check attendance history.
- **Subject sharing** through a joining code and QR code.
- **Supabase database** to store student profiles, subjects, enrollments, and attendance records.
- **Voice recognition experiments** using speaker embeddings (work in progress).

## Tech Stack

- **Language:** Python
- **Frontend:** Streamlit
- **Face Recognition:** dlib, face_recognition_models, NumPy
- **Machine Learning:** scikit-learn (Linear SVM)
- **Database:** Supabase
- **Other Libraries:** Pandas, Pillow, bcrypt, Segno, Librosa, Resemblyzer

## How It Works

1. A student registers by capturing a face photo. The application creates a face embedding and saves it with their profile.
2. A teacher creates a subject and shares its joining code with students.
3. Students enroll in the subject using the code.
4. For attendance, the teacher uploads or captures classroom photos.
5. The system detects faces using **dlib**, generates **128-dimensional face embeddings**, and uses a **linear SVM** with a distance check to identify students.
6. The teacher reviews the results and confirms them before attendance is saved in **Supabase**.

## Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/saksham2806/AI-Intelligent-Attendance-System.git
cd AI-Intelligent-Attendance-System
```

**2. Install dependencies** (Python 3.12+ recommended)

```bash
pip install -r requirements.txt
```

**3. Connect Supabase**

Create a `.streamlit/secrets.toml` file:

```toml
SUPABASE_URL = "your_supabase_url"
SUPABASE_KEY = "your_supabase_key"
```

The application expects these Supabase tables: `teachers`, `students`, `subjects`, `subject_students`, and `attendance_logs`. Set up the corresponding fields and access policies before running the app. Keep credentials private.

**4. Start the app**

```bash
streamlit run app.py
```

## Project Structure

```text
app.py                 # Main Streamlit app
src/
  screen/              # Teacher, student and home pages
  components/          # UI components and dialogs
  pipeline/            # Face and voice processing
  database/            # Supabase connection and queries
  ui/                  # App styling
requirements.txt       # Python dependencies
```

## What's Next

- Improve face recognition with more training samples and proper accuracy testing.
- Complete and test the voice-based attendance feature.
- Add attendance export and analytics.
- Improve security and handling of biometric data before wider deployment.

