# 💵 GERÇEK PARA — 🎈 Pompa Sonu'nun gerçek ikizi. Sürüm G1.1 (04.12)
# G3.0 (30.12, MAGMA 'less than the minimum amount 5 USDT'): adet yuvarlanınca 5 $ altına düşerse en küçük geçerli adede yükselt (en çok 1,8× hedef).
# G2.9 (28.12, Sadık Telegram'da '⚠️ kademeli olmadı' gördü): tek kademede son adımdan sonra 0 adet hesaplanıp hata veriyordu → TP iptal edilip yeniden konuyordu. Düzeltildi.
# G2.8 (17.12): TP_KADEME = [(yüzde, oran), ...] ayarlıysa borsaya birden çok reduceOnly limit TP konur (ör. %20'de yarı, %35'te yarı).
#       Kademeli TP konamazsa tek TP (ilk kademe, tüm adet) denenir. Kapanışta hepsi iptal edilir.
# G2.7 (16.12, KRİTİK): Bitget küçük coinlerde bakım marjı yüksek → 10x izole tasfiye ~%5'te geliyor, stop (%6/%9) ondan SONRA
#       kaldığı için BR/O (ve önce SKYAI/LYN/POWER) TASFİYE oldu (−0,92..−1,0 $). Artık açılışta pozisyonun tasfiye fiyatı okunur, stop
#       giriş→tasfiye yolunun %70'inden uzaksa oraya çekilir (log: 🛡️).
# G2.6 (14.12, Sadık "koy sorun olmayacaksa"): TP_YUZDE ayarlıysa (sadece 🕯️ Uzun Fitil, %4) işlem açılır açılmaz borsaya girişin
#       +%4'ünde reduce-only LİMİT satış emri konur → hızlı coinlerde (MIRA) piyasa emriyle geç/kaymalı satış yerine tam %4'ten satar.
#       Limit dolarsa pozisyon kapanır ve "🎯 borsada TP doldu" yazılır; stop olursa ya da kağıt bot erken kapatırsa limit emir iptal edilir.
# G2.5: HATA — elle kapatma ile borsa-kapanış tespiti aynı anda çalışınca işlem İKİ kez kaydediliyordu (07.12 JUP +1,614 iki kez →
#       zarar sayacı/kapanan toplamı şişti). Kayıt artık kilit içinde tek sefer; açılışta aynı işlemin çift kaydı silinip sayaç düzeltilir.
# G2.4: KRİTİK HATA: Bitget pozisyon stopu (pos_loss) tektir — yeni stop konunca eskisinin YERİNE geçip AYNI emir numarasını döndürüyor;
#       kod sonra 'eski' numarayı iptal edince yeni stop da siliniyordu (WIF/JUP TP1 sonrası borsada stopsuz kaldı). Artık aynı numarayı iptal etmez;
#       ayrıca dakikada bir borsadaki SL listesi kontrol edilir, stopu görünmeyen pozisyona stop yeniden konur (fiyat stopu geçmişse hemen kapatılır).
# G2.3: Sadık 06.12 01:18 "borsada SL/TP göremiyorum": borsadaki bekleyen TP/SL emirleri dakikada bir okunur (X['borsa_sl']) ve panelde
#       her işlemin yanında gösterilir — stop gerçekten borsada mı, doğrulanabilsin.
# G2.2: HATA DÜZELTME (Sadık 05.12 00:47 "4 işlem açmış, borsada 1"): aynı taramada aynı saniyede açılan kağıt işlemler aynı
#       'kullanilan' anahtarını (sadece zaman) paylaşıyordu → ilki açılınca diğerleri atlanıyordu. Anahtar artık coin+zaman.
# G2.1: Sadık 04.12 19:41 "sen karar ver" → 2. kopya: 🎈 Pompa Sonu SHORT, 3 USDT × 2x izole (tasfiye ~%45), borsa stopu en çok %30, en çok 2 işlem; dosya gercek_ps.json.
# G2.0: Sadık 04.12 — gerçek ikiz artık 🟢 DİPTEN LONG (long+short destekli), 2 USDT marjin, 3x izole, en çok 4 işlem; zarar sayacı sıfırlandı.
# G1.2: Sadık 04.12 onayı — 3x izole, 3 USDT marjin (pozisyon 9 $); borsa stopu = kağıt stop ama en fazla girişin %28 üstü (tasfiye ~%31'den önce). Açılış yeniden AÇIK.
# G1.1: yeni açılış DURDURULDU — 5x izole kaldıraçta tasfiye fiyatı (girişin ~%19 üstü) uzak stoptan önce geliyor (STRK, BTW tam marjin kaybı).
# Sadık 02.12'de açıkça onayladı: "şimdi küçük başla", işlem başı 3 USDT marjin, 5x izole, aynı anda en çok 3 gerçek işlem.
# Kural kağıttaki Pompa Sonu ile birebir aynı: kağıt bot short açınca gerçekte de piyasa emriyle short açılır;
# kağıttaki stop (tepe+%1, TP merdiveninde kilitlenen stop) borsaya da konur/taşınır; kağıt işlem kapanınca gerçek de kapanır.
# Panelde her gerçek işlemin yanında ✋ Kapat düğmesi (ISLEM_SIFRE ile).
# Güvenlik: borsada her zaman stop emri (bot kapansa bile), toplam gerçekleşen zarar −15 $'a inerse yeni gerçek işlem açılmaz.
# Railway değişkenleri (Sadık kendisi girer, sohbete yazılmaz): BITGET_API, BITGET_SEC, BITGET_PASS, ISLEM_SIFRE (en az 6 karakter)
import hmac, json, os, threading, time, traceback

