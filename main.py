import time
import schedule
from urllib.parse import urlparse
from monitor.uptime import check_website
from monitor.ssl_check import check_ssl
from monitor.crawler import find_broken_links
from monitor.seo_check import check_seo_basics
from monitor.trend import show_trends
from monitor.alerts import evaluate_site_alerts
from monitor.notifier import send_alert_notification
from database import (
    init_db,
    save_uptime_result,
    save_ssl_result,
    save_broken_link_result,
    save_seo_result,
    save_alert,
)

WEBSITES = [
    "https://google.com",
    "https://github.com",
    "https://python.org",
]


def run_checks():
    print("\n--- Running Scheduled Site, SSL, Broken Link & SEO Checks ---")
    all_alerts = []

    for url in WEBSITES:
        uptime_res = check_website(url)
        save_uptime_result(uptime_res)
        print(
            f"[Uptime] {url} -> Status: {uptime_res['status_code']}, Latency: {uptime_res['latency_ms']}ms"
        )

        domain = urlparse(url).netloc
        ssl_res = check_ssl(domain)
        save_ssl_result(ssl_res)
        print(
            f"[SSL] {domain} -> Valid: {ssl_res['ssl_valid']}, Days Left: {ssl_res['days_remaining']}"
        )

        broken_links = find_broken_links(url, max_links=15, delay_seconds=0.5)
        for item in broken_links:
            save_broken_link_result(item)
        print(f"[Broken Links] {url} -> Found: {len(broken_links)}")

        seo_res = check_seo_basics(url)
        save_seo_result(seo_res)
        print(
            f"[SEO] {url} -> Title Len: {seo_res['title_length']}, "
            f"Meta Desc: {seo_res['has_meta_description']}, "
            f"H1: {seo_res['h1_count']}, Missing Alt: {seo_res['images_missing_alt']}"
        )

        site_alerts = evaluate_site_alerts(
            url=url,
            uptime_res=uptime_res,
            ssl_res=ssl_res,
            broken_links=broken_links,
            seo_res=seo_res,
        )
        all_alerts.extend(site_alerts)

    for alert in all_alerts:
        save_alert(alert)

    show_trends(WEBSITES, limit=5)
    send_alert_notification(all_alerts, total_sites=len(WEBSITES))
    print("--- Checks Completed & Saved to DB ---")


if __name__ == "__main__":
    init_db()
    schedule.every(1).minutes.do(run_checks)
    print("🚀 Website Monitor Scheduler Started! Press Ctrl+C to stop.")
    run_checks()

    while True:
        schedule.run_pending()
        time.sleep(1)