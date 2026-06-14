# IoT Vehicle Tracking & Theft Prevention System

An industrial-grade, portfolio-ready IoT tracking and security system. This project combines real-time GPS telemetry parsing with an active geofencing engine and a remote engine immobilization controller. It includes a comprehensive embedded systems architecture along with a full-featured virtual simulation environment that runs completely within VS Code.

## 🚀 Key System Features
* **Real-Time Tracking:** High-frequency ingestion and parsing of geographic telemetry coordinates.
* **Geofencing Engine:** Automated boundary validation based on the mathematical Haversine formula.
* **Remote Immobilization:** Remote engine lockout control to simulate cutting vehicle ignition systems.
* **Interactive Dashboard:** Modern, data-driven web interface built with Streamlit featuring live tracking maps and analytics logs.
* **Automated Data Logging:** Local file logging that records system updates and security alerts directly to a CSV file.

## 🛠️ Hardware Component Architecture
* **ESP32 Core:** Main embedded processing hub handling data parsing and system state management.
* **NEO-6M GPS Receiver:** Connects to satellite arrays to resolve spatial position data.
* **Ignition Isolation Relay:** Switches high-current automotive circuits to cut engine power when locked.
* **Local Alert Peripherals:** Piezo buzzers and high-visibility status LEDs for local warning signals.

## 💻 Tech Stack & Software Libraries
* **Development Environment:** Visual Studio Code (VS Code)
* **Programming Languages:** Embedded C++ (Arduino Core) & Python 3.10+
* **Dashboard Interface:** Streamlit Engine
* **Data Processing Libraries:** Pandas & NumPy

## 🔧 Installation & Local Setup Guide

1. Clone this repository to your local system:
```bash
git clone [https://github.com/YOUR_USERNAME/iot-vehicle-tracking-theft-prevention.git](https://github.com/YOUR_USERNAME/iot-vehicle-tracking-theft-prevention.git)
cd iot-vehicle-tracking-theft-prevention