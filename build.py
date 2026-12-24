#!/usr/bin/env python3
"""Generate an IPTV M3U playlist from channels.json, checking each stream first.

Usage:
    python3 build.py            # check streams, write playlist.m3u (only working ones)
    python3 build.py --all      # include every channel without checking
    python3 build.py --serve    # generate, then serve this folder on http://0.0.0.0:8080
"""
import json
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(url: str, timeout: int = 10) -> bool:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            head = resp.read(4096).decode("utf-8", "ignore")
            return resp.status == 200 and "#EXTM3U" in head
    except Exception:
        return False


def build(include_all: bool = False) -> Path:
    data = json.loads((HERE / "channels.json").read_text(encoding="utf-8"))
    lines = ["#EXTM3U"]
    if data.get("epg_url"):
        lines[0] += f' x-tvg-url="{data["epg_url"]}"'
    kept = 0
    for ch in data["channels"]:
        ok = include_all or check(ch["url"])
        print(f"{'OK ' if ok else 'DEAD'}  {ch['name']}  {ch['url']}")
        if not ok:
            continue
        kept += 1
        attrs = f'tvg-name="{ch["name"]}" group-title="{ch.get("group", "其他")}"'
        if ch.get("logo"):
            attrs += f' tvg-logo="{ch["logo"]}"'
        lines.append(f"#EXTINF:-1 {attrs},{ch['name']}")
        lines.append(ch["url"])
    out = HERE / "playlist.m3u"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nWrote {out} with {kept} channel(s).")
    return out


if __name__ == "__main__":
    build(include_all="--all" in sys.argv)
    if "--serve" in sys.argv:
        import functools
        import http.server

        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(HERE))
        print("Serving at http://0.0.0.0:8080/playlist.m3u  (Ctrl+C to stop)")
        http.server.ThreadingHTTPServer(("0.0.0.0", 8080), handler).serve_forever()
