# 💰 Student Expense Tracker

A web-based Student Expense Tracker built using Python and Flask that helps students record, manage, analyze, and control their monthly expenses.

## 🚀 Features

- Add new expenses
- Edit existing expenses
- Delete expenses
- View expense history
- Search expenses
- Filter expenses by category
- Set a monthly budget
- Calculate total monthly spending
- Calculate remaining budget
- View category-wise spending
- Display spending distribution using a doughnut chart
- Identify the highest spending category
- Calculate spending percentage
- Provide personalized spending suggestions
- Display monthly budget warnings
- Responsive and clean user interface

## 🛠️ Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- Chart.js

## 📂 Project Structure

student-expense-tracker/

├── app.py

├── database.db

├── requirements.txt

├── .gitignore

├── README.md

├── templates/

│   ├── index.html

│   ├── dashboard.html

│   ├── expenses.html

│   └── edit.html

└── static/

    └── style.css

## ⚙️ Installation

### 1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

### 2. Open the project folder

cd student-expense-tracker

### 3. Create a virtual environment

python -m venv venv

### 4. Activate the virtual environment

Windows:

venv\Scripts\activate

### 5. Install dependencies

pip install -r requirements.txt

### 6. Run the application

python app.py

### 7. Open in browser

http://127.0.0.1:5000/

## 📊 How It Works

The application stores expense information in an SQLite database.

Users can enter:

- Expense name
- Amount
- Category
- Date

The dashboard analyzes expenses for the current month and displays:

- Total spending
- Monthly budget
- Remaining budget
- Category-wise spending
- Spending distribution
- Highest spending category

The application also calculates the percentage of spending for the highest category and generates suggestions to help users reduce unnecessary expenses.

## 💡 Smart Spending Analysis

The application provides suggestions based on the user's actual spending behavior.

For example:

> Food is your highest spending category and represents a large percentage of your monthly expenses. Consider setting a weekly food limit.

It also warns users when their spending approaches or exceeds their monthly budget.

## 🔮 Future Enhancements

- User login and authentication
- Monthly spending comparison
- Export expenses to CSV/PDF
- Email notifications
- Advanced financial analytics
- Machine learning-based expense prediction
- Cloud database support

## 👨‍💻 Author

Arun