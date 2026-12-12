"""Theo dõi TRÊN GIẤY cách chia 70% quỹ E1VFVN30 + 30% tín hiệu MUA/BÁN (V9 B2, PREREGISTRATION_LIVE_7030.md).

Phần tín hiệu lấy từ sổ tín hiệu (signals.replay). Chia lại 70/30 ở giá đóng cửa phiên đầu tiên của mỗi tháng,
phí 0.15% trên phần tiền chuyển (kiểm định V9 chia lại ở phiên cuối tháng; lệch một phiên để làm được bằng tay).
File này tách riêng để không đổi id của sổ tín hiệu.
"""
from __future__ import annotations

import pandas as pd

from . import signals

FUND_W, COST, CHECK = 0.7, 0.0015, 120


def _dd(v: pd.Series) -> float:
    return float((v / v.cummax() - 1).min()) if len(v) else 0.0


def build(w: dict, fund: pd.Series) -> dict | None:
    grid = w["c"].index
    days, _ = signals.valid(grid)
    pf = signals.replay(w, days, fund)
    if not pf["nav"]:
        return None
    sig = pd.Series([v for _, v in pf["nav"]], [d for d, _ in pf["nav"]])
    f = fund.reindex(grid).ffill().reindex(sig.index)
    rs, rf = sig.pct_change().fillna(0), f.pct_change(fill_method=None).fillna(0)
    a, b, vals, rebal = FUND_W, 1 - FUND_W, [], []
    mon = sig.index.to_period("M")
    for i in range(len(sig)):
        a, b = a * (1 + rf.iloc[i]), b * (1 + rs.iloc[i])
        if i > 0 and mon[i] != mon[i - 1]:  # phiên đầu tháng: chia lại 70/30
            v = a + b
            v -= abs(a - FUND_W * v) * 2 * COST
            a, b = FUND_W * v, (1 - FUND_W) * v
            rebal.append(sig.index[i].date().isoformat())
        vals.append(a + b)
    m = pd.Series(vals, sig.index)
    fv, sv = f / f.iloc[0], sig / sig.iloc[0]
    months = []
    for p, g in m.groupby(mon):
        k = g.index
        prev = m.index.get_loc(k[0]) - 1
        base = lambda s: s.iloc[prev] if prev >= 0 else 1.0
        months.append({"month": str(p), "mix": float(g.iloc[-1] / base(m) - 1), "fund": float(fv[k[-1]] / base(fv) - 1),
                       "sig": float(sv[k[-1]] / base(sv) - 1)})
    last = grid[-1]
    nxt = last + pd.offsets.BDay(1)
    return {"start": sig.index[0].date().isoformat(), "sessions": len(m) - 1, "check_at": CHECK,
            "mix": float(m.iloc[-1] - 1), "fund": float(fv.iloc[-1] - 1), "sig": float(sv.iloc[-1] - 1),
            "dd_mix": _dd(m), "dd_fund": _dd(fv), "dd_sig": _dd(sv), "w_fund": float(a / (a + b)),
            "rebal": rebal, "rebal_next": bool(nxt.month != last.month), "months": months}
