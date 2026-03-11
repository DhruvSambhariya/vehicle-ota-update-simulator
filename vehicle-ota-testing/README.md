# Vehicle OTA Update Simulator

## Overview

The **Vehicle OTA Update Simulator** is a simplified simulation of how modern vehicles receive and install **Over-the-Air (OTA) software updates**. OTA updates allow automotive manufacturers to remotely deploy software improvements, bug fixes, and feature enhancements to vehicles without requiring physical service visits.

This project demonstrates the **core interaction between a vehicle client and an OTA backend server**, replicating a realistic update workflow using Python.

The system includes:

* A **REST API OTA server** built with Flask
* A **vehicle ECU simulator** that checks for updates and installs firmware
* A **firmware distribution mechanism**
* **checksum verification** to validate firmware integrity
* **installation and ECU reboot simulation**
* **API validation tests** to verify OTA endpoints

The goal of this project is to provide a clear, educational example of how OTA update systems operate in modern connected vehicles.

---

# Real-World OTA Update Systems

Modern vehicles are increasingly software-defined systems. Manufacturers such as Tesla and BMW deliver regular updates that improve vehicle capabilities including:

* driver assistance systems
* battery management
* infotainment features
* security patches
* vehicle performance improvements

These updates are delivered through **Over-the-Air (OTA) infrastructure**, allowing vehicles to receive new firmware remotely.

A typical OTA update cycle in production vehicles includes:

1. Vehicle periodically contacts OTA backend
2. Backend checks if update is available
3. Vehicle downloads firmware package
4. Vehicle verifies firmware integrity
5. Update is installed in the ECU
6. System reboot occurs
7. Vehicle reports successful installation

This simulator reproduces these core stages in a simplified environment.

---

# System Architecture

The project simulates two primary components:

```
Vehicle ECU Simulator
        │
        │ REST API request
        ▼
OTA Update Server (Flask)
        │
        ▼
Update Manifest
        │
        ▼
Firmware Storage
```

### Components

**OTA Server**

The server hosts update metadata and firmware files.
It exposes REST API endpoints that vehicles use to check for updates and download firmware.

**Vehicle Simulator**

The vehicle simulator represents an ECU client that communicates with the OTA server. It performs:

* update checks
* firmware download
* checksum validation
* installation simulation
* ECU reboot simulation

**Firmware Storage**

Firmware files are stored locally and served by the OTA server to simulate firmware distribution.

**Update Manifest**

A JSON file describing the latest firmware version and metadata.

---

# Project Structure

```
vehicle-ota-testing
│
├── server
│   └── ota_server.py
│
├── vehicle
│   ├── vehicle_simulator.py
│   └── vehicle_state.json
│
├── firmware
│   └── firmware_v2.bin
│
├── tests
│   └── api_test.py
│
└── update_manifest.json
```

---

# REST API Implementation (Flask)

The OTA backend is implemented using the Flask web framework.

Flask provides a lightweight way to build **RESTful APIs** that allow vehicle clients to communicate with the update server.

### Endpoint: Check Update

```
POST /check-update
```

Purpose:

Allows a vehicle to query the OTA server to determine whether a firmware update is available.

Example Request:

```json
{
  "vin": "TESLA_SIM_001",
  "current_version": "1.0"
}
```

Example Response:

```json
{
  "update_available": true,
  "version": "2.0",
  "firmware": "firmware_v2.bin",
  "release_notes": "Improved battery optimization and braking stability"
}
```

The server compares the vehicle's current firmware version with the latest version in the update manifest.

---

### Endpoint: Firmware Download

```
GET /download/<filename>
```

Purpose:

Allows the vehicle to download the firmware package when an update is available.

The firmware file is streamed from the server to the vehicle client.

---

# Vehicle OTA Client Simulation

The vehicle simulator replicates the behavior of a vehicle ECU performing an OTA update.

Main stages of the simulated update:

### 1. Update Check

The vehicle sends its VIN and firmware version to the OTA server.

### 2. Firmware Download

If an update is available, the firmware file is downloaded with progress monitoring.

### 3. Checksum Verification

The downloaded firmware is validated using SHA-256 checksum calculation to ensure integrity.

### 4. Installation Simulation

The update process is simulated with timed steps to represent ECU flashing.

### 5. ECU Reboot

The simulator performs a reboot sequence similar to real vehicles after firmware installation.

### 6. Firmware State Update

The vehicle's firmware version is updated in a local state file.

---

# Vehicle State Persistence

The vehicle stores its firmware state in:

```
vehicle_state.json
```

This simulates persistent ECU storage and allows the simulator to remember the installed firmware version across runs.

Example:

```json
{
  "vin": "TESLA_SIM_001",
  "current_version": "2.0"
}
```

---

# API Validation Testing

The project includes a test script that validates the OTA server endpoints.

File:

```
tests/api_test.py
```

The tests verify:

* OTA server availability
* correctness of update metadata
* firmware download functionality
* HTTP response validation

These tests simulate **basic API validation procedures** used during OTA backend development.

Example test workflow:

1. Send update check request
2. Validate JSON response structure
3. Download firmware file
4. Confirm successful file retrieval

---

# Running the Simulator

### Start the OTA Server

```
python server/ota_server.py
```

The server runs locally on:

```
http://127.0.0.1:5000
```

---

### Run Vehicle Simulator

In a separate terminal:

```
python vehicle/vehicle_simulator.py
```

The vehicle will:

* contact the OTA server
* check for updates
* download firmware if available
* install the update
* simulate ECU reboot

---

### Run API Tests

```
python tests/api_test.py
```

This executes validation tests against the OTA server.

---

# Educational Purpose

This simulator is designed to help developers understand the **basic architecture of OTA update systems in connected vehicles**.

While simplified, the project demonstrates key OTA concepts including:

* REST API communication
* firmware distribution
* integrity verification
* vehicle update workflow
* automated API validation

---

# Future Enhancements

Possible improvements to the simulator include:

* staged OTA rollout
* digital signature verification
* rollback mechanisms
* multi-vehicle simulation
* update telemetry reporting
* dashboard monitoring

---

# License

This project is intended for educational and demonstration purposes.
