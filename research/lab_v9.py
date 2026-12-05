"""V9 (PREREGISTRATION_V9.md): trộn quỹ với tín hiệu / danh sách ổn định. Chạy sau lab_v8.py: python research/lab_v9.py"""
import sys, io, json, contextlib, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
sys.path[:0] = [".", "research"]
with contextlib.redirect_stdout(io.StringIO()):
    import lab_news as N
V = N.V
ser = pd.read_pickle(f"research/v8_series{N.L.TAG}.pkl")
fund, sig = ser["Quỹ (mua rồi giữ)"], ser["Tín hiệu hiện tại (tham khảo)"]
N.i0 = int(N.G.searchsorted(pd.Timestamp("2018-01-01")))
steady = N.steady(N.S0)
parts = pd.DataFrame({"fund": fund, "sig": sig, "steady": steady}).dropna()
MIX = {"B1": {"fund": .5, "sig": .5}, "B2": {"fund": .7, "sig": .3}, "B3": {"fund": .5, "steady": .5},
       "B4": {"fund": .7, "steady": .3}, "B5": {"fund": .5, "sig": .25, "steady": .25}, "B6": {"fund": .3, "sig": .35, "steady": .35}}


def mix(wt, cost=.0015):
    k = list(wt); tgt = np.array([wt[c] for c in k]); r = parts[k].values; w = tgt.copy(); out = []
    mon = parts.index.to_period("M")
    for i in range(len(parts)):
        v0 = w.sum(); w = w * (1 + r[i]); v = w.sum()
        if i + 1 < len(parts) and mon[i + 1] != mon[i]:  # về tỉ lệ gốc ở phiên cuối tháng
            fee = np.abs(w - tgt * v).sum() * cost; v -= fee; w = tgt * v
        out.append(v / v0 - 1)
    return pd.Series(out, parts.index)


res_s = {"Quỹ": parts.fund, "Tín hiệu": parts.sig, "Danh sách ổn định": parts.steady} | {k: mix(w) for k, w in MIX.items()}
END = pd.Timestamp("2026-11-24")
PER = {"2019-26": ("2019-01-01", END), "2019-22": ("2019-01-01", "2023-01-01"), "2023-26": ("2023-01-01", END), "4/24-11/26": ("2024-04-01", END)}
cut = lambda q, a, b: q[(q.index >= pd.Timestamp(a)) & (q.index < pd.Timestamp(b))]
res = {}
for k, q in res_s.items():
    r = {f"năm {p}": round(V.stats(cut(q, a, b))["cagr"], 4) for p, (a, b) in PER.items()}
    r["sụt 2019-26"] = round(V.stats(cut(q, *PER["2019-26"]))["maxdd"], 3)
    r["lời / sụt"] = round(r["năm 2019-26"] / -r["sụt 2019-26"], 2)
    res[k] = r
f = res["Quỹ"]
ok = {k: bool(res[k]["năm 2019-26"] > f["năm 2019-26"] and res[k]["sụt 2019-26"] >= f["sụt 2019-26"]
              and res[k]["năm 2023-26"] >= f["năm 2023-26"] - .03 and res[k]["năm 4/24-11/26"] >= f["năm 4/24-11/26"] - .03) for k in MIX}
win = max((k for k in ok if ok[k]), key=lambda k: res[k]["lời / sụt"], default=None)
pd.set_option("display.width", 250)
print(pd.DataFrame(res).T.to_string())
yr = pd.DataFrame({k: (1 + q).groupby(q.index.year).prod() - 1 for k, q in res_s.items()}).round(3)
print(yr.T.to_string())
print("ĐẠT:", [k for k in ok if ok[k]], "CHỌN:", win)
json.dump({"mixes": MIX, "table": res, "years": {k: {int(y): float(v) for y, v in yr[k].items()} for k in yr}, "pass": ok, "pick": win},
          open(f"research/v9_results{N.L.TAG}.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
