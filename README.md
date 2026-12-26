# Zalvantic Website Monitor

A modular Python website monitoring tool that tracks uptime, latency, SSL certificate expiry, broken links, SEO basics, historical trends, and alert notifications.

## Features
- **Uptime & Latency Monitoring** (`monitor/uptime.py`)
- **SSL Certificate Checks** (`monitor/ssl_check.py`)
- **Broken Link Crawler** (`monitor/crawler.py`)
- **SEO Basics Checker** (`monitor/seo_check.py`)
- **Historical Trends** (`monitor/trend.py`)
- **Alert Rules & Notifications** (`monitor/alerts.py`, `monitor/notifier.py`)
- **SQLite Persistence** (`database.py`)

## Local Setup
1. Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1