# 冰箱食材管家 (Refrigerator Manager) - 架構設計 (Architecture)

## 1. 系統總覽 (System Overview)
「冰箱食材管家」是一個輕量級的網頁應用程式 (Web App)，旨在協助使用者管理冰箱食材的期限與庫存，並提供食譜建議與購物清單功能。

## 2. 技術選型 (Tech Stack)
* **前端 (Frontend):** HTML, CSS, Vanilla JavaScript
* **後端 (Backend):** Python 3 + FastAPI
* **資料庫 (Database):** SQLite (輕量化、適合單機或低併發的 MVP)
* **API 架構:** RESTful API

## 3. 目錄結構規劃 (Directory Structure)
```text
refrigerator_manager/
├── app.py                 # FastAPI 後端主程式
├── requirements.txt       # Python 套件依賴
├── database.db            # SQLite 資料庫檔案
├── docs/
│   ├── PRD.md             # 產品需求文件
│   ├── ARCHITECTURE.md    # 架構設計文件 (本檔)
│   ├── MODELS.md          # 資料模型設計文件
│   └── TEST_PLAN.md       # 測試清單
├── static/                # 靜態資源 (CSS, JS, Images)
└── templates/             # 前端 HTML 視圖模板
    └── index.html
```

## 4. 系統架構與資料流向 (Data Flow)
1. 使用者透過瀏覽器存取 `index.html` 介面。
2. 前端透過 JavaScript 使用 Fetch API 發送非同步網頁請求 (RESTful API, 例 `/api/inventory`)。
3. 後端 FastAPI 接收請求，進行業務邏輯驗證與處置。
4. FastAPI 透過 SQLAlchemy 或 sqlite3 驅動與 SQLite 資料庫互動，儲存或讀取食材資料。
5. 後端回傳 JSON 給前端，前端視覺化更新庫存清單(紅/黃/綠標示)。
