from flask import Flask, request, jsonify
import os
import re
import sys

app = Flask(__name__)

# Data file path from environment (default inside container)
DATA_PATH = os.getenv("DATA_MOUNT_PATH", "/app/data/name.txt")
NAME_ENV = os.getenv("NAME_VAR", "Guest")

@app.route('/')
def home():
    # If the file exists, read the name from it
    if os.path.isfile(DATA_PATH):
        with open(DATA_PATH, "r") as f:
            name_var = f.read().strip()
    else:
        # Otherwise fallback to env var
        name_var = NAME_ENV
    return f"Hello {name_var}\nWelcome to Merge and Moan\n"

@app.route('/add_name', methods=['POST'])
def add_name():
    data = request.get_json()
    if not data or "name" not in data:
        return jsonify({"error": "Please send JSON with 'name'"}), 400
    
    name = data["name"]

    # If name contains any number → crash intentionally
    if re.search(r'\d', name):
        print("💥 Intentional crash triggered!", flush=True)
        sys.stdout.flush()
        os._exit(1)  # Hard crash with exit code 1

    # Ensure the directory exists and save the name
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    with open(DATA_PATH, "w") as f:
        f.write(name)

    return jsonify({"message": f"Name '{name}' added successfully!"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
