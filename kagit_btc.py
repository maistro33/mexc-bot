# K1.0 (06.12) — 🧪 KAĞIT DENEME BOTU: "Sürekli Long" ile "Sürekli Long + BTC filtresi" yan yana (sadece kağıt, gerçek para YOK)
# Sadık 06.12 21:26 "istersen kur": ana bota (main.py) dokunmadan ayrı servis. Railway'de aynı repodan 2. servis, başlatma komutu: python kagit_btc.py
# İki hesap aynı kurallarla çalışır, tek fark: B sadece BTC fiyatı 72 saatlik EMA'nın üstündeyken yeni işlem açar.
#   Kurallar (gerçek Sürekli Long'la aynı): hacimli ilk 100 altcoinden rastgele seç → fiyatın %1 altına limit (30 dk) → dolunca LONG
#   1 USDT × 10x (10 $ işlem), stop %5, TP merdiveni %5 (TP1'de net +0,10 $ kilit, sonra bir önceki TP'ye iz), en çok 7 gün, en çok 4 işlem.
# K1.1 (07.12): HATA — hisse/emtia (RWA) kontratları da seçiliyordu (SKUU, MU, KORU, …HKD); ana bot gibi sadece kripto (isRwa≠YES, normal) seçer.
# K1.5 (12.12, Sadık "yarısını kapatmadan devam etsin"): 🕯️ Fitil + iz — %4'te KAPANMAZ; stop girişin %1 üstüne çekilir, sonra tüm işlem zirveden
#       %3 geride iz sürer (en çok 24 sa). (K1.4 yükleme hatası sayaçları sıfırladı — 12.12 15:35'ten itibaren temiz.)
# K1.4 (12.12, Sadık "kağıtta deneyelim"): 5. hesap 🕯️ FİTİL + İZ — C ile aynı sinyaller; %4'te işlemin YARISI kapanır, stop girişin
#       %1 üstüne çekilir, kalan yarı zirveden %3 geride iz sürer (en çok 24 sa). Sabit %4 TP ile karşılaştırmak için. Diğer sayaçlar korunur.
# K1.3 (11.12, Sadık "ekle, sonra sıfırla"): 4. hesap 🎲✅ TEYİTLİ — Filtresiz'in aynısı, ama %1 limit dolunca hemen girmez; sonraki 5 dk mumlardan
#       biri YEŞİL kapanıp önceki 5 dk mumun tepesini geçerse LONG (1 sa içinde; fiyat limitin %5 altına inerse vazgeçer). Tüm sayaçlar sıfırlandı.
# K1.2 (08.12, Sadık "ekle"): 3. hesap 🕯️ UZUN FİTİL — 5 dk mumda alt fitil ≥%3, kapanış mumun üst 1/3'ünde, hacim ≥3× (24 sa ort.) → LONG;
#       stop fitil dibinin %0,2 altı (en az %1, en çok %10), TP sabit %4, en çok 6 sa, en çok 4. Lab 30 gün: +3,9 $ (2/3 dönem artı, az örnek).
# Lab (30 gün 5 dk, 3 tohum ort.): filtresiz 0,0 $ · BTC>EMA72sa +4,3 $ (az örnek, kesin değil).
# K2.0 (14.12, Sadık "diğerlerini kaldır, sadece gerçekle aynı olan kalsın, fitilden sonra kalınlaştığı an girsin"):
#       A/B/D/E kaldırıldı. Kalan: C 🕯️ Uzun fitil (gerçeğin aynısı) + F 🕯️✅ Teyitli fitil — fitil sinyalinden sonra 30 dk içinde
#       bir 5 dk mum YEŞİL, gövdesi mumun ≥%60'ı ve kapanışı fitil mumunun tepesinin ÜSTÜNDE ise LONG; fiyat fitil dibini kırarsa vazgeçer.
#       Stop/TP/süre C ile aynı (fitil altı, %4, 6 sa). Lab 30 gün: C −0,1 $ (279 işlem) · F +1,0 $ (111 işlem, %68 kâr; tutarlı değil).
# K2.1 (14.12, Sadık "teyitli fitile iz sürmeyi koyalım"): F %4'te KAPANMAZ — stop girişin %1 üstüne çekilir, sonra zirveden %3 geride
#       iz sürer (iz başlayınca en çok 24 sa). C aynen sabit %4.
# K2.2 (15.12, Sadık "ekleyelim"): 📼 VERİ KAYDEDİCİ — işlem AÇMAZ, sadece kaydeder (C/F'ye dokunmaz). Ayrı thread:
#       her 1 dk: tüm kripto (24 sa hacim ≥3M) fiyat, açık pozisyon (OI), fonlama, en iyi alış/satış miktarı → KL/kayit/GÜN_tk.csv.gz
#       her 1 dk: hacimce ilk 40 + C/F'de açık/bekleyen coinler emir defteri: fiyatın %1 ve %2 içindeki alış/satış toplamı ($) → _ob.csv.gz
#       her 5 dk: aynı coinler için long/short oranı (hesap ve pozisyon) → _ls.csv.gz. 30 günden eski dosyalar silinir.
#       İndirme: /kayit (liste), /kayit/DOSYA. Amaç: 2 hafta sonra fitil + alıcı duvarı / OI düşüşü (likidite avı) / kalabalığın tersi testleri.
# K2.3 (15.12, Sadık "ekle"): 3. hesap 📈 O — FİYAT↑ + OI↑: her dk (kaydedici), hacimli coinde son 15 dk fiyat ≥+%2 VE açık pozisyon ≥+%2
#       (yükselişe yeni para giriyor) → LONG. Stop %2, TP yok, 30 dk sonra kapanır. Aynı coine 1 sa tekrar girmez, en çok 4 işlem, 1 $ × 10x.
#       Kaynak: 14 sa kayıt verisi — sonraki 30 dk ort +%0,75 (az olay, ipucu). C ve F aynen.
# K2.5 (15.12, Sadık "çevir"): 📈 O hesabı "📉 Sahte yükseliş SHORT"a çevrildi — son 15 dk fiyat ≥+%2 AMA açık pozisyon (OI) düştü
#       (yükseliş short kapanmasından, yeni para yok) → SHORT; stop %6, 60 dk sonra kapanır; aynı coine 1 sa tekrar yok, en çok 4.
#       Kaynak: 22 sa kayıt: 190 olay, 60 dk sonra ort +%0,37 (short), %65 kazanan; stoplu simülasyonda kırılgan (ilk yarı −). Eski O (fiyat↑+OI↑ long)
#       15.12'de 18 işlem −1,38 $ → bırakıldı; geçmişi sıfırlandı.
# K2.6 (16.12, Sadık "ekle de... %4 kârdan sonra iz sürme"): 4. hesap 💥 L — LİKİDASYON DEVAM SHORT: son 15 dk fiyat ≤−%2 VE açık pozisyon ≤−%2
#       (long'lar tasfiye ediliyor, düşüş devam eder) → SHORT; stop %6 yukarı; kâr %4'e ulaşınca stop girişin %1 altına (kâra) çekilir ve
#       en dip fiyattan %3 geride iz sürer; en çok 6 sa. Aynı coine 1 sa tekrar yok, en çok 4. Kayıt 38 sa: 67 işlem +10,4 $ (%76 kâr, 3 dönem de +; az veri).
# K2.7 (16.12): O = gerçek U15.1 ile aynı — %4,1 (≈+0,40 $) düşünce stop %3 kâra, dipten %2 iz, iz başlayınca 6 sa.
import os, json, time, random, threading, traceback, requests, gzip
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
# K3.0 (17.12, Sadık "ekle" + "diğerlerini kaldır"): kağıtta SADECE 🚀📉 POMPA SHORT. C/F/O/L kaldırıldı (eski kod: arsiv/kagit_btc_K2.7.py).
#       Kural: 24 sa değişim ≥ +%30 olan kripto (24 sa hacim ≥1M $) → SHORT; stop %20 yukarı, TP %20 aşağı, en çok 3 gün; aynı coine 3 gün
#       tekrar yok, en çok 3 işlem. Boyut gerçeğe göre: 2 $ marj × 3x = 6 $ pozisyon (tasfiye ~%30, stop %20 önünde). 5 dk'da bir tarar.
#       Lab: 459 coin 125 gün (4 sa'e çevrilmiş 15 dk veri) 448 işlem +11 $ (2x, 1$ marj), 3 dönem +; 32 coin 400 gün +4,6 $. Fonlama modellenmedi.
#       📼 Veri kaydedici (OI/emir defteri/long-short) aynen devam.
# K3.1 (17.12, Sadık "TP'den sonra başka TP olacak mı"): iki kademeli TP — %20'de yarısı kapanır, kalan için stop girişe çekilir,
#       kalan yarı %35'te kapanır (yoksa 3 gün sonunda). Lab: 459 coin +30,9 $ (3 dönem +13,6/+11,6/+5,8) vs tek TP %20 +22,2 $;
#       32 coin 400 gün +12,5 $ vs +15,1 $ — en dengeli seçenek.
# K3.2 (17.12, Sadık "TP'leri de ekleseydin, nerede TP olacak, eski panel gibi"): sayfada her açık işlemde TP1/TP2 fiyatı ve kalan süre.
# K3.3 (20.12, Sadık "alarm kur, o işlemlere bot otomatik açsın" → "ekle"): 2. kağıt hesap 🔔📉 TEPE TEYİDİ SHORT — 30 dk'da bir hacimli
#       kriptoların 4 sa mumları: son 3 günde dipten zirveye ≥+%30, son kapanan 4 sa mum zirveden ≥%15 aşağıda VE EMA20'nin altına yeni
#       kapanmış (önceki mum üstündeydi) → SHORT; stop %20, %15 kârda stop girişin %10 altına, TP %20, en çok 3 gün; en çok 2; 6 $ poz.
#       Lab tutarsız (459 coin 125 g +15,2 $ / 37 coin 400 g −20,6 $) → sadece kağıtta ölçülüyor.
KV = "K3.3 (20.12)"; KVD = "K3.0"                           # KVD: veri uyumu (değişmezse sayaçlar korunur)
BG = "https://api.bitget.com/api/v2/mix/market/"
NOT, LEV, MAX, SL, TP, SAAT, LIM, LIM_SN = 10.0, 10, 4, 0.05, 0.05, 168, 0.01, 1800
GTK, KAY, MIN_HAC = 0.0006, 0.0005, 3e6
ESKI = {"BTC", "ETH", "XRP", "ADA", "DOGE", "TRX", "LTC", "BCH", "BNB", "XLM", "ETC", "DOT", "LINK", "SHIB", "AVAX", "XMR", "UNI", "ATOM",
        "FIL", "NEAR", "SOL", "HBAR", "AAVE", "QNT", "ALGO", "VET", "ICP", "EOS", "XTZ", "THETA", "MKR", "AXS", "SAND", "MANA"}
