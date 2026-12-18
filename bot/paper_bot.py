#!/usr/bin/env python3
"""Scheduled BSC AutoTrader paper engine. No wallet access and no live orders."""
import json, os, urllib.request, datetime, math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE_PATH = ROOT / "data" / "paper-state.json"
PAIRS = {"BNBUSDT":"BNB", "CAKEUSDT":"CAKE", "ETHUSDT":"ETH"}
START_BALANCE = 100.0
STOP_LOSS = 0.10
TAKE_PROFIT = 0.05
RISK_PER_TRADE = 0.02
MAX_POSITION = 20.0
DAILY_LOSS_LIMIT = 5.0

def utcnow():
    return datetime.datetime.now(datetime.timezone.utc)
def today():
    return utcnow().date().isoformat()
def load_state():
    if STATE_PATH.exists():
        try:
            s=json.loads(STATE_PATH.read_text())
            if isinstance(s,dict) and isinstance(s.get("balance"),(int,float)):
                return s
        except Exception:
            pass
    return {"mode":"PAPER_ONLY","balance":START_BALANCE,"realized_pnl":0.0,
            "daily_pnl":0.0,"day":today(),"position":None,"trades":[],
            "last_check":None,"last_error":None,"status":"INITIALIZED",
            "checks":0,"strategy":"EMA9/EMA21 on closed 1m candles",
            "disclaimer":"Simulated trading only. No wallet or live orders."}

def api_klines(symbol):
    url=f"https://api.binance.com/api/v3/klines?symbol={symbol}&interval=1m&limit=80"
    req=urllib.request.Request(url,headers={"User-Agent":"BSC-AutoTrader-Paper/1.0"})
    with urllib.request.urlopen(req,timeout=15) as r:
        rows=json.loads(r.read().decode())
    if not isinstance(rows,list) or len(rows)<55:
        raise RuntimeError(f"Insufficient candle data for {symbol}")
    # Exclude currently forming candle.
    closed=rows[:-1]
    return [{"close":float(x[4]),"time":int(x[0])} for x in closed]

def ema(vals, period):
    k=2/(period+1); value=vals[0]
    for x in vals[1:]: value=x*k+value*(1-k)
    return value

def record(s, pair, side, price, pnl, reason):
    s["trades"].append({"time":utcnow().isoformat(),"pair":pair,"side":side,
                        "price":round(price,8),"pnl":round(pnl,6),"reason":reason})
    s["trades"]=s["trades"][-200:]

def main():
    s=load_state()
    if s.get("day") != today():
        s["day"]=today(); s["daily_pnl"]=0.0
        if s.get("status")=="DAILY_LOSS_LIMIT": s["status"]="RUNNING"
    s["checks"]=int(s.get("checks",0))+1
    s["last_check"]=utcnow().isoformat()
    s["last_error"]=None
    try:
        market={}
        for symbol,pair in PAIRS.items():
            cs=api_klines(symbol); closes=[c["close"] for c in cs]
            # Current and previous EMA values from closed candles.
            fast=ema(closes[-30:],9); slow=ema(closes[-50:],21)
            prev_fast=ema(closes[-31:-1],9); prev_slow=ema(closes[-51:-1],21)
            market[symbol]={"pair":pair,"price":closes[-1],"fast":fast,"slow":slow,
                            "previous_fast":prev_fast,"previous_slow":prev_slow,
                            "candle_time":cs[-1]["time"]}
        s["market"]=market
        pos=s.get("position")
        if pos:
            px=market[pos["symbol"]]["price"]
            if px <= pos["stop"]:
                reason="STOP_LOSS"
            elif px >= pos["target"]:
                reason="TAKE_PROFIT"
            elif market[pos["symbol"]]["fast"] < market[pos["symbol"]]["slow"]:
                reason="EMA_BEARISH_EXIT"
            else:
                reason=None
            if reason:
                proceeds=px*pos["quantity"]
                pnl=(px-pos["entry"])*pos["quantity"]
                s["balance"]=round(s["balance"]+proceeds,8)
                s["realized_pnl"]=round(s.get("realized_pnl",0)+pnl,8)
                s["daily_pnl"]=round(s.get("daily_pnl",0)+pnl,8)
                record(s,pos["pair"],"SELL",px,pnl,reason)
                s["position"]=None
        if not s.get("position") and s.get("status")!="DAILY_LOSS_LIMIT":
            if s.get("daily_pnl",0) <= -DAILY_LOSS_LIMIT:
                s["status"]="DAILY_LOSS_LIMIT"
            else:
                for symbol,m in market.items():
                    crossed=(m["previous_fast"]<=m["previous_slow"] and
                             m["fast"]>m["slow"] and m["price"]>m["fast"])
                    if crossed:
                        risk_cash=s["balance"]*RISK_PER_TRADE
                        notional=min(MAX_POSITION,risk_cash/STOP_LOSS,s["balance"])
                        if notional>=5:
                            qty=notional/m["price"]
                            s["balance"]=round(s["balance"]-notional,8)
                            s["position"]={"symbol":symbol,"pair":m["pair"],
                                "entry":m["price"],"quantity":qty,
                                "stop":m["price"]*(1-STOP_LOSS),
                                "target":m["price"]*(1+TAKE_PROFIT),
                                "opened_at":utcnow().isoformat()}
                            record(s,m["pair"],"BUY",m["price"],0,"EMA_BULLISH_CROSS")
                            break
        if s.get("daily_pnl",0) <= -DAILY_LOSS_LIMIT:
            s["status"]="DAILY_LOSS_LIMIT"
        elif s.get("status")!="DAILY_LOSS_LIMIT":
            s["status"]="PAPER_AUTOMATION_ACTIVE"
    except Exception as e:
        s["last_error"]=str(e)[:500]
        s["status"]="DATA_ERROR"
        raise
    finally:
        STATE_PATH.parent.mkdir(parents=True,exist_ok=True)
        STATE_PATH.write_text(json.dumps(s,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"status":s["status"],"checks":s["checks"],
                      "balance":s["balance"],"daily_pnl":s.get("daily_pnl"),
                      "position":s.get("position"),"last_error":s.get("last_error")},indent=2))

if __name__=="__main__":
    main()
