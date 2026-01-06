from flask import Flask, render_template, request, redirect, url_for
import logging
import database

app = Flask(__name__)

# Logging
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

database.create_table()

@app.route("/")
def index():
    tasks = database.get_all_tasks()
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    database.add_task(
        request.form["title"],
        request.form["description"],
        request.form["due_date"],
        request.form["priority"]
    )
    logging.info("Task added")
    return redirect(url_for("index"))

@app.route("/delete/<int:id>")
def delete(id):
    database.delete_task(id)
    logging.warning("Task deleted")
    return redirect(url_for("index"))

@app.route("/complete/<int:id>")
def complete(id):
    database.update_status(id)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
