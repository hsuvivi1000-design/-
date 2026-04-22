from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, JSONResponse, FileResponse
import sqlite3
import os
from datetime import datetime

app = FastAPI(title="冰箱食材管家 API")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")

# 確保資料夾存在
os.makedirs(TEMPLATES_DIR, exist_ok=True)

DB_FILE = os.path.join(BASE_DIR, "database.db")

def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS inventory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            quantity REAL DEFAULT 1.0,
            expiry_date DATE NOT NULL,
            status TEXT DEFAULT 'ACTIVE',
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.get("/", response_class=FileResponse)
async def read_root():
    return FileResponse(os.path.join(TEMPLATES_DIR, "index.html"))

@app.get("/api/inventory")
async def get_inventory():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM inventory WHERE status='ACTIVE' ORDER BY expiry_date ASC")
    items = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return items

@app.post("/api/inventory")
async def add_item(data: dict):
    name = data.get("name")
    category = data.get("category")
    expiry_date = data.get("expiry_date")
    
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO inventory (name, category, expiry_date) VALUES (?, ?, ?)", 
                  (name, category, expiry_date))
    conn.commit()
    conn.close()
    return {"status": "success", "message": "食材已新增"}

@app.put("/api/inventory/{item_id}/consume")
async def consume_item(item_id: int):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("UPDATE inventory SET status='CONSUMED' WHERE id=?", (item_id,))
    conn.commit()
    conn.close()
    return {"status": "success"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
