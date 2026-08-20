from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)


def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            expense_name TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS budget (
            id INTEGER PRIMARY KEY,
            amount REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/add", methods=["POST"])
def add_expense():

    expense_name = request.form["expense_name"]
    amount = request.form["amount"]
    category = request.form["category"]
    date = request.form["date"]

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO expenses
        (expense_name, amount, category, date)
        VALUES (?, ?, ?, ?)
    """, (expense_name, amount, category, date))

    conn.commit()
    conn.close()

    return "Expense saved successfully!"


@app.route("/expenses")
def expenses():

    search = request.args.get("search", "").strip()
    category = request.args.get("category", "").strip()

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    query = "SELECT * FROM expenses WHERE 1=1"
    parameters = []

    if search:
        query += " AND expense_name LIKE ?"
        parameters.append("%" + search + "%")

    if category:
        query += " AND category = ?"
        parameters.append(category)

    query += " ORDER BY id DESC"

    cursor.execute(query, parameters)

    expenses = cursor.fetchall()

    conn.close()

    return render_template(
        "expenses.html",
        expenses=expenses,
        search=search,
        selected_category=category
    )


@app.route("/delete/<int:expense_id>")
def delete_expense(expense_id):

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/expenses")


@app.route("/edit/<int:expense_id>")
def edit_expense(expense_id):

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM expenses WHERE id = ?",
        (expense_id,)
    )

    expense = cursor.fetchone()

    conn.close()

    return render_template(
        "edit.html",
        expense=expense
    )


@app.route("/update/<int:expense_id>", methods=["POST"])
def update_expense(expense_id):

    expense_name = request.form["expense_name"]
    amount = request.form["amount"]
    category = request.form["category"]
    date = request.form["date"]

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE expenses
        SET expense_name = ?,
            amount = ?,
            category = ?,
            date = ?
        WHERE id = ?
    """, (
        expense_name,
        amount,
        category,
        date,
        expense_id
    ))

    conn.commit()
    conn.close()

    return redirect("/expenses")


@app.route("/set-budget", methods=["POST"])
def set_budget():

    amount = request.form["budget"]

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM budget")

    cursor.execute(
        "INSERT INTO budget (id, amount) VALUES (1, ?)",
        (amount,)
    )

    conn.commit()
    conn.close()

    return redirect("/dashboard")


@app.route("/dashboard")
def dashboard():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    # Current month
    current_month = datetime.now().strftime("%Y-%m")
    month_name = datetime.now().strftime("%B %Y")


    # --------------------------------
    # Current Month Total
    # --------------------------------

    cursor.execute("""
        SELECT SUM(amount)
        FROM expenses
        WHERE date LIKE ?
    """, (current_month + "%",))

    total_result = cursor.fetchone()[0]

    if total_result is None:
        total = 0
    else:
        total = total_result


    # --------------------------------
    # Category-wise Spending
    # --------------------------------

    cursor.execute("""
        SELECT category, SUM(amount)
        FROM expenses
        WHERE date LIKE ?
        GROUP BY category
        ORDER BY SUM(amount) DESC
    """, (current_month + "%",))

    category_data = cursor.fetchall()


    # --------------------------------
    # Get Budget
    # --------------------------------

    cursor.execute("""
        SELECT amount
        FROM budget
        WHERE id = 1
    """)

    budget_result = cursor.fetchone()

    if budget_result:
        budget = budget_result[0]
    else:
        budget = 0


    # --------------------------------
    # Remaining Budget
    # --------------------------------

    remaining = budget - total


    # --------------------------------
    # Smart Spending Suggestion
    # --------------------------------

    suggestion = (
        "Add some expenses this month to receive "
        "personalized spending analysis."
    )


    if category_data and total > 0:

        # Highest spending category
        highest_category = category_data[0][0]
        highest_amount = category_data[0][1]

        # Percentage of total spending
        highest_percentage = (
            highest_amount / total
        ) * 100


        # Food
        if highest_category == "Food":

            suggestion = (
                f"🍔 Food is your highest spending category. "
                f"You spent ₹{highest_amount:.2f}, which is "
                f"{highest_percentage:.0f}% of your monthly spending. "
                f"Try setting a weekly food limit to reduce unnecessary spending."
            )


        # Shopping
        elif highest_category == "Shopping":

            suggestion = (
                f"🛍️ Shopping is your highest spending category. "
                f"You spent ₹{highest_amount:.2f}, which is "
                f"{highest_percentage:.0f}% of your monthly spending. "
                f"Try avoiding impulse purchases and set a monthly shopping limit."
            )


        # Travel
        elif highest_category == "Travel":

            suggestion = (
                f"🚌 Travel is your highest spending category. "
                f"You spent ₹{highest_amount:.2f}, which is "
                f"{highest_percentage:.0f}% of your monthly spending. "
                f"Try comparing transport options and planning trips in advance."
            )


        # Entertainment
        elif highest_category == "Entertainment":

            suggestion = (
                f"🎬 Entertainment is your highest spending category. "
                f"You spent ₹{highest_amount:.2f}, which is "
                f"{highest_percentage:.0f}% of your monthly spending. "
                f"Consider setting a monthly entertainment limit."
            )


        # Other
        else:

            suggestion = (
                f"💡 {highest_category} is your highest spending category. "
                f"You spent ₹{highest_amount:.2f}, which is "
                f"{highest_percentage:.0f}% of your monthly spending. "
                f"Consider setting a spending limit for this category."
            )


        # --------------------------------
        # Budget Warning
        # --------------------------------

        if budget > 0:

            budget_percentage = (
                total / budget
            ) * 100


            if total > budget:

                suggestion += (
                    f" ⚠️ You have exceeded your monthly budget "
                    f"by ₹{total - budget:.2f}."
                )


            elif budget_percentage >= 80:

                suggestion += (
                    f" ⚠️ You have already used "
                    f"{budget_percentage:.0f}% of your monthly budget."
                )


            else:

                suggestion += (
                    f" ✅ You have used only "
                    f"{budget_percentage:.0f}% of your monthly budget."
                )


    conn.close()


    return render_template(
        "dashboard.html",
        total=total,
        category_data=category_data,
        suggestion=suggestion,
        budget=budget,
        remaining=remaining,
        month_name=month_name
    )


# Initialize database
init_db()


if __name__ == "__main__":
    app.run(debug=True)