KL = os.getenv("DATA_DIR") or ("/data" if os.path.isdir("/data") else ".")
DOSYA = os.path.join(KL, "kagit_btc.json")
H = {"P": {"ad": "🚀📉 Pompa SHORT (24 sa +%30)", "acik": {}, "bek": {}, "gecmis": [], "son_k": {}},
     "T": {"ad": "🔔📉 Tepe teyidi SHORT", "acik": {}, "bek": {}, "gecmis": [], "son_k": {}}}   # K3.3
P_ESIK, P_SL, P_TP, P_GUN, P_MAX, P_HAC, P_NOT, P_TP2 = 0.30, 0.20, 0.20, 3, 3, 1e6, 6.0, 0.35

O_FIY, O_OI, O_SL, O_DK = 0.02, 0.0, 0.06, 60

L_FIY, L_OI, L_SL, L_TP, L_IZ, L_SAAT = 0.02, 0.02, 0.06, 0.04, 0.03, 6
X = {"btc": None, "ema": None, "fy": {}, "t0": int(time.time()), "log": [], "hata": None}
KIL = threading.Lock()

def get(y, **q):
    try:
        r = requests.get(BG + y, params={"productType": "USDT-FUTURES", **q}, timeout=15).json()
        return r.get("data") if r.get("code") == "00000" else None
    except Exception: return None
