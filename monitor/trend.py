from database import get_latency_trend, get_ssl_trend


def show_trends(websites: list[str], limit: int = 5):
    print("\n=== Trends Over Time ===")
    for url in websites:
        points = get_latency_trend(url, limit=limit)
        if not points:
            print(f"{url}: No history yet")
            continue

        latencies = [p["latency_ms"] for p in points if p["latency_ms"] is not None]
        avg_ms = round(sum(latencies) / len(latencies), 2) if latencies else 0.0
        min_ms = min(latencies) if latencies else 0.0
        max_ms = max(latencies) if latencies else 0.0
        series = " -> ".join(f"{p['latency_ms']}ms" for p in points)

        print(f"\nURL: {url}")
        print(f"  Latency Trend ({len(points)} runs): {series}")
        print(f"  Avg: {avg_ms}ms | Min: {min_ms}ms | Max: {max_ms}ms")