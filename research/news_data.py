"""Tải tiêu đề tin VNDirect (có mã, ngày, giờ) từ 2024-01-01 đến nay vào data/cache/news.pkl.gz.
Kho tin gắn mã của VNDirect chỉ bắt đầu từ 1/2024. Chạy: python research/news_data.py"""
import os, time, requests, pandas as pd

URL = "https://api-finfo.vndirect.com.vn/v4/news"
OUT = "data/cache/news.pkl.gz"
F = "newsId,newsDate,newsTime,newsGroup,newsType,tagCodes,newsTitle"


def week(a, b):
    out, page = [], 1
    while True:
        for k in range(5):
            try:
                j = requests.get(URL, params={"q": f"newsDate:gte:{a}~newsDate:lte:{b}", "size": 1000, "page": page, "fields": F},
                                 headers={"User-Agent": "Mozilla/5.0"}, timeout=90).json()
                break
            except Exception:
                if k == 4: raise
                time.sleep(3 * (k + 1))
        out += j["data"]
        if page >= j.get("totalPages", 1): return out
        page += 1


if __name__ == "__main__":
    old = pd.read_pickle(OUT) if os.path.exists(OUT) else pd.DataFrame()
    start = (pd.Timestamp(old.newsDate.max()) - pd.Timedelta(days=7)) if len(old) else pd.Timestamp("2024-01-01")
    rows = []
    for s in pd.date_range(start, pd.Timestamp.today(), freq="7D"):
        rows += week(s.date(), (s + pd.Timedelta(days=6)).date())
        print(s.date(), len(rows), flush=True)
    d = pd.concat([old, pd.DataFrame(rows)]).drop_duplicates("newsId", keep="last")
    d.to_pickle(OUT)
    print("tổng", len(d))