KR = {"t": 0, "s": set()}
def kripto():
    if time.time() - KR["t"] > 600 or not KR["s"]:
        ks = get("contracts") or []
        if ks: KR["s"] = {x["symbol"] for x in ks if x.get("isRwa") != "YES" and x.get("symbolStatus") == "normal" and str(x.get("offTime", "-1")) in ("-1", "", "None") and str(x.get("limitOpenTime", "-1")) in ("-1", "", "None")}; KR["t"] = time.time()   # K2.4: delist edilecekler hariç
    return KR["s"]
def ad(s): return s.replace("USDT", "")
def log(t):
    X["log"].append([int(time.time()), t]); X["log"] = X["log"][-60:]
def kaydet():
    try:
        with open(DOSYA + ".tmp", "w") as f: json.dump({"kv": KVD, "H": H, "t0": X["t0"], "log": X["log"]}, f)
        os.replace(DOSYA + ".tmp", DOSYA)
    except Exception as e: X["hata"] = "kayıt: " + str(e)[:80]
def yukle():
    try:
        with open(DOSYA) as f: d = json.load(f)
        if d.get("kv") != KVD: log("🔄 sayaçlar sıfırlandı (yeni sürüm)"); return    # K1.3: sürüm değişince sıfırdan
        for k in H: a_ = H[k]["ad"]; H[k].update(d["H"].get(k, {})); H[k]["ad"] = a_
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
    q = h["acik"].pop(s)
    u = q.get("yon", 1); N = q.get("not", NOT); kal = q.get("kalan", 1.0)                       # K3.1: kısmi kapanış
    pnl = q.get("yar", 0.0) + kal * N * u * (fiyat / q["g"] - 1) - 2 * N * GTK
    h["gecmis"].append({"s": ad(s), "g": q["g"], "c": fiyat, "pnl": round(pnl, 3), "t": q["t"], "tk": int(time.time()), "neden": neden})
    h["gecmis"] = h["gecmis"][-300:]; h["son_k"][s] = time.time()
    log(f"{h['ad']} · {ad(s)} kapandı {pnl:+.3f} $ · {neden}")