GV = "G3.0 (30.12)"
BOT, DOSYA_AD, BOT_AD = "DL", "gercek.json", "🟢 Dipten Long"     # G2.1: aynı modülün 2. kopyası 🎈 Pompa Sonu için (main.py ayarlar)
DURDUR = False   # G1.1: yeni gerçek işlem açılmıyor — 5x izole'de tasfiye (~%19) stoptan (tepe+%1, %20–36 uzakta) önce geliyor; Sadık'ın kararı bekleniyor
MJ, LEV, MAXG, ZARAR_SINIR = 2.0, 3, 4, -15.0                   # G1.2: kaldıraç 5x → 3x (Sadık 04.12 onayı)
TP_KADEME = None                                                # G2.8: [(0.20, 0.5), (0.35, 0.5)] gibi
TP_YUZDE = None                                                  # G2.6: borsada limit TP (ör. 0.04); None = yok
STOP_MAX = 0.28                                                  # G1.2: borsa stopu en fazla girişin %28 üstü (3x izole tasfiye ~%31 — tasfiyeden önce stop)
KIL = threading.RLock()
G = {"islem": {}, "gecmis": [], "log": [], "zarar": 0.0, "kullanilan": {}}    # kullanilan: kağıt işlemin açılış zamanı → aynı işlem iki kez açılmasın
X = {"ex": None, "mt": 0, "yanlis": [], "bakiye": None, "bakiye_t": 0, "hata": "", "poz": {}}
DOSYA = None

def hazir(): return bool(os.getenv("BITGET_API") and os.getenv("BITGET_SEC") and os.getenv("BITGET_PASS"))
def sifre_var(): return len(os.getenv("ISLEM_SIFRE", "")) >= 6
def ad(s): return s[:-4]
def cs_(s): return s[:-4] + "/USDT:USDT"

def log(m):
    with KIL: G["log"].append([int(time.time()), m]); del G["log"][:-150]
    print("💵 " + m, flush=True)

def kaydet():
    if not DOSYA: return
    with KIL:
        tmp = DOSYA + ".tmp"
        with open(tmp, "w") as f: json.dump(G, f, ensure_ascii=False)
        os.replace(tmp, DOSYA)

