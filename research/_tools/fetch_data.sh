#!/usr/bin/env bash
# 검증용 시장 데이터 수집기. FRED(미국 지표·원/달러) + Yahoo(KOSPI/KOSDAQ).
# 사용: bash fetch_data.sh [START YYYY-MM-DD] [END YYYY-MM-DD]
# 출력: research/_data/raw/*.csv, *_wk.json
set -euo pipefail
START="${1:-2023-01-01}"
END="${2:-2026-12-31}"
DIR="$(cd "$(dirname "$0")/../_data/raw" && pwd)"
echo "→ $DIR  ($START ~ $END)"

# FRED 일별 시리즈 (원천: St. Louis Fed)
for id in SP500 NASDAQCOM DJIA DGS10 DGS2 DEXKOUS DCOILWTICO VIXCLS DTWEXBGS FEDFUNDS CPIAUCSL; do
  curl -s -m 40 "https://fred.stlouisfed.org/graph/fredgraph.csv?id=${id}&cosd=${START}&coed=${END}" \
    -o "$DIR/${id}.csv" -w "${id}: %{http_code} %{size_download}B\n"
done

# Yahoo Finance 주간 (KOSPI ^KS11, KOSDAQ ^KQ11)
P1=$(date -d "$START" +%s); P2=$(date -d "$END" +%s)
for pair in "%5EKS11:kospi" "%5EKQ11:kosdaq"; do
  url="${pair%%:*}"; name="${pair##*:}"
  curl -s -m 30 -A "Mozilla/5.0" \
    "https://query1.finance.yahoo.com/v8/finance/chart/${url}?period1=${P1}&period2=${P2}&interval=1wk" \
    -o "$DIR/${name}_wk.json" -w "${name}: %{http_code} %{size_download}B\n"
done
echo "done."
