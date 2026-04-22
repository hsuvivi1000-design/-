# 冰箱食材管家 - 資料模型 (Data Models)

為了滿足 PRD 的功能需求 (食材管理、效期追蹤)，我們使用關聯式資料庫設計以下資料表。

## 1. 資料表總覽 (ER Model Summary)
* `inventory` (庫存表): 紀錄使用者的所有食材、保存期限與狀態。

## 2. 表格定義 (Table Definitions)

### Table: `inventory` (食材庫存表)
主鍵: `id`

| 欄位名稱 (Column) | 資料型態 (Type) | 屬性限制 (Constraints) | 說明 (Description) |
| :--- | :--- | :--- | :--- |
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT | 庫存項目唯一識別碼 |
| `name` | VARCHAR(100) | NOT NULL | 食材名稱 (如: 高麗菜、鮮奶) |
| `category` | VARCHAR(50) | NOT NULL | 存放位置 (冷藏 / 冷凍 / 常溫) |
| `quantity` | REAL | DEFAULT 1.0 | 剩餘數量 (如: 1, 0.5) |
| `expiry_date` | DATE | NOT NULL | 食材到期日 (YYYY-MM-DD) |
| `status` | VARCHAR(20) | DEFAULT 'ACTIVE' | 狀態 ('ACTIVE': 冰箱中, 'CONSUMED': 吃完, 'EXPIRED': 報廢, 'SHOPPING': 已轉入購物清單) |
| `created_at` | DATETIME | DEFAULT CURRENT_TIMESTAMP | 紀錄建立時間 |

## 3. 資料庫設計考量
* **狀態流轉 (Status Transition)**: 食材數量歸零時，可透過 API 將其 `status` 更新為 `SHOPPING`，以便在獨立的購物清單頁面中呈現。
