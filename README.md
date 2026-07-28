# AIoTNew

🚀 **Live Demo 線上展示網址**: [https://aiot-psi.vercel.app/](https://aiot-psi.vercel.app/)

Welcome to **AIoTNew**! This is a modern, high-fidelity AIoT environmental tracking system. It persistence-tracks temperature and humidity combinations in an SQLite3 database and visualizes them on a 1966 LTC warm-themed dashboard with Highcharts.js.

歡迎來到 **AIoTNew**！這是一個現代化、高保真的 AIoT 環境溫濕度監控系統。系統會將傳感器的溫濕度數據持久化儲存於 SQLite3 資料庫中，並結合 1966 長照專區溫暖配色與 Highcharts.js 進行動態趨勢圖表可視化。

---

## 🛠️ Project Phases Summary / 專案三階段演進總結

### 📂 Phase 1: PHP + SQLite3 + Highcharts.js
- **Backend / 後端**: Developed lightweight PHP scripts (`addData.php` and `getData.php`) to handle database writes and reads from a local SQLite3 database (`aiotdb.db`).
  - 開發輕量級 PHP 腳本處理 SQLite3 資料庫的數據寫入與 JSON 查詢。
- **Database / 資料庫**: Configured a `sensors` table with automatic timestamp update triggers.
  - 設定包含 `id`, `humidity`, `temperature`, `time` 欄位的 `sensors` 資料表。
- **Frontend / 前端**: Built `index_phase1.html`, a modern dashboard using Highcharts.js to plot real-time trends. Included a simulation panel to inject mock sensor readings manually or in an automatic interval loop.
  - 建立 `index_phase1.html` 儀表板，整合 Highcharts.js 繪製動態曲線並提供模擬器。

### 📂 Phase 2: Python Flask Migration / Python Flask 框架重構
- **Backend / 後端**: Replaced PHP scripts with a persistent Python Flask server (`app.py`) exposing `/api/add_data` and `/api/get_data` endpoints.
  - 將後端架構升級為 Python Flask 微服務框架 (`app.py`)，提供 `/api/add_data` 與 `/api/get_data` 路由。
- **Frontend Compatibility / 前端相容性**: Configured Flask to serve `index.html` as default static homepage. Added dynamic client-side content-type checking to automatically route requests to Flask.
  - 設定 Flask 託管靜態頁面，並具備動態後端自動偵測功能。
- **Vercel Cloud Deployment / 雲端部署**: Integrated `vercel.json` and `requirements.txt` to enable one-click serverless deployment.
  - 整合 `vercel.json` 與 `requirements.txt` 實現 Vercel 雲端一鍵部署。

### 📂 Phase 3: AI/ML Comfort Prediction / AI 機器學習舒適度預測
- **Dataset / 數據集**: Created `health_data.csv` containing sensor readings labeled with comfort levels (`SAFE`, `MODERATE`, `WARNING`).
  - 建立包含溫濕度與快適度標籤的 `health_data.csv` 訓練數據。
- **Model Training / 模型訓練**: Trained a Scikit-Learn Random Forest model (`train_model.py`) and exported binary weights (`model.pkl`).
  - 透過 `train_model.py` 訓練機器學習模型並導出 `model.pkl` 檔案。
- **Inference / 即時推論**: Integrated `model.pkl` with `app.py` for real-time comfort classification (`SAFE` / `WARNING`).
  - 於後端與前端即時評估環境舒適度並顯示 `SAFE`（舒適安全）或 `WARNING`（警告）。

---

## 🎨 Design System: 1966 LTC Warm Color Palette / 設計系統規範
This project incorporates the Ministry of Health and Welfare's **1966 Long-term Care Color Palette**:
本專案全面導入衛生福利部 **1966 長照專區溫暖配色系統**：

- **Warm Terracotta 暖磚橘 (`#D04500`)**: Primary actions, temperature indicators, and Highcharts spline lines.
  - 用於主要動作按鈕、溫度統計邊框與 Highcharts 溫度動態曲線。
- **Deep Teal 沉穩深石青 (`#004852`)**: Secondary accents, humidity indicators, and phase status badges.
  - 用於 Phase 狀態標籤、濕度統計邊框與 Highcharts 濕度動態曲線。
- **Warm Chestnut 栗褐大地棕 (`#663C2A`)**: Section headers and card highlights.
  - 用於區塊標題與卡片強調文字。
- **Soft Charcoal 深炭灰 (`#1C1B1B`) & Cream 暖白 (`#F8F6F4`)**: High contrast, accessible typography and background.
  - 用於高對比內文與無障礙網頁背景。

---

## 🔗 Related Repository & Links / 相關連結
- **Live Vercel Production / 雲端正式網址**: [https://aiot-psi.vercel.app/](https://aiot-psi.vercel.app/)
- **GitHub Repository / 本專案倉庫**: [https://github.com/panzisusu/AIoTNew](https://github.com/panzisusu/AIoTNew)
- **Teacher Template / 老師範本倉庫**: [https://github.com/huanchen1107/_MyProjectTemplate_](https://github.com/huanchen1107/_MyProjectTemplate_)

---
*Last Updated: 2026-07-28*
