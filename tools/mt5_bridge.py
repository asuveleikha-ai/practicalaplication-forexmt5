#!/usr/bin/env python3
"""MT5 bridge: baca tick bid simbol MT5 lalu tulis market.json (tanpa kredensial).

Pakai:
  python mt5_bridge.py --once   # sekali lalu berhenti
  python mt5_bridge.py          # loop tiap 15 detik
"""
import argparse
import json
import os
import sys
import tempfile
import time
from datetime import datetime, timezone

OUT_PATH = os.path.join(r"C:\Users\LENOVO\Downloads\VIRA-MID-pages", "data", "market.json")
WANT = ["XAUUSD", "XAGUSD", "EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "BTCUSD", "WTI"]
WTI_VARIANTS = ["USOIL", "XTIUSD", "WTIUSD"]


def resolve(mt5, base):
    info = mt5.symbol_info(base)
    if info is not None:
        if not info.visible:
            mt5.symbol_info_select(base, True)
        return base, info
    all_syms = mt5.symbols_get() or []
    up = base.upper()
    cands = [s.name for s in all_syms
             if s.name.upper() == up or s.name.upper().startswith(up) or s.name.upper().endswith(up)]
    if not cands:
        return None, None
    name = sorted(cands, key=len)[0]
    info = mt5.symbol_info(name)
    if info is None:
        return None, None
    if not info.visible:
        mt5.symbol_info_select(name, True)
    return name, info


def collect(mt5):
    found, missing = [], []
    for base in WANT:
        variants = WTI_VARIANTS if base == "WTI" else [base]
        done = False
        for v in variants:
            name, info = resolve(mt5, v)
            if name is None:
                continue
            tick = mt5.symbol_info_tick(name)
            if tick is None or not tick.bid:
                missing.append("%s (%s: tanpa tick bid)" % (base, name))
                done = True
                break
            found.append({"symbol": base, "price": float(tick.bid),
                          "digits": int(info.digits), "broker": name})
            done = True
            break
        if not done:
            missing.append(base)
    return found, missing


def write_market(rows, path):
    payload = {
        "source": "MT5",
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "instruments": [{"symbol": r["symbol"], "price": r["price"], "digits": r["digits"]}
                        for r in rows],
    }
    d = os.path.dirname(path)
    fd, tmp = tempfile.mkstemp(prefix="market-", suffix=".json", dir=d)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except Exception:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def cycle(mt5):
    found, missing = collect(mt5)
    for r in found:
        print("baca %s = %.*f (broker %s)" % (r["symbol"], r["digits"], r["price"], r["broker"]))
    if missing:
        print("dilewati: " + ", ".join(missing))
    if not found:
        print("market.json TIDAK ditulis (tidak ada simbol terbaca)")
        return False
    write_market(found, OUT_PATH)
    print("market.json tertulis: %s" % OUT_PATH)
    return True


def main():
    ap = argparse.ArgumentParser(description="MT5 tick bridge -> market.json")
    ap.add_argument("--once", action="store_true", help="jalan sekali lalu berhenti")
    args = ap.parse_args()

    try:
        import MetaTrader5 as mt5
    except Exception as e:
        print("MT5 TIDAK ketemu: package MetaTrader5 tidak tersedia (%s)" % e)
        return 1
    if not mt5.initialize():
        print("MT5 TIDAK ketemu: terminal MT5 tidak tersedia/terhubung (initialize() gagal)")
        mt5.shutdown()
        return 1
    try:
        term = mt5.terminal_info()
        print("MT5 ketemu: terminal %s" % (getattr(term, "path", "?") if term else "?"))
        if args.once:
            cycle(mt5)
        else:
            while True:
                cycle(mt5)
                time.sleep(15)
    finally:
        mt5.shutdown()
    return 0


if __name__ == "__main__":
    sys.exit(main())