def adim():                                                              # K3.0: sadece 🚀📉 Pompa SHORT
    tk = get("tickers") or []
    fy = {x["symbol"]: float(x["lastPr"]) for x in tk if x.get("lastPr")}; X["fy"] = fy; X["tk"] = tk
    if not fy: return
    h = H["P"]
    for s, q in list(h["acik"].items()):
        c = fy.get(s)
        if not c: continue
        if c >= q["st"]: kapat(h, s, c * (1 + 2 * KAY), "🔒 kalan yarı girişte kapandı" if q.get("tik") else "⛔ stop %20")
        elif c <= q["g"] * (1 - P_TP2): kapat(h, s, q["g"] * (1 - P_TP2), "🎯🎯 TP2 %35")
        elif not q.get("tik") and c <= q["g"] * (1 - P_TP):             # K3.1: TP1 — yarısı kapanır, stop girişe
            N = q.get("not", NOT); q["yar"] = 0.5 * N * P_TP; q["kalan"] = 0.5; q["tik"] = 1; q["st"] = q["g"] * 1.005
            log(f"{h['ad']} · 🎯 {ad(s)} TP1 %20: yarısı kapandı (+{q['yar']:.2f} $), kalan için stop girişe, hedef %35")
        elif time.time() - q["t"] > P_GUN * 86400: kapat(h, s, c * (1 + KAY), f"⌛ {P_GUN} gün")
    h = H["T"]                                                          # K3.3: 🔔📉 yönetim (kâr kilitli, tek TP)
    for s, q in list(h["acik"].items()):
        c = fy.get(s)
        if not c: continue
        if not q.get("kilit") and c <= q["g"] * 0.85: q["kilit"] = 1; q["st"] = min(q["st"], q["g"] * 0.90); log(f"{h['ad']} · 🔒 {ad(s)} %15 kârda, stop {q['st']:.6g}")
        if c >= q["st"]: kapat(h, s, c * (1 + 2 * KAY), "🔒 kâr kilidi" if q.get("kilit") else "⛔ stop %20")
        elif c <= q["g"] * (1 - P_TP): kapat(h, s, q["g"] * (1 - P_TP), "🎯 TP %20")
        elif time.time() - q["t"] > P_GUN * 86400: kapat(h, s, c * (1 + KAY), f"⌛ {P_GUN} gün")

TT = {"t": 0}
def tepe_tara():                                                        # K3.3: 30 dk'da bir 4 sa mum taraması
    if time.time() - TT["t"] < 1800: return
    TT["t"] = time.time(); h = H["T"]; kr = kripto(); now = time.time()
    for x in X.get("tk") or []:
        s = x["symbol"]
        try: p = float(x["lastPr"]); v = float(x.get("usdtVolume") or 0)
        except Exception: continue
        if s not in kr or ad(s) in ESKI or v < P_HAC or p <= 0: continue
        if s in h["acik"] or s in H["P"]["acik"] or len(h["acik"]) >= 2 or now - h["son_k"].get(s, 0) < P_GUN * 86400: continue
        k = get("candles", symbol=s, granularity="4H", limit="80") or []; time.sleep(0.1)
        if len(k) < 30: continue
        k = k[:-1]                                                      # son (açık) mumu at
        c = [float(m[4]) for m in k]; hi = [float(m[2]) for m in k]; lo = [float(m[3]) for m in k]
        e = c[0]; E = []
        for z in c: e = z * (2 / 21) + e * (19 / 21); E.append(e)
        tepe = max(hi[-18:]); dip = min(lo[-18:])
        if tepe / dip - 1 < 0.30 or c[-1] > tepe * 0.85 or not (c[-1] < E[-1] and c[-2] >= E[-2]): continue
        g = p * (1 - KAY); h["acik"][s] = {"g": g, "st": g * (1 + P_SL), "t": now, "yon": -1, "not": P_NOT}; h["son_k"][s] = now
        log(f"{h['ad']} · 🔔📉 {ad(s)} SHORT @ {g:.6g} (3 g +%{(tepe/dip-1)*100:.0f}, zirveden −%{(1-c[-1]/tepe)*100:.0f}, 4 sa EMA20 altına kapandı) · stop {g*(1+P_SL):.6g} · TP {g*(1-P_TP):.6g}")
        if len(h["acik"]) >= 2: break

