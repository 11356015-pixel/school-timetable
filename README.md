# 個人課表維護系統（team03）

使用 Django 開發的每週個人課表規劃網站，支援帳號註冊登入、拖曳排課、衝堂檢查與學分統計，並將排課資料儲存於資料庫中。

* **正式網站（Render）**：`https://school-timetable-po35.onrender.com`（若遇休眠，首次開啟約需等待 30～60 秒喚醒）
* **登入測試方式**：首頁預設導向 `/login/`，可自行註冊新帳號登入。

## 資料庫與功能重點

* **資料庫**：線上正式環境使用 PostgreSQL（透過環境變數 `DATABASE_URL` 連線；未設定時自動切換為本機 SQLite）。
* **資料儲存**：課程初始資料由 `config/data.json` 匯入，登入後的排課異動會自動同步至資料庫，也可按「儲存課表」手動同步。
* **後台管理**：管理員可於 `/admin/` 檢視與管理課程資料及 `User schedules` 排課紀錄。





## 本機執行方式（供選用測試）

以下步驟僅供在本機重新啟動測試，正式網站請直接使用上方 Render 網址。

```cmd
git clone https://github.com/11356015-pixel/school-timetable.git
cd school-timetable
python -m venv .venv
.venv\Scripts\activate

cd config
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata data.json
python manage.py runserver
```
* 啟動後開啟 `http://127.0.0.1:8000/`（本機預設使用全新建立的 SQLite 資料庫，不含線上帳號；於網站註冊新帳號登入後即可測試）。
* macOS / Linux 請改用 `python3 -m venv .venv` 建立虛擬環境，並以 `source .venv/bin/activate` 啟用。
* 本機執行時預設使用 SQLite 資料庫，系統會自動產生臨時 SECRET_KEY，無須額外設定環境變數。
* 重新啟動本機伺服器後可能需要重新登入，但已儲存的帳號及課表資料仍會保留。
* python manage.py loaddata data.json 僅需於首次建立本機資料庫時執行。