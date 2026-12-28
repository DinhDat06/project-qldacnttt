"""
WBS-3.2.1 (Issue #19): Bộ trích xuất đặc trưng cấu trúc URL (Lexical / Domain / Host).
Dùng chung cho cả quá trình huấn luyện (Training) và suy luận (Inference / FastAPI).
"""

from __future__ import annotations

import ipaddress
import math
import re
from collections import Counter
from typing import Iterable
from urllib.parse import parse_qs, urlparse

SUSPICIOUS_KEYWORDS = (
    "login",
    "signin",
    "verify",
    "update",
    "secure",
    "account",
    "banking",
    "confirm",
    "password",
    "paypal",
    "webscr",
    "ebayisapi",
)

URL_SHORTENERS = {
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "goo.gl",
    "ow.ly",
    "is.gd",
    "buff.ly",
    "adf.ly",
    "cutt.ly",
    "rebrand.ly",
}

FEATURE_NAMES: tuple[str, ...] = (
    # Lexical features
    "url_length",
    "num_dots",
    "num_hyphens",
    "num_underscores",
    "num_slashes",
    "num_question_marks",
    "num_equals",
    "num_at_symbols",
    "num_ampersands",
    "num_digits",
    "digit_ratio",
    "special_char_count",
    "url_entropy",
    "suspicious_keyword_count",
    # Domain & Host features
    "has_https",
    "host_length",
    "is_ip_address",
    "num_subdomains",
    "has_port",
    "tld_length",
    "is_shortener",
    # Path & Query features
    "path_length",
    "query_length",
    "num_query_params",
)


def _shannon_entropy(text: str) -> float:
    if not text:
        return 0.0
    counts = Counter(text)
    length = len(text)
    return round(
        -sum((count / length) * math.log2(count / length) for count in counts.values()),
        4,
    )


def _normalize_url(raw_url: str) -> str:
    url = (raw_url or "").strip()
    if not url:
        raise ValueError("URL đầu vào không được để trống.")
    if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", url):
        url = f"http://{url}"
    return url


def _is_ip_host(host: str) -> int:
    if not host:
        return 0
    clean_host = host.strip("[]")
    try:
        ipaddress.ip_address(clean_host)
        return 1
    except ValueError:
        return 0


def extract_url_features(raw_url: str) -> dict[str, float | int]:
    """Trích xuất vector đặc trưng dạng dict (khóa cố định theo FEATURE_NAMES)."""
    url = _normalize_url(raw_url)
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    path = parsed.path or ""
    query = parsed.query or ""
    lower_url = url.lower()

    url_len = len(url)
    num_digits = sum(ch.isdigit() for ch in url)
    special_chars = sum(not ch.isalnum() for ch in url)

    host_parts = [p for p in host.split(".") if p]
    is_ip = _is_ip_host(host)
    if is_ip or len(host_parts) <= 2:
        num_subdomains = 0
    else:
        num_subdomains = len(host_parts) - 2

    tld_length = 0 if (is_ip or not host_parts) else len(host_parts[-1])

    return {
        # Lexical
        "url_length": url_len,
        "num_dots": url.count("."),
        "num_hyphens": url.count("-"),
        "num_underscores": url.count("_"),
        "num_slashes": url.count("/"),
        "num_question_marks": url.count("?"),
        "num_equals": url.count("="),
        "num_at_symbols": url.count("@"),
        "num_ampersands": url.count("&"),
        "num_digits": num_digits,
        "digit_ratio": round(num_digits / url_len, 4) if url_len else 0.0,
        "special_char_count": special_chars,
        "url_entropy": _shannon_entropy(url),
        "suspicious_keyword_count": sum(kw in lower_url for kw in SUSPICIOUS_KEYWORDS),
        # Domain & Host
        "has_https": 1 if parsed.scheme.lower() == "https" else 0,
        "host_length": len(host),
        "is_ip_address": is_ip,
        "num_subdomains": num_subdomains,
        "has_port": 1 if parsed.port is not None else 0,
        "tld_length": tld_length,
        "is_shortener": 1 if host in URL_SHORTENERS else 0,
        # Path & Query
        "path_length": len(path),
        "query_length": len(query),
        "num_query_params": len(parse_qs(query, keep_blank_values=True)),
    }


def extract_feature_vector(raw_url: str) -> list[float | int]:
    """Trả về list giá trị theo đúng thứ tự FEATURE_NAMES cho mô hình ML."""
    feat_dict = extract_url_features(raw_url)
    return [feat_dict[name] for name in FEATURE_NAMES]


def extract_batch(urls: Iterable[str]) -> list[dict[str, float | int]]:
    """Trích xuất đặc trưng cho toàn bộ tập dữ liệu URL."""
    return [extract_url_features(u) for u in urls]


if __name__ == "__main__":
    sample_urls = [
        "https://www.google.com/search?q=phishing",
        "http://192.168.1.10/secure-login/verify-account.php?id=123&confirm=1",
        "https://bit.ly/3xFakeLink",
    ]
    for u in sample_urls:
        vec = extract_feature_vector(u)
        assert len(vec) == len(FEATURE_NAMES)
        print(f"OK | {u} -> {len(vec)} features")
