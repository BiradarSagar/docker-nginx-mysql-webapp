from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
import os

app = Flask(__name__)

# MySQL database configuration
db_config = {
    "host": os.getenv("DB_HOST", "mysql"),
    "user": os.getenv("DB_USER", "taskuser"),
    "password": os.getenv("DB_PASSWORD"),
    "database": os.getenv("DB_NAME", "taskmanagement")
}


# Database connection
def get_db_connection():
    return mysql.connector.connect(**db_config)


# Home page - Display all tasks
@app.route("/")
def index():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM tasks ORDER BY id DESC")
    tasks = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("index.html", tasks=tasks)


# Add new task
@app.route("/add", methods=["POST"])
def add_task():

    title = request.form.get("title")
    description = request.form.get("description")

    if title:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = """
        INSERT INTO tasks (title, description, status)
        VALUES (%s, %s, %s)
        """

        cursor.execute(query, (title, description, "Pending"))

        connection.commit()
        cursor.close()
        connection.close()

    return redirect(url_for("index"))


# Update task status
@app.route("/update/<int:task_id>", methods=["POST"])
def update_task(task_id):

    status = request.form.get("status")

    allowed_statuses = ["Pending", "In Progress", "Completed"]

    if status in allowed_statuses:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "UPDATE tasks SET status = %s WHERE id = %s",
            (status, task_id)
        )

        connection.commit()
        cursor.close()
        connection.close()

    return redirect(url_for("index"))


# Delete task
@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = %s",
        (task_id,)
    )

    connection.commit()
    cursor.close()
    connection.close()

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
