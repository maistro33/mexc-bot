# K1.0 (06.12) — 🧪 KAĞIT DENEME BOTU: "Sürekli Long" ile "Sürekli Long + BTC filtresi" yan yana (sadece kağıt, gerçek para YOK)
# Sadık 06.12 21:26 "istersen kur": ana bota (main.py) dokunmadan ayrı servis. Railway'de aynı repodan 2. servis, başlatma komutu: python kagit_btc.py
# İki hesap aynı kurallarla çalışır, tek fark: B sadece BTC fiyatı 72 saatlik EMA'nın üstündeyken yeni işlem açar.
#   Kurallar (gerçek Sürekli Long'la aynı): hacimli ilk 100 altcoinden rastgele seç → fiyatın %1 altına limit (30 dk) → dolunca LONG
#   1 USDT × 10x (10 $ işlem), stop %5, TP merdiveni %5 (TP1'de net +0,10 $ kilit, sonra bir önceki TP'ye iz), en çok 7 gün, en çok 4 işlem.
# K1.1 (07.12): HATA — hisse/emtia (RWA) kontratları da seçiliyordu (SKUU, MU, KORU, …HKD); ana bot gibi sadece kripto (isRwa≠YES, normal) seçer.
# Lab (30 gün 5 dk, 3 tohum ort.): filtresiz 0,0 $ · BTC>EMA72sa +4,3 $ (az örnek, kesin değil).
import os, json, time, random, threading, traceback, requests
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
KV = "K1.1 (07.12)"
BG = "https://api.bitget.com/api/v2/mix/market/"
NOT, LEV, MAX, SL, TP, SAAT, LIM, LIM_SN = 10.0, 10, 4, 0.05, 0.05, 168, 0.01, 1800
GTK, KAY, MIN_HAC = 0.0006, 0.0005, 3e6
ESKI = {"BTC", "ETH", "XRP", "ADA", "DOGE", "TRX", "LTC", "BCH", "BNB", "XLM", "ETC", "DOT", "LINK", "SHIB", "AVAX", "XMR", "UNI", "ATOM",
        "FIL", "NEAR", "SOL", "HBAR", "AAVE", "QNT", "ALGO", "VET", "ICP", "EOS", "XTZ", "THETA", "MKR", "AXS", "SAND", "MANA"}
KL = os.getenv("DATA_DIR") or ("/data" if os.path.isdir("/data") else ".")
DOSYA = os.path.join(KL, "kagit_btc.json")
H = {k: {"ad": a, "acik": {}, "bek": {}, "gecmis": [], "son_k": {}} for k, a in (("A", "🎲 Filtresiz"), ("B", "₿ BTC filtreli"))}
X = {"btc": None, "ema": None, "fy": {}, "t0": int(time.time()), "log": [], "hata": None}
KIL = threading.Lock()

def get(y, **q):
    try:
        r = requests.get(BG + y, params={"productType": "USDT-FUTURES", **q}, timeout=15).json()
        return r.get("data") if r.get("code") == "00000" else None
    except Exception: return None
KR = {"t": 0, "s": set()}
def kripto():
    if time.time() - KR["t"] > 3600 or not KR["s"]:
        ks = get("contracts") or []
        if ks: KR["s"] = {x["symbol"] for x in ks if x.get("isRwa") != "YES" and x.get("symbolStatus") == "normal"}; KR["t"] = time.time()
    return KR["s"]
def ad(s): return s.replace("USDT", "")
def log(t):
    X["log"].append([int(time.time()), t]); X["log"] = X["log"][-60:]
def kaydet():
    try:
        with open(DOSYA + ".tmp", "w") as f: json.dump({"H": H, "t0": X["t0"], "log": X["log"]}, f)
        os.replace(DOSYA + ".tmp", DOSYA)
    except Exception as e: X["hata"] = "kayıt: " + str(e)[:80]
def yukle():
    try:
        with open(DOSYA) as f: d = json.load(f)
        for k in H: H[k].update(d["H"].get(k, {}))
        X["t0"] = d.get("t0", X["t0"]); X["log"] = d.get("log", [])
    except Exception: pass

