# 🕸️ Web Crawler GUI — Matrix Edition

A Matrix-themed desktop recursive web crawler built with **Python**, **Tkinter**, **BeautifulSoup4**, and **Requests**.
Designed to recursively map internal URLs of a target domain with a real-time animated background and non-blocking multi-threading.

![App Screenshot](Screenshot.png)

## 🚀 Features

* **Recursive Link Discovery:** Automatically crawls internal paths (`href`) and resolves relative URLs (`/menu` -> `https://example.com`).
* **Matrix Rain Canvas Animation:** Real-time, lightweight falling code animation rendered natively on a `tk.Canvas` loop (`window.after`).
* **Smart URL Sanitization:** Strips trailing slashes, removes URL fragment identifiers (`#`), and automatically prepends `https://` when omitted.
* **Content-Type Filtering:** Validates `text/html` headers before parsing to safely skip non-HTML files (images, PDFs, archives).
* **Thread-Safe UI & State Locking:** Runs network requests on a background `daemon` thread, updates widgets safely via `window.after()`, and locks the scan button until the crawl finishes.

## 🛠️ Tech Stack

* **Language:** Python 3
* **GUI & Animation:** Tkinter (`Canvas`) & Pillow (`PIL`)
* **Web Scraping & HTTP:** `requests`, `beautifulsoup4`
* **Concurrency:** `threading`

## 📦 Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/BaranBasar/Web-Crawler-GUI
   cd Web-Crawler-GUI
   ```

2. **Install dependencies:**
   ```bash
   pip install requests beautifulsoup4 pillow
   ```

3. **Run the application:**
   ```bash
   python main.py
   ```

## ⚠️ Disclaimer

This tool is built strictly for **educational purposes** and authorized web mapping/security research.
Always obtain permission before crawling target websites and respect `robots.txt` policies.
