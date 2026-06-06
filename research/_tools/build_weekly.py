#!/usr/bin/env python3
"""ISO주(월~일) 기준 주간 검증 시장표 생성.
사용: python3 build_weekly.py YEAR > ../_data/YEAR-weekly.md
원천: research/_data/raw/ (FRED csv, Yahoo *_wk.json)
"""
import csv, json, datetime, sys, os

DIR = os.path.join(os.path.dirname(__file__), "..", "_data", "raw") + os.sep

def load_fred(name):
    out = {}
    try:
        with open(DIR+name+".csv") as f:
            r = csv.reader(f); next(r)
            for row in r:
                if len(row) < 2 or row[1] in ("", "."): continue
                dt = datetime.date.fromisoformat(row[0])
                out[dt.isocalendar()[:2]] = float(row[1])  # last of week wins
    except FileNotFoundError:
        pass
    return out

def load_yahoo_daily(name, year):
    """일별 ^KS11/^KQ11 → KST 날짜 기준 ISO주 마지막 거래일 종가.
    (주의: 1wk 봉은 월요일=KST 00:00=UTC 일요일로 binning이 한 주 당겨지는 버그가 있어
     반드시 일별 데이터 + KST(+9h) 보정으로 주간 종가를 계산한다.)"""
    out = {}
    path = DIR+f"{name}_{year}_daily.json"
    with open(path) as f:
        res = json.load(f)["chart"]["result"][0]
    for t, c in zip(res["timestamp"], res["indicators"]["quote"][0]["close"]):
        if c is None: continue
        dt = datetime.datetime.fromtimestamp(t + 9*3600, datetime.UTC).date()  # KST
        out[dt.isocalendar()[:2]] = c  # 같은 주 마지막 거래일이 덮어씀
    return out

S = {k: load_fred(k) for k in
     ["SP500","NASDAQCOM","DJIA","DGS10","DGS2","DEXKOUS","DCOILWTICO","VIXCLS"]}
_year_arg = int(sys.argv[1])
kospi = load_yahoo_daily("kospi", _year_arg)
kosdaq = load_yahoo_daily("kosdaq", _year_arg)

def f(v,d=2): return f"{v:,.{d}f}" if v is not None else "—"

year = int(sys.argv[1])
seen, weeks = set(), []
cur, end = datetime.date(year,1,1), datetime.date(year,12,31)
while cur <= end:
    iso = cur.isocalendar()
    key = (iso[0], iso[1])
    if iso[0]==year and key not in seen:
        seen.add(key)
        mon = datetime.date.fromisocalendar(iso[0], iso[1], 1)
        weeks.append((iso[1], mon, mon+datetime.timedelta(days=6), key))
    cur += datetime.timedelta(days=1)

print(f"# {year} 주간 검증 시장 데이터 (ISO 월~일)\n")
print("> 원천: FRED(SP500/NASDAQCOM/DGS10/DGS2/DEXKOUS/DCOILWTICO/VIXCLS), Yahoo Finance(^KS11/^KQ11).")
print("> 각 셀 = 해당 ISO주 마지막 거래일 종가/값. 블로그 수치는 반드시 이 표에서 인용.\n")
print("| 주 | 기간(월~일) | KOSPI | KOSDAQ | S&P500 | 나스닥 | 美10y | 美2y | 원/달러 | WTI | VIX |")
print("|----|------|------|------|------|------|------|------|------|------|------|")
for wk, mon, sun, key in weeks:
    print(f"| W{wk:02d} | {mon} ~ {sun} | {f(kospi.get(key))} | {f(kosdaq.get(key))} | "
          f"{f(S['SP500'].get(key))} | {f(S['NASDAQCOM'].get(key))} | {f(S['DGS10'].get(key))} | "
          f"{f(S['DGS2'].get(key))} | {f(S['DEXKOUS'].get(key),1)} | {f(S['DCOILWTICO'].get(key),1)} | "
          f"{f(S['VIXCLS'].get(key),1)} |")
