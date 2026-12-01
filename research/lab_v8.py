"""V8 (PREREGISTRATION_V8.md): các cách trung hạn phải thắng quỹ E1VFVN30. Chạy từ thư mục gốc: python research/lab_v8.py"""
import sys, json, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
sys.path[:0] = [".", "research"]
import lab_steady as L, lab_v5 as V

G, cols, n = L.C.index, list(L.C.columns), L.n
R, NT, dead, CF = L.R, L.NT, L.dead, L.CF
i0 = int(G.searchsorted(pd.Timestamp("2018-01-01")))
END = pd.Timestamp("2026-11-24")
top100 = np.nan_to_num(L.LQ, nan=999) <= 100
P = lambda k, src: src.pivot(index="date", columns="sym", values=k).reindex(index=G, columns=cols)
pr = lambda q: q.where(top100).rank(axis=1, pct=True)

# ---------- điểm ----------
x = pd.read_pickle(V.OUT); z = V.extra(G, cols)
ep, roe = P("k_ep", z), P("k_roe", z)
prof = ep > 0
hist = L.C.notna().rolling(252).sum() >= 200
S = {"MOD": P("B20", x).rank(axis=1, pct=True).rolling(20, min_periods=1).mean(),
     "MOM": (CF.shift(21) / CF.shift(252) - 1).where(hist),
     "VAL": ep.where(prof),
     "QUA": roe.where(prof),
     "LV": -pd.DataFrame(R, G, cols).where(L.C.notna()).rolling(250, min_periods=200).std()}
S = {k: pr(v) for k, v in S.items()}
avg = lambda *ks: sum(S[k] for k in ks) / len(ks)  # thiếu một phần thì bỏ mã
S["VM"], S["QVM"], S["QVMM"] = avg("VAL", "MOM"), avg("QUA", "VAL", "MOM"), avg("QUA", "VAL", "MOM", "MOD")

ix = L.ix.set_index("date")["close"].reindex(G).ffill()
M4 = ((ix > ix.rolling(200).mean()) | ((ix > ix.rolling(50).mean()) & (ix > ix.shift(20)))).values
A200 = (ix > ix.rolling(200).mean()).values
er = L.etf.reindex(G).ffill().pct_change(fill_method=None).fillna(0).values


def port(Sm, filt=None, N=10, step=21, cost=.004, offs=(0, 5, 10, 15)):
    Sv = np.where(top100, Sm.values, np.nan); res = []
    for off in offs:
        w, cash, out = {}, 1.0, []
        for i in range(i0 + off, n):
            v0 = cash + sum(w.values()); r = R[i]
            for j in w: w[j] *= 1 + r[j]
            for j in [j for j in w if dead[i, j]]: cash += w.pop(j) * .7
            on = True if filt is None else bool(filt[i - 1])
            rev = (i - i0 - off) % step == 0 or (filt is not None and (filt[i - 1] != filt[i - 2] or (not on and w)))
            if rev:
                v = cash + sum(w.values())
                if on:
                    s = Sv[i - 1]; ok = ~np.isnan(s); od = np.argsort(-np.where(ok, s, -np.inf), kind="stable")[:ok.sum()]
                    rk = {j: q + 1 for q, j in enumerate(od)}
                    kp = [j for j in w if rk.get(j, 999) <= 3 * N or r[j] < -.065 or NT[i, j]]
                    new = [j for j in od if j not in w and r[j] <= .065 and not NT[i, j]][:max(0, N - len(kp))]
                else:
                    kp = [j for j in w if r[j] < -.065 or NT[i, j]]; new = []
                t = {j: v / max(N, len(kp) + len(new)) for j in kp + new}
                for j in w:
                    a = t.get(j, 0.)
                    if NT[i, j] or (r[j] < -.065 and a < w[j]) or (r[j] > .065 and a > w[j]): t[j] = w[j]
                ov = sum(t.values()) - v
                if ov > 0 and new:
                    f = max(0., 1 - ov / sum(t[j] for j in new))
                    for j in new: t[j] *= f
                fee = sum(abs(t.get(j, 0) - w.get(j, 0)) for j in {*t, *w}) * cost / 2
                w = {j: a * (1 - fee / v) for j, a in t.items() if a > 0}; cash = v - fee - sum(w.values())
            out.append((cash + sum(w.values())) / v0 - 1)
        res.append(pd.Series(out, G[i0 + off:]).reindex(G[i0:]).fillna(0))
    return pd.concat(res, axis=1).mean(axis=1)


def fundf(filt, fc=.001):
    st, out = False, []
    for i in range(i0, n):
        r = er[i] if st else 0.0
        new = bool(filt[i - 1])
        if new != st: r = (1 + r) * (1 - fc) - 1
        st = new; out.append(r)
    return pd.Series(out, G[i0:])


def sig():  # tín hiệu hiện tại V7 M4-E, để tham khảo
    import lab_news as Nw
    Nw.i0 = i0
    return Nw.sig(Nw.base)


ser = {"Quỹ (mua rồi giữ)": pd.Series(er, G)[i0:]}
for k in S:
    ser[k] = port(S[k]); ser[k + "+lọc"] = port(S[k], M4)
    print(k, flush=True)
ser["F-M4"], ser["F-200"] = fundf(M4), fundf(A200)
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    ser["Tín hiệu hiện tại (tham khảo)"] = sig()

PER = {"2019-22": ("2019-01-01", "2023-01-01"), "2023-26": ("2023-01-01", END), "4/24-11/26": ("2024-04-01", END), "2019-26": ("2019-01-01", END)}
cut = lambda q, a, b: q[(q.index >= pd.Timestamp(a)) & (q.index < pd.Timestamp(b))]
F = ser["Quỹ (mua rồi giữ)"]
res = {}
for k, q in ser.items():
    r = {}
    for p, (a, b) in PER.items(): r[f"năm {p}"] = round(V.stats(cut(q, a, b))["cagr"], 4)
    r["sụt 2019-26"] = round(V.stats(cut(q, *PER["2019-26"]))["maxdd"], 3)
    r["t với quỹ"] = round(V.tmon(cut(q, *PER["2019-26"]), cut(F, *PER["2019-26"])), 2) if q is not F else None
    res[k] = r
f0 = res["Quỹ (mua rồi giữ)"]
ok = {k: bool(all(r[f"năm {p}"] > f0[f"năm {p}"] for p in ("2019-22", "2023-26", "4/24-11/26")) and r["sụt 2019-26"] >= f0["sụt 2019-26"] and (r["t với quỹ"] or 0) >= 2.0)
      for k, r in res.items() if k not in ("Quỹ (mua rồi giữ)", "Tín hiệu hiện tại (tham khảo)")}
pd.set_option("display.width", 250)
print(pd.DataFrame(res).T.to_string())
yr = pd.DataFrame({k: (1 + q).groupby(q.index.year).prod() - 1 for k, q in ser.items()}).round(3)
print(yr.T.to_string())
win = max((k for k in ok if ok[k]), key=lambda k: res[k]["năm 2019-26"], default=None)
print("ĐẠT:", [k for k in ok if ok[k]], "CHỌN:", win)
json.dump({"table": res, "years": {k: {int(y): float(v) for y, v in yr[k].items()} for k in yr}, "pass": ok, "pick": win},
          open(f"research/v8_results{L.TAG}.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
pd.to_pickle(ser, f"research/v8_series{L.TAG}.pkl")
