"""
매일 아침 06:10 KST (21:10 UTC) 실행되어 미국 종가, USD/KRW 환율,
QQQ 벤치마크 수익률과 관찰 종목의 -20% 체결 여부를 data.json에 갱신합니다.
필요 패키지: pip install yfinance
"""
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path
import yfinance as yf

DATA_PATH = Path(__file__).parent / "data.json"
KST = timezone(timedelta(hours=9))


def get_last_close(ticker: str):
    hist = yf.Ticker(ticker).history(period="5d")
    if hist.empty:
        return None
    return float(hist["Close"].dropna().iloc[-1])


def main():
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))

    # 1. 환율 및 QQQ 갱신
    fx = get_last_close("KRW=X")
    if fx:
        data["meta"]["usdKrw"] = round(fx, 2)

    qqq_close = get_last_close("QQQ")
    if qqq_close:
        data["meta"]["qqqPrice"] = round(qqq_close, 2)

    # 2. 보유 종목 현재가 갱신
    for h in data.get("holdings", []):
        ticker = h.get("ticker")
        if ticker and ticker != "ETC":
            price = get_last_close(ticker)
            if price is not None:
                h["curPrice"] = round(price, 2)

    # 3. 관찰 종목 현재가 및 진입 조건(-20% 등) 체크
    trigger_pct = float(data.get("settings", {}).get("triggerPct", -20))
    for w in data.get("watchlist", []):
        ticker = w.get("ticker")
        if not ticker:
            continue
        price = get_last_close(ticker)
        if price is None:
            continue
        w["curPrice"] = round(price, 2)
        obs = float(w.get("obsPrice", price))
        chg = ((price - obs) / obs) * 100
        if chg <= trigger_pct and not w.get("triggeredAt"):
            w["triggeredAt"] = datetime.now(KST).strftime("%Y-%m-%d")
            w["qqqAtEntry"] = round(qqq_close, 2) if qqq_close else None
        # 진입 이후 QQQ 수익률 업데이트
        if w.get("qqqAtEntry") and qqq_close:
            w["qqqEntryReturnPct"] = round(((qqq_close - w["qqqAtEntry"]) / w["qqqAtEntry"]) * 100, 2)

    now_kst = datetime.now(KST).strftime("%Y-%m-%d %H:%M KST")
    data["meta"]["lastUpdated"] = f"{now_kst} 자동 갱신"
    DATA_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Updated data.json successfully at {now_kst}")


if __name__ == "__main__":
    main()
