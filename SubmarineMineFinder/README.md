# 🌊 Submarine Mine Finder


[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-4.2%2B-green.svg)](https://www.djangoproject.com/)

**Submarine Mine Finder** is a web-based Machine Learning application designed to classify sonar signals as either **Rocks** or **Mines**. Built with Django and Scikit-Learn, it provides a user-friendly interface for naval departments and underwater researchers to analyze acoustic signatures with high precision.

---

## ✨ Key Features
*   **AI-Powered Detection**: Uses a trained Logistic Regression model to process sonar data.
*   **Real-time Classification**: Upload sonar frequency data and get instant results.
*   **User Dashboard**: Secure login and registration for personal search history.
*   **Intuitive UI**: Clean, responsive layout for better data visualization.

---

## 🛠️ Technology Stack
*   **Backend**: Python / Django
*   **Machine Learning**: Scikit-Learn, NumPy, Pandas
*   **Database**: SQLite (Default)
*   **Frontend**: HTML5, CSS3, Vanilla JavaScript

---

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have Python installed (3.8 or higher).

### 2. Clone the Repository
```bash
git clone https://github.com/[your-username]/SubmarineMineFinder.git
cd SubmarineMineFinder
```

### 3. Setup Virtual Environment
```bash
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Run Migrations & Start Server
```bash
cd submarine
python manage.py migrate
python manage.py runserver
```
Visit `http://127.0.0.1:8000` in your browser.

---

## 📂 Project Structure
*   `submarine/`: Core Django directory.
*   `submarine_app/`: Main application logic and ML integration.
*   `static/model/`: Contains the pre-trained `rockvsmine.pkl` model.
*   `requirements.txt`: Project dependencies.

## 🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---
*Created by [Your Name]*
