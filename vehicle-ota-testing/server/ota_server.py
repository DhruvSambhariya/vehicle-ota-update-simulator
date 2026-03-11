from flask import Flask, request, jsonify, send_from_directory
import json
import os

app = Flask(__name__)

# Get project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Path to manifest
manifest_path = os.path.join(BASE_DIR, "update_manifest.json")

# Load manifest
with open(manifest_path) as f:
    manifest = json.load(f)

@app.route("/check-update", methods=["POST"])
def check_update():

    data = request.json
    vin = data["vin"]
    current_version = data["current_version"]

    latest_version = manifest["latest_version"]

    if current_version < latest_version:
        return jsonify({
            "update_available": True,
            "version": latest_version,
            "firmware": manifest["firmware_file"],
            "release_notes": manifest["release_notes"]
        })

    return jsonify({
        "update_available": False
    })


@app.route("/download/<filename>")
def download_firmware(filename):

    firmware_dir = os.path.join(BASE_DIR, "firmware")

    return send_from_directory(firmware_dir, filename)


if __name__ == "__main__":
    app.run(port=5000)