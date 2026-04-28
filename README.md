# 🧠 LLM-Based SQL Synthetic Data Generator

Generate realistic PostgreSQL data using LLM (GPT) from your database schema.

---

## 🚀 Features

* Generate synthetic but realistic data
* Works directly from PostgreSQL schema
* Respects column types
* Bulk INSERT support
* Useful for testing & development

---

## 📁 Project Structure

```
llm-sql-data-generator/
│── main.py
│── db.py
│── generator.py
│── requirements.txt
│── README.md
```

---

## ⚙️ Setup

### 1. Clone Repo

```
git clone https://github.com/summykumari567/llm-sql-data-generator.git
cd llm-sql-data-generator
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Add OpenAI API Key

```
export OPENAI_API_KEY=your_api_key
```

(Windows PowerShell)

```
setx OPENAI_API_KEY "your_api_key"
```

---

## 🗄️ Configure Database

Update `db.py`:

```
host="localhost"
database="your_db"
user="postgres"
password="password"
```

---

## ▶️ Run the Project

```
python main.py
```

---

## 💡 Example Use Case

* Testing a new app (like inventory / ration system)
* Generating fake users, orders, transactions
* Load testing database
* Validating schema constraints before production

---

## 🛠️ Tech Stack

* Python
* PostgreSQL
* OpenAI GPT (gpt-4o)

---

## ⚠️ Notes

* Ensure your table already exists
* Avoid running on production DB directly
* Validate generated data before heavy use

---

## 👩‍💻 Author

Summy Kumari

GitHub: https://github.com/summykumari567

---

## ⭐ Support

If you like this project, give it a star ⭐