def yukle(klasor):
    global DOSYA
    DOSYA = os.path.join(klasor, DOSYA_AD)
    try:
        with open(DOSYA) as f: G.update(json.load(f))
    except Exception: pass
    gor, temiz = set(), []                                             # G2.5: çift kayıtları temizle, sayacı düzelt
    for h in G.get("gecmis", []):
        k = (h.get("s"), h.get("t"), h.get("tk"))
        if k in gor:
            if h.get("pnl") is not None: G["zarar"] = G.get("zarar", 0) - h["pnl"]
            continue
        gor.add(k); temiz.append(h)
    G["gecmis"] = temiz
    if G.get("bot") != BOT:                                                # G2.0: yeni bot → zarar sayacı sıfırdan
        G["bot"] = BOT; G["zarar"] = 0.0; G["kullanilan"] = {}; G["log"].append([int(time.time()), f"{BOT_AD} gerçek başladı — sayaç sıfırlandı"])

def sifre_dogru(s):
    now = time.time(); X["yanlis"] = [t for t in X["yanlis"] if now - t < 600]
    if len(X["yanlis"]) >= 5: return False, "Çok fazla yanlış şifre — 10 dk bekle."
    if sifre_var() and hmac.compare_digest(str(s or ""), os.getenv("ISLEM_SIFRE", "")): return True, ""
    X["yanlis"].append(now); return False, "İşlem şifresi yanlış."

def ex():
    if X["ex"] is None:
        import ccxt
        x = ccxt.bitget({"apiKey": os.getenv("BITGET_API"), "secret": os.getenv("BITGET_SEC"), "password": os.getenv("BITGET_PASS"),
                         "options": {"defaultType": "swap"}, "enableRateLimit": True, "timeout": 20000})
        x.load_markets(); X["ex"] = x; X["mt"] = time.time()
        try: x.set_position_mode(False, None, {"productType": "USDT-FUTURES"})
        except Exception: pass
    elif time.time() - X["mt"] > 3600:
        try: X["ex"].load_markets(True); X["mt"] = time.time()
        except Exception: pass
    return X["ex"]

def poz(x, cs):
    return next((p for p in x.fetch_positions([cs]) if float(p.get("contracts") or 0) > 0), None)

def plan_iptal(x, cs, oid):
    if not oid: return
    for prm in ({"trigger": True, "planType": "pos_loss"}, {"trigger": True, "planType": "loss_plan"}, {"trigger": True, "planType": "normal_plan"}):
        try: x.cancel_order(oid, cs, prm); return
        except Exception: pass

def plan_koy(x, cs, adet, fiyat, u=-1):
    """Pozisyon stopu (mark fiyatıyla). u=1 long, −1 short. Döner (id, fiyat) ya da (None, hata)."""
    fy = x.price_to_precision(cs, fiyat)
    try:
        r = x.private_mix_post_v2_mix_order_place_tpsl_order({"symbol": cs.split("/")[0] + "USDT", "productType": "USDT-FUTURES", "marginCoin": "USDT",
                                                              "planType": "pos_loss", "triggerPrice": fy, "triggerType": "mark_price", "holdSide": "buy" if u == 1 else "sell"})
        oid = (r.get("data") or {}).get("orderId")
        if str(r.get("code")) == "00000" and oid: return oid, float(fy)
        hata = str(r)[:140]
    except Exception as e: hata = str(e)[:140]
    try:
        o = x.create_order(cs, "market", "sell" if u == 1 else "buy", adet, None, {"stopLossPrice": fy, "reduceOnly": True, "marginMode": "isolated"})
        return o.get("id") or (o.get("info") or {}).get("orderId"), float(fy)
    except Exception as e: return None, hata + " · " + str(e)[:100]

def tp_koy(x, cs, adet, g, u):                                          # G2.6: reduce-only limit TP
    if not TP_YUZDE: return None, None
    try:
        fy = float(x.price_to_precision(cs, g * (1 + TP_YUZDE * u)))
        o = x.create_order(cs, "limit", "sell" if u == 1 else "buy", adet, fy, {"reduceOnly": True, "marginMode": "isolated"})
        oid = o.get("id") or (o.get("info") or {}).get("orderId")
        return (oid, fy) if oid else (None, str(o)[:100])
    except Exception as e: return None, str(e)[:120]

