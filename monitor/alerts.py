def evaluate_site_alerts(
    url: str,
    uptime_res: dict,
    ssl_res: dict,
    broken_links: list,
    seo_res: dict,
    latency_threshold_ms: float = 2000.0,
    ssl_warning_days: int = 15,
) -> list[str]:
    alerts = []

    # 1. Uptime & Latency Rules
    if not uptime_res.get("is_online"):
        status = uptime_res.get("status_code")
        alerts.append(f"[ALERT - UPTIME] {url} is DOWN or unreachable (status={status})")
    else:
        latency = uptime_res.get("latency_ms")
        if isinstance(latency, (int, float)) and latency > latency_threshold_ms:
            alerts.append(
                f"[ALERT - LATENCY] {url} response is slow ({latency}ms > {latency_threshold_ms}ms)"
            )

    # 2. SSL Certificate Rules
    ssl_valid = ssl_res.get("ssl_valid")
    days_left = ssl_res.get("days_remaining")
    if not ssl_valid:
        alerts.append(f"[ALERT - SSL] Invalid SSL certificate for {url}")
    elif isinstance(days_left, (int, float)) and days_left <= ssl_warning_days:
        alerts.append(
            f"[ALERT - SSL] SSL certificate for {url} expires in {days_left} days"
        )

    # 3. Broken Links Rule
    if broken_links:
        alerts.append(
            f"[ALERT - BROKEN LINKS] {url} has {len(broken_links)} broken link(s)"
        )

    # 4. SEO Basics Rules
    if seo_res.get("error"):
        alerts.append(f"[ALERT - SEO] Could not analyze SEO for {url}: {seo_res['error']}")
    else:
        if not seo_res.get("title"):
            alerts.append(f"[ALERT - SEO] Missing <title> tag on {url}")
        if not seo_res.get("has_meta_description"):
            alerts.append(f"[ALERT - SEO] Missing meta description on {url}")
        if (seo_res.get("h1_count") or 0) == 0:
            alerts.append(f"[ALERT - SEO] Missing <h1> tag on {url}")
        if (seo_res.get("images_missing_alt") or 0) > 0:
            alerts.append(
                f"[ALERT - SEO] {seo_res['images_missing_alt']} image(s) missing alt text on {url}"
            )

    return alerts