def btc_rejim():                                                        # BTC 1 sa mum, EMA 72
    m = get("candles", symbol="BTCUSDT", granularity="1H", limit="300")
    if not m: return
    c = [float(x[4]) for x in sorted(m, key=lambda x: int(x[0]))]
    e = c[0]; a = 2 / 73
    for v in c: e = e + a * (v - e)
    X["btc"], X["ema"] = c[-1], e

def kapat(h, s, fiyat, neden):
    q = h["acik"].pop(s); pnl = NOT * (fiyat / q["g"] - 1) - 2 * NOT * GTK
    h["gecmis"].append({"s": ad(s), "g": q["g"], "c": fiyat, "pnl": round(pnl, 3), "t": q["t"], "tk": int(time.time()), "neden": neden})
    h["gecmis"] = h["gecmis"][-300:]; h["son_k"][s] = time.time()
    log(f"{h['ad']} · {ad(s)} kapandı {pnl:+.3f} $ · {neden}")

def adim():
    tk = get("tickers") or []
    fy = {x["symbol"]: float(x["lastPr"]) for x in tk if x.get("lastPr")}; X["fy"] = fy
    if not fy: return
    for k, h in H.items():
        for s, q in list(h["acik"].items()):                           # yönet
            c = fy.get(s)
            if not c: continue
            q["en"] = max(q.get("en", q["g"]), c)
            kk = int((q["en"] / q["g"] - 1) // TP)
            if kk >= 1:
                kil = q["g"] * (1 + 0.10 / NOT + 0.0025) if kk == 1 else q["g"] * (1 + TP * (kk - 1))
                if kil > q["st"]: q["st"] = kil; q["tik"] = kk
            if c <= q["st"]: kapat(h, s, c * (1 - 2 * KAY), "⛔ stop" if q.get("tik", 0) == 0 else f"🔒 iz stop (TP{q['tik']})")
            elif time.time() - q["t"] > SAAT * 3600: kapat(h, s, c * (1 - KAY), "⌛ süre")
        for s, b in list(h["bek"].items()):                            # limit emirler
            c = fy.get(s)
            if c and c <= b["lim"] and len(h["acik"]) < MAX:
                del h["bek"][s]; g = min(c, b["lim"]) * (1 + KAY)
                h["acik"][s] = {"g": g, "st": g * (1 - SL), "t": int(time.time()), "tik": 0}
                log(f"{h['ad']} · ✅ {ad(s)} LONG @ {g:g}")
            elif time.time() - b["t"] > LIM_SN: del h["bek"][s]
        izin = k == "A" or (X["btc"] and X["ema"] and X["btc"] > X["ema"])
        if izin and len(h["acik"]) + len(h["bek"]) < MAX:
            kr = kripto()
            ad_ = [x for x in tk if x["symbol"] in kr and ad(x["symbol"]) not in ESKI and float(x.get("usdtVolume") or 0) >= MIN_HAC
                   and x["symbol"] not in h["acik"] and x["symbol"] not in h["bek"] and time.time() - h["son_k"].get(x["symbol"], 0) >= 3600]
            ad_.sort(key=lambda x: -float(x.get("usdtVolume") or 0)); ad_ = ad_[:100]
            if ad_:
                x = random.choice(ad_); h["bek"][x["symbol"]] = {"lim": float(x["lastPr"]) * (1 - LIM), "t": time.time()}

def dongu():
    yukle(); log(f"🧪 Kağıt deneme botu {KV} başladı"); son = 0
    while True:
        try:
            if time.time() - son > 300: btc_rejim(); son = time.time()
            with KIL: adim(); kaydet()
            X["hata"] = None
        except Exception as e: X["hata"] = str(e)[:150]; traceback.print_exc()
        time.sleep(10)

def veri():
    o = {"v": KV, "btc": X["btc"], "ema": X["ema"], "rejim": bool(X["btc"] and X["ema"] and X["btc"] > X["ema"]), "t0": X["t0"], "hata": X["hata"], "log": X["log"][-25:][::-1], "H": {}}
    for k, h in H.items():
        g = h["gecmis"]; P = []
        for s, q in h["acik"].items():
            c = X["fy"].get(s) or q["g"]; P.append({"s": ad(s), "g": q["g"], "c": c, "st": q["st"], "tik": q.get("tik", 0), "pnl": round(NOT * (c / q["g"] - 1) - NOT * GTK, 3), "t": q["t"]})
        o["H"][k] = {"ad": h["ad"], "n": len(g), "kaz": sum(1 for x in g if x["pnl"] > 0), "top": round(sum(x["pnl"] for x in g), 3), "acik_pnl": round(sum(p["pnl"] for p in P), 3),
                     "P": P, "bek": [{"s": ad(s), "lim": b["lim"]} for s, b in h["bek"].items()], "son": g[-15:][::-1]}
    return o

SAYFA = """<!doctype html><html lang=tr><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Kağıt Deneme</title>
<style>body{margin:0;background:#0a0b0f;color:#eef1f7;font:14px/1.45 system-ui}.w{max-width:440px;margin:auto;padding:14px 16px 40px}.k{background:#12141b;border:1px solid #232735;border-radius:14px;padding:12px 14px;margin:8px 0}
.g{color:#00c087}.r{color:#f6465d}.s{color:#7d8597;font-size:12px}h1{font-size:19px}h2{font-size:15px;margin:18px 0 6px}.ust{display:grid;grid-template-columns:1fr 1fr;gap:8px}.n{font:800 22px system-ui}</style></head>
<body><div class=w><h1>🧪 Kağıt Deneme <span class=s id=v></span></h1><div class=s>Sadece kağıt — gerçek para yok. Aynı kurallar; ₿ sadece BTC 72 saatlik ortalamanın üstündeyken yeni işlem açar.</div>
<div class=k id=rej></div><div class=ust id=ust></div><div id=det></div><h2>Kayıt</h2><div class="k s" id=log></div></div>
<script>const f=(x,d=3)=>(x>0?'+':'')+Number(x).toFixed(d),c=x=>x>=0?'g':'r',sa=t=>new Date(t*1000).toLocaleString('tr-TR',{timeZone:'Europe/Stockholm',day:'2-digit',month:'2-digit',hour:'2-digit',minute:'2-digit'});
async function y(){try{const d=await(await fetch('api',{cache:'no-store'})).json();v.textContent=d.v;
rej.innerHTML=d.btc?`BTC ${d.btc.toFixed(0)} · EMA72sa ${d.ema.toFixed(0)} → ${d.rejim?'<b class=g>₿ filtre AÇIK (yeni işlem açar)</b>':'<b class=r>₿ filtre KAPALI (yeni işlem açmaz)</b>'}`:'BTC okunuyor…';
ust.innerHTML=['A','B'].map(k=>{const h=d.H[k];return `<div class=k><div class=s>${h.ad}</div><div class="n ${c(h.top)}">${f(h.top,2)} $</div><div class=s>${h.n} kapanan · ${h.kaz} kâr<br>açık ${h.P.length}: <span class=${c(h.acik_pnl)}>${f(h.acik_pnl,2)}</span></div></div>`}).join('');
det.innerHTML=['A','B'].map(k=>{const h=d.H[k];return `<h2>${h.ad}</h2>`+(h.P.map(p=>`<div class=k><b>${p.s}</b> <span class="${c(p.pnl)}">${f(p.pnl)} $</span><div class=s>giriş ${p.g.toPrecision(5)} → ${p.c.toPrecision(5)} · stop ${p.st.toPrecision(5)}${p.tik?' · TP'+p.tik+' ✓':''}</div></div>`).join('')||'<div class="k s">Açık işlem yok</div>')+(h.bek.length?`<div class=s>🎯 limit: ${h.bek.map(b=>b.s).join(', ')}</div>`:'')+(h.son.length?`<div class="k s">${h.son.map(x=>`${sa(x.tk)} · <b>${x.s}</b> <span class=${c(x.pnl)}>${f(x.pnl)}</span> · ${x.neden}`).join('<br>')}</div>`:'')}).join('');
log.innerHTML=d.log.map(l=>sa(l[0])+' · '+l[1]).join('<br>')}catch(e){}}y();setInterval(y,5000)</script></body></html>"""

class S(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path.split("?")[0].rstrip("/") == "/api":
            with KIL: b = json.dumps(veri()).encode(); t = "application/json"
        else: b = SAYFA.encode(); t = "text/html; charset=utf-8"
        self.send_response(200); self.send_header("Content-Type", t); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)

if __name__ == "__main__":
    threading.Thread(target=dongu, daemon=True).start()
    ThreadingHTTPServer(("0.0.0.0", int(os.getenv("PORT", "8080"))), S).serve_forever()