def tp_iptal(x, cs, q):
    for oid in ([q["tpid"]] if q.get("tpid") else []) + list(q.get("tpids") or []):
        try: x.cancel_order(oid, cs)
        except Exception: pass

def tp_kademe_koy(x, cs, adet, g, u):                                   # G2.8: birden çok limit TP
    ids, fys = [], []
    try:
        kalan = adet
        for i, (yz, oran) in enumerate(TP_KADEME):
            a = kalan if i == len(TP_KADEME) - 1 else float(x.amount_to_precision(cs, adet * oran))
            fy = float(x.price_to_precision(cs, g * (1 + yz * u)))
            o = x.create_order(cs, "limit", "sell" if u == 1 else "buy", a, fy, {"reduceOnly": True, "marginMode": "isolated"})
            oid = o.get("id") or (o.get("info") or {}).get("orderId")
            if not oid: raise Exception(str(o)[:80])
            ids.append(oid); fys.append(fy)
            if i < len(TP_KADEME) - 1: kalan = float(x.amount_to_precision(cs, kalan - a))   # G2.9: son kademeden sonra 0 adet hesaplama (hata veriyordu)
        return ids, fys, None
    except Exception as e:
        for oid in ids:
            try: x.cancel_order(oid, cs)
            except Exception: pass
        try:                                                           # yedek: tek TP, ilk kademe, tüm adet
            fy = float(x.price_to_precision(cs, g * (1 + TP_KADEME[0][0] * u)))
            o = x.create_order(cs, "limit", "sell" if u == 1 else "buy", adet, fy, {"reduceOnly": True, "marginMode": "isolated"})
            oid = o.get("id") or (o.get("info") or {}).get("orderId")
            return ([oid] if oid else []), [fy], "kademeli olmadı, tek TP: " + str(e)[:60]
        except Exception as e2: return [], [], str(e2)[:100]

def kaldirac(x, cs):
    sym = cs.split("/")[0] + "USDT"; base = {"symbol": sym, "productType": "USDT-FUTURES", "marginCoin": "USDT"}; hata = ""
    try: x.private_mix_post_v2_mix_account_set_margin_mode(dict(base, marginMode="isolated"))
    except Exception as e: hata = "izole mod: " + str(e)[:80]
    for hs in ("long", "short", None):
        try: x.private_mix_post_v2_mix_account_set_leverage(dict(base, leverage=str(LEV), **({"holdSide": hs} if hs else {})))
        except Exception as e: hata = (hata + " · " if hata else "") + f"kaldıraç {hs or ''}: " + str(e)[:80]
    try:
        d = x.private_mix_get_v2_mix_account_account(base).get("data") or {}
        mm = d.get("marginMode"); lv = float(d.get("isolatedLongLever") or 0); ls = float(d.get("isolatedShortLever") or 0)
        if mm == "isolated" and abs(lv - LEV) < 0.01 and abs(ls - LEV) < 0.01: return True, ""
        return False, f"borsada mod {mm}, izole kaldıraç long {lv:g}x / short {ls:g}x (istenen {LEV}x){' · ' + hata if hata else ''}"
    except Exception as e: return False, "kaldıraç okunamadı: " + str(e)[:100]

