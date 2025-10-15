# 🚀 FastAPI Simple CRUD (Task Tracker App)

A beginner-friendly **FastAPI + Bootstrap + jQuery** CRUD application to manage daily tasks.
This project demonstrates how to integrate FastAPI backend with HTML templates, Bootstrap styling, and AJAX requests — all in a simple, clean way.

---

## 🧩 Features
- ➕ Create, ✏️ Edit, and 🗑️ Delete tasks
- 📋 Display task list dynamically
- 🟢 Update task status (Pending / Done)
- 🎨 Beautiful responsive UI using **Bootstrap 5**
- ⚡ AJAX-based form submission (no page reload)
- 🗂️ Organized project structure (perfect for beginners)

---

## 🏗️ Tech Stack
| Layer | Technology |
|-------|-------------|
| Backend | [FastAPI](https://fastapi.tiangolo.com/) |
| Frontend | HTML, Bootstrap 5, jQuery, AJAX |
| Database | SQLite (via SQLAlchemy) |
| Templates | Jinja2 |
| Server | Uvicorn |

---

## 🗂️ Project Structure
fastapi_crud_project/
│
├── main.py # FastAPI app entry point
├── models.py # SQLAlchemy models
├── database.py # DB connection setup
├── static/ # CSS, JS, Images
│ └── images/
│ └── img1.jpg
├── templates/ # HTML templates
│ └── index.html
└── README.md # Project documentation


---

## ⚙️ How to Run Locally

1. **Clone the Repository**
   ```bash
   git clone https://github.com/<your-username>/<repo-name>.git
   cd <repo-name>


2.Create a Virtual Environment
python -m venv venv
source venv/bin/activate     # For Linux/Mac
venv\Scripts\activate        # For Windows

3.Install Dependencies
pip install fastapi uvicorn sqlalchemy jinja2

4.Run the App
uvicorn main:app --reload

5.Open in Browser
http://127.0.0.1:8000

🎨 Screenshot

(Optional — add a screenshot of your UI here)

![App Screenshot](static/images/create task.png.png)
