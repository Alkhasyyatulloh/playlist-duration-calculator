import argparse
def parse_duration(text):
    total = 0
    for part in str(text).strip().split(":"): total = total * 60 + int(part)
    return total
def format_duration(seconds):
    seconds = int(round(seconds)); h, rem = divmod(seconds, 3600); m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"
def summarize(durations):
    secs = [parse_duration(d) for d in durations]
    total = sum(secs)
    return {"count": len(secs), "total_seconds": total, "total": format_duration(total),
            "average": format_duration(total / len(secs)) if secs else "0:00",
            "at_speed": {str(sp): format_duration(total / sp) for sp in (1.25, 1.5, 2.0)}}
def main(argv=None):
    p = argparse.ArgumentParser(description="Playlist total duration")
    p.add_argument("durations", nargs="+"); a = p.parse_args(argv)
    r = summarize(a.durations)
    print(f"{r['count']} items, total {r['total']}, average {r['average']}")
    for sp, t in r["at_speed"].items(): print(f"at {sp}x: {t}")
    return 0
if __name__ == "__main__": raise SystemExit(main())