def ac(s, kq):
    """kq: kağıttaki pozisyon (u=1 long / −1 short)."""
    u = kq["u"]
    x = ex(); cs = cs_(s)
    ok, neden = kaldirac(x, cs)
    if not ok: log(f"✖️ {ad(s)} gerçek açılmadı — {neden}"); return
    fiyat = float(x.fetch_ticker(cs)["last"])
    adet = float(x.amount_to_precision(cs, MJ * LEV / fiyat))
    if adet * fiyat < 5.15:                                                  # G3.0: Bitget en az 5 USDT — pahalı coinde adet yuvarlanınca altına düşüyordu (MAGMA 4,13 $)
        a_ = 5.3 / fiyat
        for _ in range(8):
            adet = float(x.amount_to_precision(cs, a_))
            if adet * fiyat >= 5.15: break
            a_ *= 1.25
        if adet * fiyat > MJ * LEV * 1.8: log(f"✖️ {ad(s)} gerçek açılmadı — en küçük emir {adet * fiyat:.2f} $ (çok büyük)"); return
    if adet <= 0: log(f"✖️ {ad(s)} gerçek açılmadı — adet çok küçük"); return
    if u * (fiyat - kq["stop"]) <= fiyat * 0.002: log(f"✖️ {ad(s)} gerçek açılmadı — fiyat stopa çok yakın/öte"); return
    o = x.create_order(cs, "market", "buy" if u == 1 else "sell", adet, None, {"marginMode": "isolated"})
    time.sleep(1.5); p = poz(x, cs)
    if not p: log(f"⚠️ {ad(s)} emir gönderildi ama pozisyon görünmüyor ({(o or {}).get('id')})"); return
    g = float(p.get("entryPrice") or fiyat); adet = float(p["contracts"])
    st0 = max(kq["stop"], g * (1 - STOP_MAX)) if u == 1 else min(kq["stop"], g * (1 + STOP_MAX))
    try:                                                               # G2.7: stop tasfiye fiyatının önünde olsun (yolun %70'i)
        liq = float(p.get("liquidationPrice") or 0)
        if liq > 0 and u * (g - liq) > 0:
            sinir = g - 0.7 * (g - liq)
            if u * (st0 - sinir) < 0: log(f"🛡️ {ad(s)} tasfiye {liq:g} çok yakın → stop {st0:g} yerine {sinir:g}"); st0 = sinir
    except Exception: pass
    sid, sf = plan_koy(x, cs, adet, st0, u)
    tpids, tpler, tpnot = [], [], None
    if TP_KADEME: tpids, tpler, tpnot = tp_kademe_koy(x, cs, adet, g, u); tpid, tpf = None, (tpler[0] if tpler else None)
    else: tpid, tpf = tp_koy(x, cs, adet, g, u)
    with KIL: G["islem"][s] = {"u": u, "giris": g, "adet": adet, "t": int(time.time()), "kt": kq["t"], "stop": sf if sid else None, "sid": sid, "tpid": tpid, "tpids": tpids, "tp": tpf, "tpler": tpler}
    log(f"✅ {ad(s)} GERÇEK {'LONG' if u == 1 else 'SHORT'} @ {g:g} · {adet:g} adet · {MJ:g} $ × {LEV}x" + (f" · borsada stop {sf:g}" if sid else f" · 🚨 STOP KONAMADI ({sf}) — Bitget'ten elle stop koy!")
        + (f" · borsada TP limit {tpf:g}" if tpid else (f" · ⚠️ TP limit konamadı ({tpf})" if TP_YUZDE else ""))
        + ((f" · borsada TP {' / '.join(f'{v:g}' for v in tpler)}" + (f" ⚠️ {tpnot}" if tpnot else "")) if TP_KADEME and tpids else (f" · ⚠️ TP konamadı ({tpnot})" if TP_KADEME else "")))
    kaydet()

def kapandi(s, neden):
    q = G["islem"].get(s)
    if not q: return
    pnl = None
    try:
        x = ex()
        r = x.private_mix_get_v2_mix_position_history_position({"symbol": s, "productType": "USDT-FUTURES", "limit": "5"})
        for h in ((r.get("data") or {}).get("list") or []):
            if int(h.get("ctime") or 0) // 1000 >= q["t"] - 60:
                pnl = float(h.get("netProfit") if h.get("netProfit") not in (None, "") else h.get("pnl") or 0); break
        if q.get("sid"): plan_iptal(x, cs_(s), q["sid"])
        tp_iptal(x, cs_(s), q)
    except Exception: pass
    with KIL:
        if G["islem"].pop(s, None) is None: return                     # G2.5: başka iş parçacığı zaten kaydetti
        if pnl is not None: G["zarar"] += pnl
        G["gecmis"].append({"s": ad(s), "giris": q["giris"], "t": q["t"], "tk": int(time.time()), "pnl": round(pnl, 3) if pnl is not None else None, "neden": neden})
        del G["gecmis"][:-100]
    log(f"{'💰' if (pnl or 0) > 0 else '🔻'} {ad(s)} GERÇEK KAPANDI · {neden} · " + (f"{pnl:+.3f} $" if pnl is not None else "kâr okunamadı"))
    kaydet()

