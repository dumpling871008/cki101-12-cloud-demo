# Flask Web App

這是一個使用 Flask 建立的基本網頁應用程式，並透過 Docker 及 Docker Compose 進行容器化部署。

## 功能介紹
- 訪問根目錄 `/` 會顯示「我是功能一」。
- 使用 Python 3.12 作為執行環境。
- 使用 Docker 將應用程式打包。
- 使用 Docker Compose 將容器的內部 `5000` port 映射至主機的 `80` port。

## 如何執行

1. **確保已經安裝 Docker 與 Docker Compose**
2. **在專案目錄下執行啟動指令：**
   ```bash
   docker-compose up -d --build
   ```
3. **打開瀏覽器**，造訪 `http://localhost` 即可看到畫面。

## 如何停止

```bash
docker-compose down
```