def pompa_tara():                                                       # K3.0: 24 sa ≥ +%30 → SHORT
    h = H["P"]; kr = kripto(); now = time.time()
    for x in X.get("tk") or []:
        s = x["symbol"]
        try: ch = float(x.get("change24h") or 0); p = float(x["lastPr"]); v = float(x.get("usdtVolume") or 0)
        except Exception: continue
        if s not in kr or ad(s) in ESKI or ch < P_ESIK or v < P_HAC or p <= 0: continue
        if s in h["acik"] or len(h["acik"]) >= P_MAX or now - h["son_k"].get(s, 0) < P_GUN * 86400: continue
        g = p * (1 - KAY); h["acik"][s] = {"g": g, "st": g * (1 + P_SL), "t": now, "yon": -1, "not": P_NOT}; h["son_k"][s] = now
        log(f"{h['ad']} · 🚀📉 {ad(s)} SHORT @ {g:.6g} (24 sa +%{ch*100:.0f}, hacim {v/1e6:.1f}M $) · stop {g*(1+P_SL):.6g} · TP {g*(1-P_TP):.6g}")

def fitil_tara():                                                       # K1.2: son kapanan 5 dk mumda uzun alt fitil
    h, hf = H["C"], H["F"]
    tk = get("tickers") or []; kr = kripto()
    ss = [x for x in tk if x["symbol"] in kr and ad(x["symbol"]) not in ESKI and float(x.get("usdtVolume") or 0) >= MIN_HAC]
    ss.sort(key=lambda x: -float(x.get("usdtVolume") or 0))
    for x in ss[:150]:
        s = x["symbol"]
        if (s in h["acik"] or len(h["acik"]) >= MAX) and (s in hf["acik"] or s in hf["fbek"] or len(hf["acik"]) >= MAX): continue
        m = get("candles", symbol=s, granularity="5m", limit="300")
        if not m or len(m) < 250: continue
        m = sorted(m, key=lambda r: int(r[0]))
        if int(m[-1][0]) + 300_000 > time.time() * 1000: m = m[:-1]     # açık mumu at
        o, hh, l, c, v = (float(m[-1][j]) for j in (1, 2, 3, 4, 5))
        ort = sum(float(r[5]) for r in m[-288:]) / len(m[-288:])
        if not (c > 0 and hh > l): continue
        if (min(o, c) - l) / c >= F_FITIL and (c - l) >= 0.66 * (hh - l) and ort > 0 and v >= F_HAC * ort:
            fy = float(x["lastPr"]); g = fy * (1 + KAY)
            st = max(min(l * 0.998, g * 0.99), g * 0.90)
            if s not in h["acik"] and len(h["acik"]) < MAX:
                with KIL: h["acik"][s] = {"g": g, "st": st, "t": int(time.time()), "tik": 0}
                log(f"{h['ad']} · ✅ {ad(s)} LONG @ {g:g} (fitil %{(min(o, c) - l) / c * 100:.1f}, hacim {v / ort:.1f}x)")
            if s not in hf["acik"] and s not in hf["fbek"]:
                with KIL: hf["fbek"][s] = {"lo": l, "ust": hh, "mt": int(m[-1][0]), "t": time.time()}
                log(f"{hf['ad']} · ⏳ {ad(s)} fitil görüldü → kalın yeşil mum bekleniyor (tepe {hh:g})")

def teyit_kontrol():                                                    # K2.0: 🕯️✅ fitilden sonra kalın yeşil mum teyidi
    h = H["F"]
    for s, b in list(h["fbek"].items()):
        m = get("candles", symbol=s, granularity="5m", limit="10")
        if not m: continue
        m = sorted(m, key=lambda r: int(r[0]))
        if int(m[-1][0]) + 300_000 > time.time() * 1000: m = m[:-1]
        sonra = [r for r in m if int(r[0]) > b["mt"]]
        bitti = None
        for r in sonra:
            o1, h1, l1, c1 = (float(r[j]) for j in (1, 2, 3, 4))
            if l1 < b["lo"]: bitti = "fitil dibi kırıldı"; break
            if c1 > o1 and h1 > l1 and (c1 - o1) >= 0.6 * (h1 - l1) and c1 > b["ust"]:
                if len(h["acik"]) < MAX:
                    g = (X["fy"].get(s) or c1) * (1 + KAY); st = max(min(b["lo"] * 0.998, g * 0.99), g * 0.90)
                    with KIL: h["acik"][s] = {"g": g, "st": st, "t": int(time.time()), "tik": 0}
                    log(f"{h['ad']} · ✅ {ad(s)} LONG @ {g:g} (kalın yeşil mum teyidi)")
                bitti = "ok"; break
        if not bitti and len(sonra) >= 6: bitti = "30 dk teyit gelmedi"
        if bitti:
            with KIL: h["fbek"].pop(s, None)
            if bitti != "ok": log(f"{h['ad']} · ✖️ {ad(s)} vazgeçildi ({bitti})")