def kapat(s, neden="✋ elle kapatıldı"):
    s = s.upper()
    if not s.endswith("USDT"): s += "USDT"
    q = G["islem"].get(s)
    if not q: return False, "Böyle bir gerçek işlem yok."
    if q.get("kapaniyor") and time.time() - q["kapaniyor"] < 30: return False, "Zaten kapatılıyor."
    q["kapaniyor"] = time.time()
    try:
        x = ex(); cs = cs_(s); tp_iptal(x, cs, q); p = poz(x, cs)
        if p: x.create_order(cs, "market", "sell" if q.get("u", -1) == 1 else "buy", float(p["contracts"]), None, {"reduceOnly": True})
    except Exception as e: q["kapaniyor"] = 0; return False, f"Kapatılamadı: {str(e)[:120]} — Bitget'ten elle kapat!"
    time.sleep(1.5); kapandi(s, neden); return True, "Kapatıldı."

def borsa_sl_oku(x):                                                    # G2.3: borsadaki bekleyen TP/SL emirleri
    if time.time() - X.get("bsl_t", 0) < 60: return
    X["bsl_t"] = time.time(); d = {}
    try:
        r = x.private_mix_get_v2_mix_order_orders_plan_pending({"productType": "USDT-FUTURES", "planType": "profit_loss"})
        for o in ((r.get("data") or {}).get("entrustedList") or []):
            d.setdefault(o.get("symbol"), []).append({"tur": o.get("planType"), "fiyat": float(o.get("triggerPrice") or 0), "yon": o.get("holdSide") or o.get("posSide")})
        X["borsa_sl"] = d; X["bsl_hata"] = None
    except Exception as e: X["bsl_hata"] = str(e)[:120]

