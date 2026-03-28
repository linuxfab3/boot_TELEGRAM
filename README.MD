# boot_TELEGRAM

作者 GitHub: [linuxfab](https://github.com/linuxfab)
最後更新時間: 2026-03-28 16:36:00

這是一個專為 Windows 環境設計的 Python 腳本，用於在執行時將系統元數據（執行日期、時間與機器名稱）透過 Telegram Bot 發送至指定的對話。

## 功能特點
- **即時通知**: 執行腳本後立即發送 Telegram 訊息。
- **環境感知**: 自動偵測 Windows 機器名稱與當前系統時間。
- **安全性**: 使用 `.env` 檔案管理敏感的 API 金鑰與 Chat ID。

## 安裝指南

1. **複製原始碼**:
   ```bash
   git clone https://github.com/linuxfab/boot_TELEGRAM.git
   ```

2. **安裝依賴**:
   使用 pip 安裝所需的套件：
   ```bash
   pip install -r requirements.txt
   ```

3. **配置環境變數**:
   將 `.env.example` 重新命名為 `.env` 並填入你的 Bot Token 與 Chat ID。
   - `TELEGRAM_BOT_TOKEN`: 由 [@BotFather](https://t.me/botfather) 取得。
   - `TELEGRAM_CHAT_ID`: 可透過 [@userinfobot](https://t.me/userinfobot) 取得。

## 使用方式
直接執行 Python 腳本：
```bash
python main.py
```

## 專案結構
- `main.py`: 核心邏輯腳本。
- `requirements.txt`: 依賴套件表。
- `.env.example`: 環境變數模板。
- `agent-logs.md`: 修改日誌。