def dongu():
    yukle(); log(f"🧪 Kağıt deneme botu {KV} başladı"); son = 0; son5 = 0
    while True:
        try:
            if time.time() - son > 300: btc_rejim(); son = time.time()
            b5 = int((time.time() - 8) // 300); b5_yeni = b5 != son5
            if b5_yeni:
                son5 = b5
            with KIL:
                adim()
                if b5_yeni:
                    try: pompa_tara()
                    except Exception as e: X["hata"] = "pompa: " + str(e)[:100]
                    try: tepe_tara()
                    except Exception as e: X["hata"] = "tepe: " + str(e)[:100]
                kaydet()
            X["hata"] = None
        except Exception as e: X["hata"] = str(e)[:150]; traceback.print_exc()
        time.sleep(10)

KD = os.path.join(KL, "kayit"); os.makedirs(KD, exist_ok=True)
KY = {"tk": 0, "ob": 0, "ls": 0, "son": None, "hata": None, "basla": int(time.time())}
def kyaz(tur, satirlar):
    if not satirlar: return
    gun = time.strftime("%Y%m%d", time.gmtime())
    with gzip.open(os.path.join(KD, f"{gun}_{tur}.csv.gz"), "at") as f: f.write("".join(",".join(map(str, r)) + "\n" for r in satirlar))
    KY[tur] += len(satirlar)
def ob_ozet(s):
    d = get("merge-depth", symbol=s, limit="max", precision="scale1")
    if not d or not d.get("bids") or not d.get("asks"): return None
    b = [(float(p), float(q)) for p, q in d["bids"]]; a = [(float(p), float(q)) for p, q in d["asks"]]
    m = (b[0][0] + a[0][0]) / 2
    top = lambda L, lo, hi: round(sum(p * q for p, q in L if lo <= p <= hi))
    return [round(m, 8), top(b, m * 0.99, m), top(a, m, m * 1.01), top(b, m * 0.98, m), top(a, m, m * 1.02), round(min(b[-1][0] / m, 1), 4), round(a[-1][0] / m, 4)]
def ls_son(y, s, k):
    d = get(y, symbol=s, period="5m")
    try: return d[-1][k]
    except Exception: return ""
def kaydedici():
    son_ls = 0; son_tm = 0
    while True:
        t0 = time.time()
        try:
            tk = get("tickers") or []; kr = kripto(); ts = int(t0)
            tk = [x for x in tk if x["symbol"] in kr and float(x.get("usdtVolume") or 0) >= MIN_HAC]
            kyaz("tk", [[ts, ad(x["symbol"]), x["lastPr"], x.get("holdingAmount", ""), x.get("fundingRate", ""), x.get("bidSz", ""), x.get("askSz", ""), round(float(x["usdtVolume"]))] for x in tk])
            sec = [x["symbol"] for x in sorted(tk, key=lambda x: -float(x["usdtVolume"])) if ad(x["symbol"]) not in ESKI][:40]
            with KIL: ek = [s for h in H.values() for s in list(h["acik"]) + list(h.get("fbek", {}))]
            sec = list(dict.fromkeys(sec + ek))
            ob = []
            for s in sec:
                r = ob_ozet(s)
                if r: ob.append([ts, ad(s)] + r)
                time.sleep(0.12)
            kyaz("ob", ob)
            if t0 - son_ls >= 300:
                son_ls = t0
                ls = []
                for s in sec:
                    ls.append([ts, ad(s), ls_son("account-long-short", s, "longAccountRatio"), ls_son("position-long-short", s, "longPositionRatio")]); time.sleep(0.12)
                kyaz("ls", ls)
            if t0 - son_tm > 86400:
                son_tm = t0
                for f in os.listdir(KD):
                    if os.path.getmtime(os.path.join(KD, f)) < t0 - 30 * 86400: os.remove(os.path.join(KD, f))
            KY["son"] = ts; KY["hata"] = None
        except Exception as e: KY["hata"] = str(e)[:120]; traceback.print_exc()
        time.sleep(max(5, 60 - (time.time() - t0)))
OI_H = {}
def oi_tara(tk):                                                        # K2.3: fiyat↑ + OI↑ → LONG
    now = time.time(); h = H["O"]
    for x in tk:
        s = x["symbol"]
        try: p = float(x["lastPr"]); oi = float(x.get("holdingAmount") or 0)
        except Exception: continue
        if ad(s) in ESKI or p <= 0 or oi <= 0: continue
        L = OI_H.setdefault(s, []); L.append((now, p, oi)); OI_H[s] = L = [z for z in L if z[0] > now - 20 * 60]
        eski = [z for z in L if now - 17 * 60 <= z[0] <= now - 14 * 60]
        if not eski: continue
        t0, p0, oi0 = eski[0]; dp = p / p0 - 1; doi = oi / oi0 - 1
        if dp <= -L_FIY and doi <= -L_OI:                               # K2.6: 💥 likidasyon devam SHORT
            hl = H["L"]
            with KIL:
                if s not in hl["acik"] and len(hl["acik"]) < MAX and now - hl["son_k"].get(s, 0) >= 3600:
                    g = p * (1 - KAY); hl["acik"][s] = {"g": g, "st": g * (1 + L_SL), "t": now, "yon": -1}; hl["son_k"][s] = now
                    log(f"{hl['ad']} · 💥 {ad(s)} SHORT @ {g:.6g} (15 dk fiyat %{dp*100:.1f}, OI %{doi*100:.1f})")
        if dp < O_FIY or doi >= O_OI: continue                         # K2.5: fiyat ≥+%2 ve OI düşmüş
        with KIL:
            if s in h["acik"] or len(h["acik"]) >= MAX or now - h["son_k"].get(s, 0) < 3600: continue
            g = p * (1 - KAY); h["acik"][s] = {"g": g, "st": g * (1 + O_SL), "t": now, "yon": -1}; h["son_k"][s] = now
            log(f"{h['ad']} · 📉 {ad(s)} SHORT @ {g:.6g} (15 dk fiyat +%{dp*100:.1f}, OI %{doi*100:+.1f})")
def kayit_ozet():
    fs = sorted(os.listdir(KD)); mb = round(sum(os.path.getsize(os.path.join(KD, f)) for f in fs) / 1e6, 2)
    return {**KY, "dosya": len(fs), "mb": mb}

def veri():
    o = {"v": KV, "kayit": kayit_ozet(), "btc": X["btc"], "ema": X["ema"], "rejim": bool(X["btc"] and X["ema"] and X["btc"] > X["ema"]), "t0": X["t0"], "hata": X["hata"], "log": X["log"][-25:][::-1], "H": {}}
    for k, h in H.items():
        g = h["gecmis"]; P = []
        for s, q in h["acik"].items():
            c = X["fy"].get(s) or q["g"]; P.append({"s": ad(s), "g": q["g"], "c": c, "st": q["st"], "tik": q.get("tik", 0), "tp1": q["g"] * (1 - P_TP), "tp2": q["g"] * (1 - P_TP2) if k == "P" else None, "bitis": q["t"] + P_GUN * 86400, "pnl": round(q.get("yar", 0.0) + q.get("kalan", 1.0) * q.get("not", NOT) * q.get("yon", 1) * (c / q["g"] - 1) - q.get("not", NOT) * GTK, 3), "t": q["t"]})
        o["H"][k] = {"ad": h["ad"], "n": len(g), "kaz": sum(1 for x in g if x["pnl"] > 0), "top": round(sum(x["pnl"] for x in g), 3), "acik_pnl": round(sum(p["pnl"] for p in P), 3),
                     "P": P, "bek": [{"s": ad(s) + " ⏳", "lim": b["ust"]} for s, b in h.get("fbek", {}).items()], "son": g[-15:][::-1]}
    return o

SAYFA = """<!doctype html><html lang=tr><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Kağıt Deneme</title>
<style>body{margin:0;background:#0a0b0f;color:#eef1f7;font:14px/1.45 system-ui}.w{max-width:440px;margin:auto;padding:14px 16px 40px}.k{background:#12141b;border:1px solid #232735;border-radius:14px;padding:12px 14px;margin:8px 0}
.g{color:#00c087}.r{color:#f6465d}.s{color:#7d8597;font-size:12px}h1{font-size:19px}h2{font-size:15px;margin:18px 0 6px}.ust{display:grid;grid-template-columns:1fr 1fr;gap:8px}.n{font:800 22px system-ui}</style></head>
<body><div class=w><h1>🧪 Kağıt Deneme <span class=s id=v></span></h1><div class=s>Sadece kağıt — gerçek para yok. 🚀📉 Pompa SHORT: 24 saatte +%30'dan fazla yükselen coine SHORT; stop %20 yukarı; %20 düşünce yarısı kapanır ve stop girişe çekilir, kalan yarı %35'te kapanır; en çok 3 gün. İşlem başı 2 $ × 3x (6 $ pozisyon), en çok 3 işlem. Aynı coine 3 gün tekrar yok. 🔔📉 Tepe teyidi SHORT: son 3 günde +%30 yükselmiş, zirvesinden %15 inmiş ve 4 saatlik mumu EMA20'nin altına kapanmış coine SHORT; stop %20, %15 kârda kâr kilidi, TP %20, en çok 3 gün, en çok 2 işlem. 📼 Veri kaydı devam ediyor.</div>
<div class=k id=rej></div><div class=ust id=ust></div><div id=det></div><h2>Kayıt</h2><div class="k s" id=log></div></div>
<script>const f=(x,d=3)=>(x>0?'+':'')+Number(x).toFixed(d),c=x=>x>=0?'g':'r',sa=t=>new Date(t*1000).toLocaleString('tr-TR',{timeZone:'Europe/Stockholm',day:'2-digit',month:'2-digit',hour:'2-digit',minute:'2-digit'});
async function y(){try{const d=await(await fetch('api',{cache:'no-store'})).json();v.textContent=d.v;
rej.innerHTML=d.btc?`BTC ${d.btc.toFixed(0)} · EMA72sa ${d.ema.toFixed(0)} → ${d.rejim?'<b class=g>₿ filtre AÇIK (yeni işlem açar)</b>':'<b class=r>₿ filtre KAPALI (yeni işlem açmaz)</b>'}`:'BTC okunuyor…';if(d.kayit)rej.innerHTML+=`<div class=s>📼 Veri kaydı: ${d.kayit.tk} fiyat/OI · ${d.kayit.ob} emir defteri · ${d.kayit.ls} long/short satırı · ${d.kayit.mb} MB${d.kayit.hata?' · <span class=r>'+d.kayit.hata+'</span>':''}</div>`;
ust.innerHTML=Object.keys(d.H).map(k=>{const h=d.H[k];return `<div class=k><div class=s>${h.ad}</div><div class="n ${c(h.top)}">${f(h.top,2)} $</div><div class=s>${h.n} kapanan · ${h.kaz} kâr<br>açık ${h.P.length}: <span class=${c(h.acik_pnl)}>${f(h.acik_pnl,2)}</span></div></div>`}).join('');
det.innerHTML=Object.keys(d.H).map(k=>{const h=d.H[k];return `<h2>${h.ad}</h2>`+(h.P.map(p=>`<div class=k><b>${p.s}</b> <span class="${c(p.pnl)}">${f(p.pnl)} $</span><div class=s>giriş ${p.g.toPrecision(5)} → şimdi ${p.c.toPrecision(5)}<br>⛔ stop ${p.st.toPrecision(5)}${p.tik?' (girişe çekildi)':''}<br>${p.tp2?`🎯 TP1 ${p.tp1.toPrecision(5)} (%20, yarısı)${p.tik?' ✓':''} · 🎯🎯 TP2 ${p.tp2.toPrecision(5)} (%35)`:`🎯 TP ${p.tp1.toPrecision(5)} (%20) · 🔒 %15 kârda stop kâra`}<br>⌛ en geç ${sa(p.bitis)}</div></div>`).join('')||'<div class="k s">Açık işlem yok</div>')+(h.bek.length?`<div class=s>⏳ teyit bekleniyor: ${h.bek.map(b=>b.s).join(', ')}</div>`:'')+(h.son.length?`<div class="k s">${h.son.map(x=>`${sa(x.tk)} · <b>${x.s}</b> <span class=${c(x.pnl)}>${f(x.pnl)}</span> · ${x.neden}`).join('<br>')}</div>`:'')}).join('');
log.innerHTML=d.log.map(l=>sa(l[0])+' · '+l[1]).join('<br>')}catch(e){}}y();setInterval(y,5000)</script></body></html>"""

class S(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        p = self.path.split("?")[0].rstrip("/")
        if p == "/api":
            with KIL: b = json.dumps(veri()).encode(); t = "application/json"
        elif p == "/kayit":
            b = json.dumps({"ozet": kayit_ozet(), "dosyalar": sorted(os.listdir(KD))}).encode(); t = "application/json"
        elif p.startswith("/kayit/") and os.path.basename(p) in os.listdir(KD):
            with open(os.path.join(KD, os.path.basename(p)), "rb") as f: b = f.read()
            t = "application/gzip"
        else: b = SAYFA.encode(); t = "text/html; charset=utf-8"
        self.send_response(200); self.send_header("Content-Type", t); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)

if __name__ == "__main__":
    threading.Thread(target=dongu, daemon=True).start()
    threading.Thread(target=kaydedici, daemon=True).start()
    ThreadingHTTPServer(("0.0.0.0", int(os.getenv("PORT", "8080"))), S).serve_forever()
