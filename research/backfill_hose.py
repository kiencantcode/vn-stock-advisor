"""Sửa thiên lệch sống sót: tìm mọi mã từng giao dịch trên HOSE từ 2013 (theo sàn ghi ở từng ngày của VNDirect),
tải toàn bộ lịch sử các mã còn thiếu, lưu bản đầy đủ ra data/cache/vnd_px_full.pkl.gz (không đụng kho của trang).
Chạy: python research/backfill_hose.py"""
import sys; sys.path.insert(0, ".")
import pandas as pd
from advisor import vnd, extra

old = pd.read_pickle(vnd.PATH)
seen = set()
for a in pd.date_range("2013-01-01", "2026-11-30", freq="14D"):
    b = a + pd.Timedelta(days=13)
    d = vnd._get("stock_prices", q=f"floor:HOSE~date:gte:{a.date()}~date:lte:{b.date()}", size=5000, fields="code,type")
    seen |= set(d.loc[d["type"] == "STOCK", "code"]) if "type" in d else set(d["code"])
    print(a.date(), len(seen), flush=True)
miss = sorted(seen - set(old["code"]))
print("thiếu", len(miss), miss, flush=True)
parts = vnd._many(miss)
full = pd.concat([old, *parts]).drop_duplicates(["code", "date"], keep="last").sort_values(["code", "date"]).reset_index(drop=True)
full.to_pickle("data/cache/vnd_px_full.pkl.gz", compression="gzip")
print("đã lưu", full.code.nunique(), "mã", flush=True)
extra.update(miss)  # khối ngoại + chỉ số tài chính cho các mã thêm (chỉ thêm vào kho, trang không dùng các mã này)
print("xong khối ngoại / chỉ số", flush=True)
