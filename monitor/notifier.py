import os
import smtplib
from email.message import EmailMessage


def send_alert_notification(alerts: list[str], total_sites: int):
    print("\n=== Notification Summary (" + "Tell People What Matters" + ") ===")
    print(f"Sites Monitored: {total_sites} | Alerts Triggered: {len(alerts)}")

    if not alerts:
        print("Status: All monitored checks passed alert rules.")
        return

    for alert in alerts:
        print(f"  -> {alert}")

    smtp_host = os.getenv("SMTP_HOST")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    smtp_user = os.getenv("SMTP_USER")
    smtp_pass = os.getenv("SMTP_PASS")
    alert_to = os.getenv("ALERT_EMAIL_TO")

    if smtp_host and smtp_user and smtp_pass and alert_to:
        msg = EmailMessage()
        msg["Subject"] = f"Site Monitor Alert: {len(alerts)} issue(s) detected"
        msg["From"] = smtp_user
        msg["To"] = alert_to
        msg.set_content("\n".join(alerts))

        try:
            with smtplib.SMTP(smtp_host, smtp_port, timeout=10) as server:
                server.starttls()
                server.login(smtp_user, smtp_pass)
                server.send_message(msg)
            print(f"Email alert sent to {alert_to}")
        except Exception as exc:
            print(f"Email alert failed: {exc}")
    else:
        print("Email not configured (set SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, ALERT_EMAIL_TO to enable).")