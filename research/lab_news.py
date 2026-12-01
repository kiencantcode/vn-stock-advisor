"""Tin tức có giúp không? (PREREGISTRATION_NEWS.md). Chạy từ thư mục gốc: python research/lab_news.py"""
import sys, re, json, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
sys.path[:0] = [".", "research"]
import lab_steady as L, lab_v5 as V

G, cols, n = L.C.index, list(L.C.columns), L.n
R, NT, dead = L.R, L.NT, L.dead
T0, H1, END = pd.Timestamp("2024-04-01"), pd.Timestamp("2025-07-01"), pd.Timestamp("2026-11-24")
i0 = int(G.searchsorted(T0))

# ---------- tin -> phiên ----------
d = pd.read_pickle("data/cache/news.pkl.gz")
d = d[d.tagCodes.fillna("") != ""].copy()
d["t"] = d.newsTitle.fillna("").str.lower()
day = pd.to_datetime(d.newsDate) + pd.to_timedelta((d.newsTime.fillna("00:00:00") >= "18:00:00").astype(int), unit="D")
d["i"] = G.searchsorted(day)  # phiên vào đúng ngày hoặc phiên kế tiếp
d = d[d.i < n]
d = d.assign(sym=d.tagCodes.str.split(",")).explode("sym")
d["sym"] = d.sym.str.strip()
d = d[d.sym.isin(cols)]

PRESS = d.newsType.isin(["stock_news", "company_news"])
GOOD = r"lãi|tăng trưởng|kỷ lục|vượt|trúng thầu|mua ròng|tăng mạnh|khả quan|tích cực|cao nhất|hồi phục|ký kết|mở rộng|cổ tức|bứt phá|khởi sắc"
BAD = r"lỗ|giảm|sụt|bán ròng|phạt|vi phạm|khởi tố|bắt|nợ|chậm|cảnh báo|kiểm soát|đình chỉ|thấp nhất|lao dốc|bốc hơi|điều tra|thua|rủi ro|tiêu cực"
SERIOUS = r"xử phạt|vi phạm hành chính|khởi tố|bắt tạm giam|diện cảnh báo|diện kiểm soát|đình chỉ|hủy niêm yết|huỷ niêm yết|chậm thanh toán|chậm trả|không thanh toán|ngoại trừ|truy thu"
tt = d.t.str.replace("lãi suất", "", regex=False)
INS = d.newsType.isin(["investor_trans_register", "investor_transaction"])
d["n1"] = PRESS.astype(float)
d["n2"] = np.where(INS, tt.str.contains(r"đăng ký mua|đã mua").astype(int) - tt.str.contains(r"đăng ký bán|đã bán").astype(int), 0)
d["n3"] = np.where(PRESS, tt.str.count(GOOD) - tt.str.count(BAD), 0)
d["n4"] = np.where(d.newsType == "company_report", tt.str.contains(r"cao hơn dự phóng|beat").astype(int) - tt.str.contains(r"thấp hơn dự phóng|miss").astype(int), 0)
d["n5"] = tt.str.contains(SERIOUS).astype(float)


def mat(k, win):
    m = np.zeros((n, len(cols)))
    g = d.groupby(["i", "sym"])[k].sum()
    m[g.index.get_level_values(0), [cols.index(s) for s in g.index.get_level_values(1)]] = g.values
    return pd.DataFrame(m, G, cols).rolling(win, min_periods=1).sum()


N = {"N1": mat("n1", 20), "N2": mat("n2", 60), "N3": mat("n3", 20), "N4": mat("n4", 60), "N5": mat("n5", 20)}
SIGN = {"N1": 1, "N2": 1, "N3": 1, "N4": 1, "N5": -1}

# ---------- điểm hiện tại (giống lab_v7) ----------
x = pd.read_pickle(V.OUT); top100 = np.nan_to_num(L.LQ, nan=999) <= 100
P = lambda k, src: src.pivot(index="date", columns="sym", values=k).reindex(index=G, columns=cols)
ix = L.ix.set_index("date")["close"].reindex(G).ffill()
M4 = ((ix > ix.rolling(200).mean()) | ((ix > ix.rolling(50).mean()) & (ix > ix.shift(20)))).values
trend = (L.CF > L.CF.rolling(50, min_periods=40).mean()).values
z = V.extra(G, cols)
ep, eg, fn, up = [np.nan_to_num(P(k, z).values, nan=-9) for k in ("k_ep", "k_eg250", "f_net20", "v_up20")]
s = P("B20", x).rank(axis=1, pct=True).rolling(20, min_periods=1).mean().where(top100)
base = (np.nan_to_num(s.rank(axis=1, ascending=False).values, nan=999) <= 10) & trend & (ep > 0) & (eg > 0) & (fn > 0) & (up > .5)
er = L.etf.reindex(G).ffill().pct_change(fill_method=None).fillna(0).values

# ---------- giai đoạn 1 ----------
F20 = (L.CF.shift(-20) / L.CF - 1).where(top100)
months = [i for i in range(i0, n) if G[i] < END - pd.Timedelta(days=31) and (i == i0 or G[i].month != G[i - 1].month)]