def senkron(PS):
    """Her ~10 sn: kağıttaki Pompa Sonu ile gerçeği eşitle."""
    x = ex()
    with KIL: acik = dict(G["islem"])
    if acik: borsa_sl_oku(x)
    for s, q in acik.items():                                  # 1) gerçek açıklar
        try: p = poz(x, cs_(s))
        except Exception as e: X["hata"] = str(e)[:120]; continue
        X["poz"][s] = {"pnl": float(p.get("unrealizedPnl") or 0), "fiyat": float(p.get("markPrice") or 0)} if p else None
        if not p:
            tp_ = q.get("tp"); son_ = None
            try: son_ = float(x.fetch_ticker(cs_(s))["last"]) if tp_ else None
            except Exception: pass
            kapandi(s, "🎯 borsada TP limit doldu" if tp_ and son_ and q.get("u", -1) * (son_ - tp_) >= -abs(tp_) * 0.01 else "⛔ borsada stop / dışarıdan kapandı"); continue
        kq = PS["acik"].get(s)
        if not kq or kq["t"] != q["kt"]: kapat(s, "🤖 kağıt bot kapattı"); continue
        bsl = X.get("borsa_sl")                                         # G2.4: borsada stop yoksa onar
        if bsl is not None and time.time() - X.get("bsl_t", 0) < 50 and time.time() - q["t"] > 60 and not bsl.get(s) and q.get("stop"):
            u_ = q.get("u", -1); mk = float(p.get("markPrice") or 0)
            if mk and u_ * (mk - q["stop"]) <= 0: kapat(s, "⛔ stop seviyesi geçilmiş (borsada stop yoktu)"); continue
            yid, fy_ = plan_koy(x, cs_(s), q["adet"], q["stop"], u_)
            if yid: q["sid"] = yid; bsl[s] = [{"tur": "pos_loss", "fiyat": fy_, "yon": "onarıldı"}]; log(f"🛠️ {ad(s)} borsada stop yoktu → yeniden kondu {fy_:g}"); kaydet()
            else: log(f"⚠️ {ad(s)} borsada stop yok ve konamadı: {fy_}")
        u = q.get("u", -1)
        hedef = max(kq["stop"], q["giris"] * (1 - STOP_MAX)) if u == 1 else min(kq["stop"], q["giris"] * (1 + STOP_MAX))
        try:                                                           # G2.7: açık işlemde de stop tasfiyenin önünde kalsın
            liq = float((p or {}).get("liquidationPrice") or 0)
            if liq > 0 and u * (q["giris"] - liq) > 0:
                sinir = q["giris"] - 0.7 * (q["giris"] - liq)
                if u * (hedef - sinir) < 0: hedef = sinir
        except Exception: pass
        if q.get("stop") and abs(hedef / q["stop"] - 1) > 0.001 and u * (hedef - q["stop"]) > 0:      # kâr kilidi: stopu kâr yönüne taşı
            yeni_id, fy = plan_koy(x, cs_(s), q["adet"], hedef, u)
            if yeni_id:
                if q.get("sid") and str(q.get("sid")) != str(yeni_id): plan_iptal(x, cs_(s), q.get("sid"))   # G2.4: aynı numara = değiştirilmiş emir, iptal etme!
                q["sid"], q["stop"] = yeni_id, fy; X["bsl_t"] = 0
                log(f"🔒 {ad(s)} gerçek stop → {fy:g}"); kaydet()
            else: log(f"⚠️ {ad(s)} gerçek stop taşınamadı ({fy}) — eski stop yerinde")
    if G["zarar"] <= ZARAR_SINIR or DURDUR: return            # 2) yeni açılışlar (güvenlik sınırı · G1.1 durdurma)
    for s, kq in list(PS["acik"].items()):
        ak = f"{s}:{kq['t']}"                                            # G2.2: coin+zaman (aynı saniyede birden çok işlem olabilir)
        if s in G["islem"] or ak in G["kullanilan"] or len(G["islem"]) >= MAXG: continue
        if time.time() - kq["t"] > 120: G["kullanilan"][ak] = 1; continue          # sadece yeni açılanlar (eski kağıt işlemler gerçeğe taşınmaz)
        G["kullanilan"][ak] = 1
        try: ac(s, kq)
        except Exception as e: log(f"✖️ {ad(s)} gerçek açılamadı — {str(e)[:120]}")

def dongu(PS):
    while True:
        try:
            if hazir():
                senkron(PS); X["hata"] = ""
                if time.time() - X["bakiye_t"] > 60:
                    b = ex().fetch_balance({"type": "swap", "productType": "USDT-FUTURES"})
                    X["bakiye"] = float(((b.get("USDT") or {}).get("total")) or 0); X["bakiye_t"] = time.time()
        except Exception as e: X["hata"] = str(e)[:160]; traceback.print_exc()
        time.sleep(10)

def basla(PS, klasor):
    yukle(klasor); threading.Thread(target=dongu, args=(PS,), daemon=True).start()

def veri():
    with KIL:
        return {"v": GV, "bot": BOT_AD, "hazir": hazir(), "sifre": sifre_var(), "hata": X["hata"], "bakiye": X["bakiye"], "zarar": round(G["zarar"], 3), "sinir": ZARAR_SINIR, "dur": DURDUR,
                "mj": MJ, "lev": LEV, "maxg": MAXG,
                "P": [{"s": ad(s), "yon": "LONG" if q.get("u", -1) == 1 else "SHORT", "giris": q["giris"], "adet": q["adet"], "stop": q.get("stop"), "tp": q.get("tp"), "tpler": q.get("tpler"), "t": q["t"], "borsa": (X.get("borsa_sl") or {}).get(s), **(X["poz"].get(s) or {})} for s, q in G["islem"].items()],
                "bsl_hata": X.get("bsl_hata"), "son": G["gecmis"][-20:][::-1], "log": G["log"][-20:][::-1]}
