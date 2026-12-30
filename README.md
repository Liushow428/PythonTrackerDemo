# 二手書交易網站

PyTrack 展示用的小專案，以 Flask 建置，使用 8 個套件，目標環境是 Python 3.12。

`requirements.txt` 刻意保留舊版本，含有已知漏洞與版本衝突，**只用來展示，請勿部署到公開網站**。

## 套件用途

| 套件 | 用途 |
| --- | --- |
| flask、jinja2 | 網站與頁面 |
| pandas、numpy | 讀取書籍資料、計算折數 |
| pillow | 產生封面圖 |
| requests、urllib3 | 用 ISBN 查書名 |
| unidecode | 把中文書名轉成英文代碼 |

## 執行

原始清單有版本衝突，`pip install` 會失敗，要先修正衝突才能安裝。

```
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

開啟 http://127.0.0.1:5001