def ic(i, k):
    m = top100[i] & ~np.isnan(F20.values[i]) & ~np.isnan(s.values[i])
    f = pd.Series(N[k].values[i, m]).rank(pct=True); y = pd.Series(F20.values[i, m]).rank(pct=True); q = pd.Series(s.values[i, m]).rank(pct=True)
    b = np.polyfit(q, f, 1); res = f - np.polyval(b, q)
    return f.corr(y), res.corr(y)


st1 = {}
for k in N:
    a = np.array([ic(i, k) for i in months])
    t = lambda v: float(np.nanmean(v) / np.nanstd(v, ddof=1) * np.sqrt(np.isfinite(v).sum()))
    st1[k] = {"ic": round(float(np.nanmean(a[:, 0])), 4), "t": round(t(a[:, 0]), 2), "ic riêng": round(float(np.nanmean(a[:, 1])), 4), "t riêng": round(t(a[:, 1]), 2),
              "phủ (tỉ lệ mã có tin)": round(float((N[k].values[months] != 0)[top100[months]].mean()), 3)}
    st1[k]["đạt"] = bool(SIGN[k] * st1[k]["t riêng"] >= 2.0)
print(pd.DataFrame(st1).T.to_string(), "\nsố tháng:", len(months))

# ---------- giai đoạn 2 ----------
def steady(S):
    L.i0 = i0
    return L.sim(S, 100, 5, 6)


def sig(b):
    pos, cash, ev, eq, out = {}, 1.0, 0.0, 1.0, []
    sg = b & M4[:, None]; sc = s.values
    for i in range(i0, n):
        for j in pos: pos[j][0] *= 1 + R[i, j]
        ev *= 1 + er[i]
        for j in [j for j in pos if dead[i, j]]: cash += pos.pop(j)[0] * .7
        for j in [j for j, (v, t) in pos.items() if i - t >= 20 and not sg[i - 1, j] and not NT[i, j] and R[i, j] >= -.065]:
            cash += pos.pop(j)[0] * (1 - .002)
        tot = cash + ev + sum(v for v, t in pos.values())
        cand = [j for j in np.argsort(-np.nan_to_num(sc[i - 1], nan=-9)) if sg[i - 1, j] and j not in pos and not NT[i, j] and R[i, j] <= .065]
        for j in cand[:6 - len(pos)]:
            a = tot / 6
            if cash < a and ev > 0: q = min(ev, a - cash); ev -= q; cash += q * (1 - .001)
            a = min(a, cash)
            if a <= 0: break
            cash -= a; pos[j] = [a * (1 - .002), i]
        if M4[i - 1] and cash > 0: ev += cash * (1 - .001); cash = 0.0
        elif ev > 0 and not M4[i - 1]: cash += ev * (1 - .001); ev = 0.0
        new = cash + ev + sum(v for v, t in pos.values()); out.append(new / eq - 1); eq = new
    return pd.Series(out, G[i0:])


flag = N["N5"].values > 0
S0 = s.values
ser = {"S0": steady(S0), "S-X": steady(np.where(flag, np.nan, S0)), "G0": sig(base), "G-X": sig(base & ~flag)}
for k in [k for k in N if st1[k]["đạt"]]:
    nr = (SIGN[k] * N[k]).where(top100).rank(axis=1, pct=True)
    ser[f"S-{k}"] = steady((.75 * s + .25 * nr).values)
    ser[f"G-{k}"] = sig(base & (np.nan_to_num(nr.values) >= .5))
ser["Quỹ"] = pd.Series(er, G)[i0:]
cut = lambda q, a, b: q[(q.index >= a) & (q.index < b)]
res = {}
for k, q in ser.items():
    q = cut(q, T0, END); r = {}
    for p, (a, b) in {"nửa 1": (T0, H1), "nửa 2": (H1, END), "cả": (T0, END)}.items():
        stt = V.stats(cut(q, a, b)); r[f"năm {p}"] = round(stt["cagr"], 4)
    r["sụt cả"] = round(V.stats(q)["maxdd"], 3)
    ref = "S0" if k.startswith("S") else "G0"
    r["t với bản hiện tại"] = round(V.tmon(q, cut(ser[ref], T0, END)), 2) if k not in ("S0", "G0", "Quỹ") else None
    res[k] = r
ok = {}
for k, r in res.items():
    if k in ("S0", "G0", "Quỹ"): continue
    b0 = res["S0" if k.startswith("S") else "G0"]
    ok[k] = bool(r["năm nửa 1"] > b0["năm nửa 1"] and r["năm nửa 2"] > b0["năm nửa 2"] and r["sụt cả"] >= b0["sụt cả"] - .03 and (r["t với bản hiện tại"] or 0) >= 1.65)
print(pd.DataFrame(res).T.to_string())
pick = {g: max((k for k in ok if ok[k] and k.startswith(g)), key=lambda k: res[k]["năm cả"], default=None) for g in "SG"}
print("ĐẠT:", [k for k in ok if ok[k]], "CHỌN:", pick)
json.dump({"stage1": st1, "months": len(months), "table": res, "pass": ok, "pick": pick},
          open(f"research/news_results{L.TAG}.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
