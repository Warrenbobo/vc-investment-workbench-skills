#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""web_fetch_fallback.py — 取证式正文抓取：HTTP GET -> 原始件落盘 -> 正文抽取 -> 关键词切片。

用途：内置抽取通道不可用、站点反爬 403、或需要保留原始件以便复核时使用。
设计取向是取证而非摘要：原始件一律落盘，只做关键词上下文切片，不引入 LLM 摘要。

用法:
    python web_fetch_fallback.py URL [URL ...] [--kw 词1,词2] [--chars 8000] [--out DIR]

依赖: 标准库 + 可选 bs4 / pymupdf（缺失时分别退化为正则抽取 / 明确报错）。
"""
from __future__ import annotations

import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")


def fetch(url: str, out_dir: str, timeout: int = 30) -> tuple[str, int]:
    """Download one URL. Returns (local_path, http_code). Uses curl so proxy/VPN/TLS
    behaviour matches the shell environment rather than Python's requests stack."""
    digest = hashlib.sha1(url.encode("utf-8")).hexdigest()[:12]
    ext = ".pdf" if url.lower().split("?")[0].endswith(".pdf") else ".html"
    path = os.path.join(out_dir, f"{digest}{ext}")
    if not shutil.which("curl"):
        raise RuntimeError("curl not found on PATH")
    proc = subprocess.run(
        ["curl", "-sS", "-L", "-m", str(timeout), "-A", UA,
         "-o", path, "-w", "%{http_code}", url],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    try:
        return path, int(proc.stdout.strip() or 0)
    except ValueError:
        return path, 0


def html_to_text(raw_bytes: bytes) -> str:
    try:
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(raw_bytes, "html.parser")
        for tag in soup(["script", "style", "noscript", "nav", "footer", "svg"]):
            tag.decompose()
        text = soup.get_text("\n")
    except Exception:
        s = raw_bytes.decode("utf-8", "ignore")
        s = re.sub(r"(?is)<(script|style|noscript).*?</\1>", " ", s)
        s = re.sub(r"(?s)<[^>]+>", "\n", s)
        text = s
    text = re.sub(r"[ \t\u00a0]+", " ", text)
    text = re.sub(r"\n\s*\n+", "\n", text)
    return text.strip()


def pdf_to_text(path: str) -> str:
    try:
        import pymupdf
    except ImportError:
        try:
            import fitz as pymupdf  # type: ignore
        except ImportError:
            raise RuntimeError("pymupdf missing: pip install pymupdf")
    with pymupdf.open(path) as doc:
        return "\n".join(page.get_text() for page in doc)


def extract(path: str) -> str:
    if path.endswith(".pdf"):
        return pdf_to_text(path)
    with open(path, "rb") as fh:
        return html_to_text(fh.read())


def keyword_slices(text: str, keywords: list[str], width: int = 220,
                   max_hits: int = 40) -> list[str]:
    """Context windows around keyword hits — the cheap substitute for a summarizer:
    keeps the exact sentence so every claim stays traceable to its source page."""
    if not keywords:
        return []
    out, seen = [], set()
    for kw in keywords:
        for m in re.finditer(re.escape(kw), text, re.IGNORECASE):
            lo = max(0, m.start() - width // 2)
            hi = min(len(text), m.end() + width // 2)
            snippet = text[lo:hi].replace("\n", " ").strip()
            key = snippet[:80]
            if key not in seen:
                seen.add(key)
                out.append(snippet)
            if len(out) >= max_hits:
                return out
    return out


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--kw", default="")
    ap.add_argument("--chars", type=int, default=8000)
    ap.add_argument("--out", default=os.path.join(os.getcwd(), "web_fetch_out"))
    args = ap.parse_args(argv)

    raw_dir = os.path.join(args.out, "raw")
    os.makedirs(raw_dir, exist_ok=True)
    keywords = [k.strip() for k in args.kw.split(",") if k.strip()]

    for url in args.urls:
        print("=" * 78)
        print("URL:", url)
        try:
            path, code = fetch(url, raw_dir)
        except Exception as exc:  # noqa: BLE001
            print("  FETCH_FAILED:", exc)
            continue
        size = os.path.getsize(path) if os.path.exists(path) else 0
        print(f"  HTTP={code} bytes={size} raw={path}")
        if code != 200 or size < 500:
            print("  SKIP: non-200 or too small (likely bot-wall) — switch to a first-party source")
            continue
        try:
            text = extract(path)
        except Exception as exc:  # noqa: BLE001
            print("  EXTRACT_FAILED:", exc)
            continue
        print(f"  chars={len(text)}")
        hits = keyword_slices(text, keywords)
        if hits:
            for h in hits:
                print("  -", h[:400])
        else:
            print(text[: args.chars])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
