import requests

SERVER_URL = "http://127.0.0.1:5000"


def test_check_update():

    vehicle_data = {
        "vin": "TEST_CAR_001",
        "current_version": "1.0"
    }

    response = requests.post(
        f"{SERVER_URL}/check-update",
        json=vehicle_data
    )

    if response.status_code == 200:

        data = response.json()

        print("Check-update API working.")

        print("Response:", data)

    else:

        print("API request failed:", response.status_code)


def test_firmware_download():

    firmware_name = "firmware_v2.bin"

    response = requests.get(
        f"{SERVER_URL}/download/{firmware_name}"
    )

    if response.status_code == 200:

        print("Firmware download API working.")
        print("Firmware size:", len(response.content), "bytes")

    else:

        print("Firmware download failed.")


if __name__ == "__main__":

    print("Running OTA API tests...\n")

    test_check_update()

    print()

    test_firmware_download()