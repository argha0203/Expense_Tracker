# 💰 Expense Tracker API

A simple backend Expense Tracking system built using **Python** and **SQLAlchemy**.
This project allows users to manage categories, track expenses, and set monthly budgets.

---

## 📌 Project Overview

This application provides a structured way to:

* Create expense categories
* Record daily expenses
* Track spending amounts
* Manage monthly budgets

It uses a relational database design with proper foreign key relationships.

---

## 🛠 Tech Stack

* Python
* SQLAlchemy ORM
* SQLite (or any supported SQL database)
* FastAPI (if integrated)
* Uvicorn (for running server)

---

## 🗄 Database Schema

### 1️⃣ Categories Table

* `id` (Primary Key)
* `name` (Unique)

### 2️⃣ Expenses Table

* `id` (Primary Key)
* `title`
* `amount`
* `date`
* `category_id` (Foreign Key → categories.id)

### 3️⃣ Budgets Table

* `id` (Primary Key)
* `month`
* `limit`

### 🔗 Relationships

* One Category → Many Expenses
* Budget is currently independent

---

## 🚀 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/your-repo-name.git
cd your-repo-name
```

### 2. Create virtual environment

```bash
python -m venv venv
```

### 3. Activate virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application (if using FastAPI)

```bash
uvicorn main:app --reload
```

---

## 📂 Project Structure

```
├── database.py
├── models.py
├── main.py
├── README.md
```

---

## 📈 Future Improvements

* Link budgets to categories
* Add user authentication
* Add monthly expense summary
* Create frontend dashboard
* Deploy using Docker

---

## 📜 License

This project is open-source and available for learning purposes.

---

## 👨‍💻 Author

Developed as a backend learning project using SQLAlchemy ORM.
