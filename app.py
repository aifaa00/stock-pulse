from flask import Flask, render_template, request, redirect, url_for
import json
from datetime import datetime

app = Flask(__name__)
DATA_FILE = "data.json"


# ---------- File handling (saving data permanently) ----------
def load_data():
    # Try to read the file. If it doesn't exist yet, start empty.
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"items": [], "log": []}


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


def back(message, kind="ok"):
    # Go back to homepage and show a message (kind = "ok" or "error")
    return redirect(url_for("home", msg=message, kind=kind))


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


# ---------- Homepage: show items, alerts and log ----------
@app.route("/")
def home():
    data = load_data()
    # Rule-based low-stock check (no AI needed)
    low_count = sum(1 for i in data["items"] if i["quantity"] <= i["minimum"])
    return render_template(
        "index.html",
        items=data["items"],
        log=list(reversed(data["log"]))[:10],  # latest 10 entries
        low_count=low_count,
        message=request.args.get("msg"),
        kind=request.args.get("kind", "ok"),
    )


# ---------- Add a new item ----------
@app.route("/add", methods=["POST"])
def add_item():
    try:
        name = request.form.get("name", "").strip()
        quantity = int(request.form.get("quantity", ""))
        minimum = int(request.form.get("minimum", ""))

        # Validation (guardrails)
        if not name:
            return back("Item name is required.", "error")
        if quantity < 0 or minimum < 0:
            return back("Quantity and minimum level cannot be negative.", "error")

        data = load_data()
        data["items"].append({"name": name, "quantity": quantity, "minimum": minimum})
        data["log"].append(f"{now()} - Added item '{name}' with {quantity} in stock")
        save_data(data)
        return back(f"'{name}' was added.")
    except ValueError:
        return back("Quantity and minimum level must be whole numbers.", "error")
    except Exception as e:
        print(f"Diagnostic Error Log: {e}")
        return back("Something went wrong. Please try again.", "error")


# ---------- Log stock IN or OUT ----------
@app.route("/update", methods=["POST"])
def update_stock():
    try:
        item_id = int(request.form.get("item_id", ""))
        action = request.form.get("action", "")
        amount = int(request.form.get("amount", ""))

        if amount <= 0:
            return back("Amount must be at least 1.", "error")

        data = load_data()
        item = data["items"][item_id]

        if action == "in":
            item["quantity"] += amount
            data["log"].append(f"{now()} - IN: +{amount} {item['name']}")
        elif action == "out":
            if amount > item["quantity"]:
                return back(f"Not enough {item['name']} in stock.", "error")
            item["quantity"] -= amount
            data["log"].append(f"{now()} - OUT: -{amount} {item['name']}")
        else:
            return back("Unknown action.", "error")

        save_data(data)
        return back(f"{item['name']} updated. Now {item['quantity']} in stock.")
    except (ValueError, IndexError):
        return back("Invalid input. Please check your values.", "error")
    except Exception as e:
        print(f"Diagnostic Error Log: {e}")
        return back("Something went wrong. Please try again.", "error")


if __name__ == "__main__":
    app.run(debug=True)