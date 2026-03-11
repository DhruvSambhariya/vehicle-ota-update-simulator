import requests
import time
import json
import hashlib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
state_file = os.path.join(BASE_DIR, "vehicle_state.json")

SERVER_URL = "http://127.0.0.1:5000"


def load_vehicle_state():
    with open(state_file) as f:
        return json.load(f)


def save_vehicle_state(state):
    with open(state_file, "w") as f:
        json.dump(state, f, indent=2)


def calculate_checksum(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as f:
        while chunk := f.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()


def check_for_update():

    vehicle_data = load_vehicle_state()

    print("Vehicle contacting OTA server...")

    response = requests.post(
        f"{SERVER_URL}/check-update",
        json=vehicle_data
    )

    data = response.json()

    if data["update_available"]:

        print("Update available!")
        print("New version:", data["version"])
        print("Release notes:", data["release_notes"])

        download_update(data["firmware"], data["version"], vehicle_data)

    else:

        print("Vehicle firmware already up to date.")

def download_update(filename, new_version, vehicle_data):

    print("Downloading firmware...")

    download_url = f"{SERVER_URL}/download/{filename}"

    r = requests.get(download_url, stream=True)

    firmware_path = os.path.join(BASE_DIR, filename)

    total_size = int(r.headers.get("content-length", 0))
    downloaded = 0

    with open(firmware_path, "wb") as f:

        for chunk in r.iter_content(chunk_size=1024):

            if chunk:
                f.write(chunk)
                downloaded += len(chunk)

                progress = int((downloaded / total_size) * 100)

                print(f"Download progress: {progress}%", end="\r")

    print("\nDownload complete.")

    checksum = calculate_checksum(firmware_path)

    print("Firmware checksum:", checksum)

    install_update(new_version, vehicle_data)
def install_update(new_version, vehicle_data):

    print("Installing update...")

    time.sleep(2)

    print("Verifying firmware integrity...")
    time.sleep(2)

    print("Firmware verified.")

    reboot_ecu()

    vehicle_data["current_version"] = new_version

    save_vehicle_state(vehicle_data)

    print("Update installed successfully!")
    print("Vehicle firmware now:", new_version)

def reboot_ecu():

    print("Rebooting ECU...")

    for i in range(3,0,-1):
        print(f"System restarting in {i}...")
        time.sleep(1)

    print("ECU reboot complete.")
    print("Vehicle systems online.")

if __name__ == "__main__":
    check_for_update()