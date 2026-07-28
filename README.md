# AIoTNew

Welcome to **AIoTNew**! This is a modern, high-fidelity AIoT environmental tracking system. It persistence-tracks temperature and humidity combinations in an SQLite3 database and visualizes them on a 1966 LTC warm-themed dashboard with Highcharts.js.

🚀 **Live Demo**: [https://aiot-psi.vercel.app/](https://aiot-psi.vercel.app/)

---

## 🛠️ Project Phases Summary

### 📂 Phase 1: PHP + SQLite3 + Highcharts.js
- **Backend**: Developed lightweight PHP scripts (`addData.php` and `getData.php`) to handle database writes and reads from a local SQLite3 database (`aiotdb.db`).
- **Database**: Configured a `sensors` table with automatic timestamp update triggers.
- **Frontend**: Built `index.html`, a modern dashboard using Highcharts.js to plot real-time trends. Included a simulation panel to inject mock sensor readings manually or in an automatic interval loop.

### 📂 Phase 2: Python Flask Migration
- **Backend**: Replaced the PHP scripts with a persistent Python Flask server (`app.py`) exposing `/api/add_data` and `/api/get_data` endpoints.
- **Frontend Compatibility**: Configured Flask to serve `index.html` as the default static homepage. Added dynamic client-side content-type headers checking in `index.html` to automatically route requests to Flask if available.
- **Vercel Cloud Deployment**: Integrated `vercel.json` and `requirements.txt` to enable one-click serverless deployment.

### 📂 Phase 3: AI/ML Comfort Prediction
- **Dataset**: Created `health_data.csv` containing sensor readings labeled with comfort levels (`SAFE`, `MODERATE`, `WARNING`).
- **Model Training**: Trained a Scikit-Learn Random Forest model (`train_model.py`) and exported binary weights (`model.pkl`).
- **Inference**: Integrated `model.pkl` with `app.py` for real-time comfort classification.

---

## 🎨 Design System: 1966 LTC Warm Color Palette
This project incorporates the Ministry of Health and Welfare's **1966 Long-term Care Color Palette**:
- **Warm Terracotta (`#D04500`)**: Primary actions, temperature indicators, and Highcharts spline lines.
- **Deep Teal (`#004852`)**: Secondary accents, humidity indicators, and phase status badges.
- **Warm Chestnut (`#663C2A`)**: Section headers and card highlights.
- **Soft Charcoal (`#1C1B1B`) & Cream (`#F8F6F4`)**: High contrast, accessible typography and background.

---

## 🔗 Related Repository & Links
- **GitHub Repository**: [https://github.com/huanchen1107/AIoTNew](https://github.com/huanchen1107/AIoTNew)
- **Teacher Template**: [https://github.com/huanchen1107/_MyProjectTemplate_](https://github.com/huanchen1107/_MyProjectTemplate_)
- **Live Vercel Production**: [https://aiot-psi.vercel.app/](https://aiot-psi.vercel.app/)

---
*Last Updated: 2026-07-28*
