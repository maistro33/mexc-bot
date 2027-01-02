# 🎯 ÜÇLÜ ONAY — KAĞIT scalp bot (borsaya emir YOK). Sürüm U3.0 (28.11)
# U20.4 (02.01 10:10, Sadık "bırak çok işlem açsın"): U20.3 düşen bıçak koruması KAPALI; sinyal gevşetildi: düşüş ≥ 3×ATR (önce 4), hacim ≥ 2× (önce 3).
# U20.3 (02.01 10:10, BAN dersi: sinyal mumu 0,1803 kapandı, bot 43 sn sonra 0,1736'dan girdi, 22 sn'de −%3,8 stop, −0,45 $): giriş anındaki fiyat
#       sinyal kapanışından 1×ATR'den fazla aşağıdaysa GİRMEZ (testteki varsayım: giriş ≈ kapanış). Kural aynı.
# U20.2 (02.01 00:20, Sadık "çok işlem olsun"): ⚡ scalp'ta "24 sa ≥ +%10" şartı kaldırıldı (SC_CH=−9) → hacmi ≥ 5M her coin (büyükler hariç). Lab: günde ≈16 sinyal (önce ≈1,8).
# U20.1 (01.01 22:25, Sadık "eski bottan kalan paneli kaldır, sadece şu anki scalp, isim aynı olabilir"): yeni panel.html (P3.0) sadece ⚡ Scalp; eski panel panel_eski.html.
#       Eski botun açık işlemi (COW) kapanana kadar aynı listede "eski bot" etiketiyle görünür. ✋ Kapat artık scalp işlemlerini de kapatır.
# U20.0 (01.01 22:20, Sadık "son kez… scalp, 2 USDT 5x, bütün bakiyeyi kullansın, kural koyma, stratejiyi sen belirle, test etmeyle uğraşma"): ⚡ TEREKEME-2.
#       Yükselen coin (24 sa ≥ +%10, hacim ≥ 5M) + 5 dk mum sert KIRMIZI (≥ 4×ATR) + hacim ≥ 3× ort + fiyat 1 günlük EMA üstü → LONG (piyasa).
#       TP 3×ATR (kağıt izler, piyasa ile kapatır), stop 2×ATR (%0,6–4, borsada), en çok 3 sa. 2 USDT × 5x izole, aynı anda en çok 6. Zarar sınırı YOK (Sadık istedi).
#       Claude uyardı: lab testlerinde bu kurulum işlem başı ≈ −%0,05…−0,06 (en az kaybettiren scalp, ama eksi). TEREKEME-1 (pompa short) durdurulmuş kalır.
# U19.9 (01.01 14:30): 💵 TEREKEME-1 yeni gerçek işlem AÇMAZ (gpp.DURDUR). Açık COW/FLUID borsadaki stop + merdivenle yönetilmeye devam; kağıt PP sinyalleri izlenir.
# U19.8 (31.12 15:45, Sadık "ekleyelim"): 🩸 satış baskısı GÖZLEM — radar coinlerinde son 100 işlemin satış payı + açık pozisyon (OI) 1 sa değişimi
#       + 24 sa tepeden düşüş; saatte bir /data/baski.json'a kaydedilir. İŞLEM AÇMAZ, kural değişmedi. ~2 hafta sonra işe yarıyor mu bakılacak.
# U19.7 (31.12 15:35, Sadık "yükselen coine neden yoruldu diyor" — TRIA): radar 🔔 YORULDU ve 📉 SHORT düğmesi artık ŞU ANKİ fiyat da EMA9'un
#       altında (≤ +%1) iken gösterilir. Mum EMA9 altında kapandı ama fiyat tekrar üstüne çıktıysa "⚠️ geri yükseldi — girme". Bot kuralı değişmedi.
# U19.6 (31.12 10:35, Sadık "terekeme botu haricinde açık kalmasın", Railway faturası ~10 $): eski kağıt botlar (Üçlü Onay tarama, DL/PS/HZ/HL/FT/SY/LD,
#       genişlik) ve 7 durmuş gerçek modülün döngüleri (her biri ayrı ccxt + borsa sorgusu) BAŞLATILMAZ → RAM ~1,2 GB idi. Çalışan: 🚀📉 PP + gpp,
#       yorulma radarı, 📡 radar, Telegram, panel. Kural değişmedi. Geri açmak: ESKI_KAPALI = False.
# U19.5 (30.12 11:10, Sadık "MAGMA aç diyorum zaten açık diyor"): gerçek açılamayan kağıt işlem 60 sn sonra iptal (yer boşalır, bekleme süresi konmaz) + G3.0 en az 5 $ düzeltmesi.
# U19.4 (28.12 21:40): gercek.py G2.9 — tek TP'de yanlış '⚠️ kademeli olmadı' uyarısı düzeltildi.
# U19.3 (28.12 13:30, Sadık "merdiveni göremiyorum yoksa kapatmazdım"): panel kartında 🪜 merdiven basamakları (✅/⬜, stop, garanti $, sonraki basamak).
# U19.2 (28.12 01:30, Sadık değişken adlarını verdi): Telegram TELE_TOKEN + MY_CHAT_ID'ye bağlandı.
# U19.1 (28.12 01:15, Sadık "yoruldu mesajı gelmedi… Telegram var zaten Railway'de"): 📲 Telegram bildirimi — yeni 🔔 YORULDU coin, gerçek açılış/kapanış/uyarı.
#       Değişken adı otomatik bulunur (TELEGRAM_TOKEN/TELEGRAM_BOT_TOKEN/TG_TOKEN/BOT_TOKEN + TELEGRAM_CHAT_ID/TG_CHAT_ID/CHAT_ID); değerler okunmaz/gösterilmez.
# U19.0 (27.12 21:00, Sadık "manuel açmayı 2 tane olsun"): bot otomatik en çok 3, panelden 📉 elle +2 (toplam 5; gpp.MAXG 5). Bakiye kontrolü aynı.
# U18.9 (27.12 20:55, Sadık "panele her coinin yorulma durumunu ekle, ona göre manuel açayım"): 🔔 YORULMA RADARI — 24 sa ≥+%25 tüm coinler, 5 dk'da bir:
#       1 sa RSI zirvesi (son 6 kapanmış mum), EMA9 eşiği (bu saat kapanışı bunun altında olmalı), 4 sa yön (EMA20); panelde 📉 düğmesi.
# U18.8 (27.12 14:45, Sadık "yoruldu diye yazsa listede veya yorulmaya şu kadar kaldı"): adaylar 5 dk'da bir güncellenir (RSI zirvesi, şimdiki RSI, EMA9, son kapanış); panelde adım adım yorulma durumu.
# U18.7 (27.12 14:40, Sadık "evet açalım" — MAGMA hemen girişte +%76'dan girip stop −1,16): YORULMA TEYİDİNE GERİ DÖNÜŞ (PP_YORULMA=True).
#       Çıkış aynı: stop %20, %15 kilit + 🪜 merdiven, TP %35. Canlı: yorulma 3/3 kâr (+1,43), hemen giriş 1/1 stop.
# U18.6 (27.12 14:00, Sadık "gerçek botun ismini TEREKEME-1 olarak değiştir"): bot adı TEREKEME-1 (panel + gpp.BOT_AD). Kurallar aynı.
# U18.5 (26.12 21:55, Sadık "tamam yapalım" — kağıt canlıda önde 11/9 +6,36): giriş KAĞIT gibi HEMEN (PP_YORULMA=False; yorulma kodu duruyor, True ile geri döner).
#       Çıkış: stop %20, %15'te kilit (≈+0,55 $) + 🪜 merdiven, TP %35 (borsada). 2 $ × 3x, en çok 3. Lab (saatlik) hemen giriş zayıf: 125 g +3,9 / 400 g −3,5 (yorulma +21/+4,7) — canlı ~10 işlemde yeniden karşılaştır.
# U18.4 (26.12 16:05, Sadık "gerçek botta TP oldu mu yeşil işaret olsa"): panel — kâr garantili açık işlem yeşil çerçeve + 🟢 KÂR GARANTİDE; geçmişte 🟢 kâr / 🔴 zarar.
# U18.3 (24.12 22:50, Sadık "tamam yapalım, kasayı büyütmemiz lazım"): 🪜 MERDİVEN — TP %30 kaldırıldı; %15 kârda stop giriş −%10 (≈+0,55 $), sonra her %5 düşüşte stop %5 aşağı
#       (%20→−%15, %25→−%20 …). Lab: 125 g +22,4 (eski +21,0), 400 g +3,3 (eski +4,7) — nötr. Açık BANK/ZIL borsadaki eski TP %30'u korur.
# U18.2 (22.12 23:12, Sadık 10–20 $ ekledi, "3 işlem yap"): bot otomatik en çok 3 (PP_MAX 3), elle +1 (gpp.MAXG 4). Kademeli TP EKLENMEDİ: yorulma kuralıyla lab'da tek TP %30'dan kötü (125 g 17,8 vs 21,0; 400 g 1,4 vs 4,7).
# U18.1 (22.12 02:25, Sadık "stop olduktan sonra 3 gün kalmıyor tepede, düşüyor"): STOP olan coin 12 sa sonra yeniden aday olabilir (yorulma teyidi şart);
#       kâr/kilit/süre ile kapananlarda 3 gün aynı. Lab: 125 g +22,5→+24,3 $, 400 g −0,2→+1,6 $ (küçük ama iki sette artı).
# U18.0 (22.12 02:15, Sadık "tepeye bir çare bul… tamam yap"): 🔔 YORULMA TEYİDİ — 24 sa +%30 olan coine hemen girilmez, ⏳ aday olur;
#       48 sa içinde 1 sa RSI≥80 (son 6 kapanmış mum) ardından 1 sa kapanış EMA9 altına inince SHORT. Lab (TP %30 + kilit): 125 g +21,0 $ (hemen gir +8,6),
#       400 g 1 sa +4,7 $ (hemen gir +2,2); RSI 75–85 / 24–48 sa komşuları +10…+21. Ortalama bekleme ≈6 sa; adayların ~%45'ine hiç girilmez.
# U17.9 (22.12 02:10, Sadık "tamam yapalım"): TP %20 → TEK TP %30 (gerçek + kağıt PP); yeni işlemlerde geçerli. Açık FRAX/HOME eski TP'de kalır.
# U17.8 (22.12 01:35, Sadık "elle açabilmem için düzelt, bot max 2 kalsın"): bot otomatik en çok 2; panelden 📉 elle 1 fazladan (toplam 3). gpp.MAXG 3 (otomatik sınırı kağıt PP_MAX=2 tutar); elle açışta serbest bakiye kontrolü.
# U17.7 (20.12 14:05, Sadık "işlem aç diyorum zaten açık diyor"): gerçekte kapanan (TP/stop/elle) Pompa Short kağıtta da kapanır → yer boşalır, manuel 📉 açılır.
# U17.6 (20.12 00:30, Sadık "radara aç butonu koy, tepe yakalamışsa manuel açabilelim, panelden"): 📡 radar satırında 📉 SHORT AÇ (ISLEM_SIFRE).
#       Manuel açılış Pompa Short ile aynı kurallarla yönetilir (stop %20, %15'te kâr kilidi, TP %20, en çok 3 gün); en çok 2 açık sınırı geçerli.
# U17.5 (20.12 00:25, Sadık "bir liste olsaydı, yüzde kaç yükselmiş, 24 saat, 2 gün, 3 gün, tepeyi yakalardık"): 📡 RADAR — 20 dk'da bir
#       hacimli tüm kriptolar için 4 sa mumlardan 24 sa / 2 gün / 3 gün değişim, 3 günlük zirve ve zirveden düşüş. İşlem AÇMAZ, sadece liste.
# U17.4 (19.12 11:05, Sadık "alarm kur, tepe yapmış coini kaçırmasın"): 👀 İZLEME ALARMI (işlem AÇMAZ) — stopla kapanan coin 3 gün izlenir;
#       stop sonrası zirvesinden %15 düşünce kayda ve panele "tepe yapmış olabilir" uyarısı düşer (Sadık elle karar verir). Lab: botun
#       kendisinin tekrar girmesi toplamı düşürüyordu (2 işlem sınırı yeni sinyalleri kaçırtıyor), o yüzden sadece uyarı.
# U17.3 (18.12 15:25, Sadık "bazen hedefe ulaşmadan dönen işlemler oluyor"): PP kâr kilidi — fiyat girişten %15 düşünce (≈ +0,90 $)
#       stop girişin %10 altına çekilir (≈ +0,60 $ garanti). Lab: 459 coin +21,6 → +28,0 $; 400 gün 32 coin +16,4 → +23,6 $.
#       %15'e ulaşanların ~%35'i TP'ye gitmeden dönüyordu.
# U17.2 (17.12 21:20): KRİTİK — PP açılınca hemen kaydedilir (önceden restartta kağıt kaybolup gerçek NOT/INIT 'kağıt bot kapattı' ile kapanmıştı).
#       Panel P2.0: tamamen yeni, sadece Pompa Short.
# P1.0 panel (17.12 21:15, Sadık "tertemiz yap paneli"): sade Pompa Short paneli. Not: 6 $ pozisyonda yarım TP Bitget asgari miktarının altında
#       kaldığı için gerçekte TEK TP %20 (tamamı) konur (G2.8 yedeği); kademeli TP kasa büyüyünce kendiliğinden devreye girer.
# U17.0 (17.12 21:10, Sadık "bu strateji kafama yattı, hemen gerçeğe çevir, hiç bekleme"): 💵 GERÇEK PARA 🚀📉 POMPA SHORT (PP).
#       Kural: 5 dk'da bir, 24 sa değişim ≥ +%30 olan kripto (24 sa hacim ≥1M $, delist hariç) → SHORT. Stop %20 yukarı (borsada; 3x tasfiye
#       ~%28–33, G2.7 gerekirse yakına çeker). TP1 %20: yarısı kapanır (borsada limit) ve stop girişe çekilir; TP2 %35: kalan yarı (borsada limit);
#       yoksa 3 gün sonunda kapanır. Aynı coine 3 gün tekrar yok, en çok 2 işlem. Gerçek gpp: 2 USDT marj × 3x (6 $ pozisyon), kendi sayacı −3 $'da durur.
#       Lab: 459 coin 125 gün +30,9 $ (2 $×3, 3 dönem +), 32 coin 400 gün +12,5 $; fonlama modellenmedi; kasa düşüşü 5 $'a kadar görüldü.
# U16.2 (17.12 13:00, Sadık "gerçeği kapat"): 💥 LD gerçekte YENİ işlem açmaz (gld.DURDUR). Tüm gerçek modüller kapalı. Kağıt devam.
# U16.1 (16.12 22:30, Sadık "az kâr kalıyor, iz sürmeyi kapatmak lazım"): 💥 LD iz sürme kaldırıldı → SABİT TP %4 (≈ net +0,40 $),
#       borsaya reduceOnly limit emir olarak konur (kayma yok). Yoksa 60 dk sonra kapanır. Kayıt 46 sa gerçekçi simülasyon: iz %3 +3,09 $ →
#       sabit TP %4 +3,48 $ (yarılar +0,44/+3,05, en iyisi). BASED: zirve +0,46 $ iken iz ile +0,17'de kapanmıştı.
# U16.0 (16.12 19:50, Sadık "bütün yetkiyi veriyorum... bekleme şimdi başla ve büyüt"): 💵 GERÇEK PARA 💥 LİKİDASYON DEVAM SHORT.
#       Kural: her dk, hacimli coinde son 15 dk fiyat ≤−%2 VE açık pozisyon (OI) ≤−%2 (long'lar tasfiye ediliyor) → SHORT.
#       Stop %4 (tasfiyeye yakınsa G2.7 daha yakına çeker); fiyat %4 düşünce stop girişin %1 altına (kâra) çekilir, dipten %3 iz,
#       iz başlayınca en çok 6 sa; hedefe ulaşmazsa 60 dk sonra kapanır. Aynı coine 1 sa tekrar yok, en çok 3 işlem.
#       Gerçek gld: 1 USDT × 10x izole, kendi sayacı −3 $'da durur. Gerçekçi simülasyon (43,5 sa kayıt, kayma + 1 dk gecikmeli giriş):
#       89 işlem +2,78 $ (yarılar +0,87/+1,90) — az veri, garanti yok; Sadık kaybı kabul etti.
# U15.3 (16.12 19:40, Sadık "gerçek botu durdur ve sağlam bir strateji bul"): 📉 SY gerçekte YENİ işlem açmaz (ghs.DURDUR). Açıklar
#       (stoplar borsada, iz sürme devam) kapanana kadar yönetilir. Gerçek SY sonucu: −2,04 $ (16.12 15:07–19:40). Kağıt SY/O devam.
# U15.2 (16.12): /api/poz_gecmis?s=COIN — salt okunur Bitget pozisyon geçmişi (stop öncesi kapanma teşhisi).
# U15.1 (16.12, Sadık "hedefi olması lazım, net kâr 0,40 olsa sonra iz sürme"): 📉 SY kâr kuralı — fiyat girişten %4,1 düşünce (≈ net +0,40 $)
#       stop girişin %3 altına çekilir (≈ net +0,30 $ kilit), sonra en dip fiyattan %2 yukarıda iz sürer; iz başlayınca süre 60 dk → 6 sa.
#       Kayıt verisi 38 sa (kayma dahil): şu anki kural +0,37 $ → bu kural +1,26 $ (3 dönem −0,89/+1,78/+0,37 — hâlâ başa baş civarı).
# U15.0 (16.12, Sadık "sahte yükseliş short iyi gidiyor... hemen gerçek botu ona çevir"): 💵 GERÇEK PARA 📉 SAHTE YÜKSELİŞ SHORT'a geçti.
#       Kural (kağıt deneme O hesabının aynısı): her dk, hacimli coinde son 15 dk fiyat ≥+%2 AMA açık pozisyon (OI) düşmüş (yükseliş short
#       kapanmasından, yeni para yok) → SHORT; stop %6 yukarı (borsada), TP yok, 60 dk sonra kapanır; aynı coine 1 sa tekrar yok, en çok 4.
#       Gerçek ghs: 1 USDT × 10x izole (tasfiye ~%9,5 > stop %6), kendi sayacı −3 $'da durur. 🕯️ Fitil gerçekte YENİ işlem açmaz (ghf.DURDUR;
#       açık olanlar kapanana kadar yönetilir), kağıtta devam eder. Kağıt O: 53 işlem +1,06 $ (sabah −2,03 idi, çok oynak — az veri).
# U14.2 (15.12, Sadık "delist olacak 2 işlem aldı"): KRİTİK — kaldırılacak (delist) kontratlar seçilmez: Bitget offTime/limitOpenTime dolu olan
#       coin (ör. LYN, PNUT 16.12'de kalkıyor) listeden çıkar; liste 10 dk'da bir yenilenir.
# U14.1 (14.12, Sadık "koy sorun olmayacaksa"): gerçek 🕯️ Uzun Fitil işlemlerine borsada +%4 reduce-only LİMİT TP emri konur (gercek.py G2.6) — kaymasız tam %4 satış.
# U14.0: Sadık 11.12 20:18 "fitile geç, o mantık çok iyi": 💵 GERÇEK PARA 🕯️ UZUN FİTİL'e geçti (kağıt deneme C hesabının aynısı, kağıtta
#       11.12: 25 işlem 18 kâr +3,83 $; lab 30 gün +3,9). Kural: son kapanan 5 dk mumda alt fitil ≥%3, kapanış mumun üst 1/3'ünde, hacim ≥3× (24 sa ort.)
#       → LONG; stop fitil dibinin %0,2 altı (en az %1, en çok %10), TP sabit %4 (tek seferde kapanır), en çok 6 sa, en çok 4. Gerçek ghf: 1 USDT × 10x
#       izole (tasfiye ~%9,5 > stop ≤%10 → STOP_MAX %9), toplam −3 USDT'de durur. 🎲 Sürekli Long gerçekte ve kağıtta yeni işlem açmaz (açıklar kapanana kadar yönetilir).
# U13.1: Sadık 05.12 21:58 "TP'leri de göstersin eskisi gibi": gerçek panelde her açık işlemin TP merdiveni (geçenler ✓).
# U13.0: Sadık 05.12 21:45 "kağıdı kaldır, gerçek kalsın, karıştırıyorum": panel artık SADECE gerçek hesabı gösterir (eski panel arsiv/panel_U12.1.html).
#       Sadece-kağıt botlar durdu: Dipten Long, Hızlı, Pompa Sonu yeni sinyal üretmez (açık kağıt işlemleri kapanana kadar yönetilir).
#       🎲 Sürekli Long'un kağıt motoru arka planda kalır (gerçek işlemleri o yönetiyor) ama panelde görünmez.
# U12.1: Sadık 05.12 19:09 "en iyi yerden girsin, limit emirle": 🎲 artık anlık değil, fiyatın %1 altına LİMİT emir koyar (30 dk geçerli);
#       fiyat oraya inince girer (gerçekte o an piyasa emriyle — fiyat limit seviyesinde). Dolmazsa iptal edip başka coine yeni emir.
# U12.0: Sadık 05.12 19:08 "tamam yap dediğim gibi": 🎲 SÜREKLİ LONG — boş yer oldukça hacimli altcoinlerden rastgele LONG, en çok 4;
#       stop %5, TP merdiveni %5 (TP1'de gerçekte net +0,10 kilit, sonra iz), en çok 7 gün. 💵 GERÇEK ghl: 1 USDT × 10x izole (20x'te %5 stop
#       tasfiyeden sonra kalırdı → 10x, tasfiye ~%9,5), toplam −3 USDT'de durur. Lab (30 gün 5 dk, rastgele): 3 gün tutma −4…−13, 7 gün +0,4/+1,2
#       (son 10 gün piyasa yükselişi) — Sadık bilerek deniyor. Pompa Sonu gerçekte yeni işlem açmaz (BLESS kapanana kadar yönetilir).
# U11.1: Sadık 05.12 11:13 "tamam yapalım": lab (200 coin, 30 gün 5 dk, canlı kurallarla) ⚡ Hızlı ~1000 işlem −66 $, 3/3 dönem eksi, 7 ayarın hepsi eksi;
#       gerçek Hızlı 5 işlem −0,86 $ → 💵 gerçek Hızlı DURDURULDU (kağıtta devam), gerçek para 🎈 POMPA SONU'na döndü (3 USDT × 2x, stop ≤%30, en çok 2).
# U11.0: Sadık 05.12 01:03 "gerçek sadece Hızlı olsun, aynı özelliklerle, hiçbir şey değiştirmeden": 💵 GERÇEK artık ⚡ HIZLI DİP'in ikizi
#       (3. gercek.py kopyası ghz, gercek_hz.json): kağıtla aynı 3 USDT × 5x izole, stop kağıtla aynı (dip altı %2,5–4; 5x tasfiye ~%19 uzakta),
#       en çok 3 işlem (bakiye ~12 $ — kağıttaki 10'a yetmez). Dipten Long ve Pompa Sonu gerçekte YENİ işlem açmaz (DURDUR); açık olan AKE
#       kendi stopuyla/kağıtla kapanana kadar yönetilir. Her iki bot kağıtta devam eder.
# U10.3: Sadık 05.12 00:05 "çok erken stop oluyor": U10.2 sonrası 6 işlemin 6'sı sabit %2 stopla 3-10 dk'da kapandı (5 dk gürültüsü).
#       ⚡ stop artık DİBİN %0,5 altına (yapı stopu), en az %2,5 en çok %4; giriş için 2. yeşil mum da şart (dönüş teyidi).
# U10.2: Sadık 04.12 21:52 "TP1 çok yakın, en az +0,10 ile kapansın": ⚡ TP adımı %0,7 → %1,5; TP1 gelince stop başa baş değil,
#       komisyon+kayma sonrası NET +0,10 $ kilitleyen fiyata çekilir (q['kn']). Dipten Long (gerçek ikizi var) değişmedi.
# U10.1: Sadık 04.12 21:18 "daha hızlı": ⚡ Hızlı Dip artık 5 DAKİKALIK mumlara 5 dk'da bir bakar (ayrı iş parçacığı hizli_dongu):
#       24 sa'te ≥%5 düşmüş coinler, son 15 dk'da 24 sa dibi + yeşil dönüş mumu + hacim ≥2x → LONG; stop %2, TP %0,7 merdiven (TP1'de başa baş),
#       en çok 1 sa, en çok 10 işlem, aynı coine 15 dk bekleme. 5 dk verisi lab'da yok — TEST EDİLMEDİ, sadece kağıt.
# U10.0: Sadık 04.12 20:57: ⚡ HIZLI DİP (sadece KAĞIT, ayrı 100 $) — Dipten Long'un gevşek, çok işlemli hâli: 24 sa'te ≥%10 düşüş + hacim ≥3x +
#       yeni dip + dönüş mumu → LONG; stop %3, TP %1 merdiven (TP1'de başa baş), en çok 2 sa, en çok 8 işlem, aynı coine 30 dk bekleme.
#       Lab 4 ay: +2,2/−6,1/−2,2/−12,2 = −18,3 $ (gevşek ayarların en az kötüsü; filtresiz −73 $). Gerçek paraya bağlı DEĞİL.
# U9.2: Sadık 04.12 20:53 "sen yetkilisin": 🟢 Dipten Long'a KAPİTÜLASYON (hacim) filtresi — son 1 saatin en büyük 15 dk hacmi 24 sa ortalamasının ≥5 katı;
#       düşüş eşiği %25 → %15. Lab 4 ay: +5,1/−2,3/−3,2/+6,3 = +5,9 $ (eski kural −8,5 $), günde ~1 işlem. Az örnek — izleniyor.
# U9.1: Sadık 04.12 19:41 "sen karar ver": 🎈 POMPA SONU geri açıldı (kağıt + GERÇEK 3 USDT × 2x izole, borsa stopu en çok %30, en çok 2 işlem,
#       tasfiye ~%45 uzakta). Dipten Long ile yan yana; aynı coinde iki bot birden açmaz (ters yön çakışmasın). Piyasa genişliği filtresi tekrar çalışıyor.
# U9.0: Sadık 04.12: ESKİ BOTLARIN HEPSİ KALDIRILDI (kod arsiv/main_U8.0.py). Tek bot: 🟢 DİPTEN LONG scalp — 24 saatte %25+ düşmüş coin,
#       son 1 saatte 24 saatlik dip yaptı, ilk dönüş mumu (yeşil + önceki mumun tepesini geçti) → LONG. Stop %5, TP %2 merdiven,
#       TP1'de stop başa baş, TP2'den sonra bir önceki TP'ye; en çok 6 sa, en çok 4 işlem. GERÇEK: 2 USDT × 3x izole.
#       Lab 4 ay (kağıt 15 $): +0,9/−0,5/−5,9/−3,0 = −8,5 $ — Sadık 'kötü de olsa deneyeceğiz' dedi (gerçekte ölçek 6 $ → ~−3,4 $/4 ay beklenir).
# U8.0: + 📉 ZAYIF SHORT (5. kağıt sekme, ayrı 100 $): her gün UTC 00:00'da son 7 günün en zayıf 3 altcoinini (24s hacim ≥3M, eski coin yok) SHORT'la,
#       48 saat tut, stop %15, TP yok. Kaynak: kripto kesitsel momentum araştırmaları (kaybedenler kaybetmeye devam eder).
#       Lab 4 ay: +22,8/+14,2/+17,0/+34,8 = +88,8 $ (4 ayın 4'ü artı, 2 yükseliş ayında da); 27 ayarın 26'sı artı (3/7/14 gün, 3/5/10 coin,
#       12/24/48 sa). Fonlama maliyeti (short'lar zayıf coinde öder) ~−0,09 $/işlem ≈ −5 $/ay dahil edilmedi → yine artı.
# U7.0: 💵 Pompa Sonu GERÇEK PARAYA bağlandı (gercek.py, Sadık'ın açık onayı 02.12: 3 USDT × 5x izole, en çok 3 işlem). Kağıtla birebir aynı kural;
#       borsada stop, kağıt kapanınca gerçek de kapanır, panelde ✋ Kapat (ISLEM_SIFRE). Toplam gerçek zarar −15 $'da yeni açılış durur.
# U6.1: 🎈 Pompa Sonu + piyasa genişliği filtresi: altcoinlerin %50'den fazlası 7 günlük ortalamasının üstündeyse (güçlü yükseliş havası) short açmaz.
#       Lab: +31,5/+6,3/+34,7/+16,9 = +89,4 $ (eski +72,0; kötü 2. ay −11 → +6, 4 ayın 4'ü artı); komşu ayarlar ≤0,7 → +74, 20 gün ≤0,5 → +70.
# U6.0: 🧪 Senin (Sadık'ın isteği): teyitler kaldırıldı. Son 4 adet 15 dk mumu hepsi yeşil → SHORT, hepsi kırmızı → LONG; o fiyattan
#       LİMİT emir (maker %0,02), 15 dk geçerli; işlem sayısı sınırı yok (sadece kağıt nakit). Çıkışlar aynı (stop %15, TP %2 merdiven, 6 sa).
#       Lab 4 ay: −81,7/+17,5/−48,0/−52,5 = −164,7 $ (~100 işlem/gün, %57 kazanan) — Sadık bilerek denemek istedi.
# U5.1: 🎈 Pompa Sonu 15 dk kapanışını beklemiyor — 4 saatlik dibe STOP emri koyuyor, fiyat dibi kırdığı an (4 sn içinde) giriyor;
#       tepeden uzaklık sınırı %25 → %35. Lab: +25,7/−11,0/+33,3/+24,0 = +72,0 $ (eski +46,4); stop emri her uzaklık sınırında artı (+25…+72).
# U5.0: + 🎈 POMPA SONU (Claude'un fikri, 4. kağıt sekme, ayrı 100 $): büyük oyuncular küçük coini pompalar, tepede dağıtır, bırakır.
#       Tepeyi tahmin etmez — 3 günde %60+ pompa olmuş coinde 4 saatlik dip KIRILINCA short. Stop: 3 günlük tepenin %1 üstü.
#       TP merdiveni %5 adım (TP2'de stop TP1'e…), en çok 48 sa, coin başına 24 sa bekleme. Lab 4 ay: +24,6/−15,0/+21,0/+15,8 = +46,4 $,
#       %62 kazanan; komşu ayarlar (5 gün/%100 pompa) +30…+34 $ — sağlam. Long aynası (çöküş sonrası) başarısız → sadece short.
# U4.4: 🇯🇵 BNF + 👥 kalabalık filtresi — fonlama ≈ −0,04%/8sa'dan negatifse (herkes short'ta, sıkışma riski) SHORT açmaz;
#       +0,04%/8sa'dan pozitifse (herkes long'da) LONG açmaz. Lab (fonlama verisi olan 3 ay): +9,5/+23,7/+8,3 vs +6,8/+15,8/+11,0 → toplam +56,1 vs +48,2;
#       denenen tüm eşiklerde iyileşme. EUL/VANA short stopları bu durumdaydı (fonlama −0,7…−0,8%).
# U4.3: 🎯 Üçlü Onay DURDURULDU — 4,5 günde 100 → 77 $ (121 işlem, pf 0,68); lab'ın en kötü ayından (−19) daha kötü ve 29.11 testi ayara aşırı
#       hassas çıktı. Yeni işlem/limit/ters yok; açıklar kurala göre kapanır. 🧪 Senin ve 🇯🇵 BNF devam.
# U4.2: 🇯🇵 BNF — %10 hedefte kapatmıyor; hedef görülünce stop en az +%7'ye çıkar ve en iyi fiyattan %3 geriden izler (süre yine 6 saat).
#       Lab 4 ay: +14,6/+6,8/+15,8/+11,0 = +48,2 $ (eski +41,8; iz %2/%3/%5 hepsi daha iyi, her ay ≥ eski)
# U4.1: panel — üstte canlı saat + sonraki tarama sayacı (eskiden son tarama saati yazıyordu); BNF sekmesinde 'sıradaki işleme ne kadar kaldı' kutusu; BNF listesi 25 coin
# U4.0: + 🇯🇵 BNF (Takashi Kotegawa) — 3. kağıt sekme, ayrı 100 $. Fiyat 25 GÜNLÜK ortalamanın %20 altına inince LONG, %20 üstüne çıkınca SHORT
#       (kesişim, 15 dk kapanışında), hemen girer · tek hedef %10 · stop %15 · en çok 6 saat · ters yok. Lab 4 ay: +13/+1/+12/+16 = +41,8 $ (4 ayın 4'ü artı)
# U3.1: panel — hiç zararlı işlem yoksa kâr faktörü '–' yerine '∞' (yeşil); '–' eksi sanılıyordu
# U3.0: + 🧪 SADIK'IN STRATEJİSİ (ayrı sekme, ayrı 100 $ kağıt kasa) — aynı sinyal ve %5 geri çekilme limiti, ama:
#       limit dolmadan önce SON KONTROL (2 gün + 1 saat + 15 dk hâlâ aynı yönde mi? son 15 dk taramasına göre) · stop sonrası TERS AÇMA YOK
#       (laboratuvarda 4 ay: −10,7 $; Üçlü Onay +86,7 $ — Sadık canlı kağıtta yan yana görmek istedi). Üçlü Onay'ın kuralları değişmedi.
# U2.2: (sadece açıklama düzeltmesi) ASIL stop'a gelip zararla kapanan işlemde (TP1 görmüş olsa da) aynı coinde TERS yönde yeni işlem açılır; kâr kilidiyle kapananlar çevrilmez
# U2.1: asıl stop olan işlemde aynı coinde TERS yönde yeni işlem açılır (ters işlem bir daha dönmez) — laboratuvarda 4 ay +54,8 → +86,7 $
# U2.0: GERİ ÇEKİLMEDE GİRİŞ — dürüst laboratuvar testini geçen ilk ayar (432 coin, 4 ay, coinler o anki bilgiyle, ayar sadece geçmiş aylarda seçildi):
#       üç onay gelince hemen girmez; fiyat %5 geri çekilirse limitten girer (emir 8 saat geçerli) · stop %15 · TP'ler %2 arayla · dolduktan sonra en çok 6 saat
#       görmediği 3 ay: +20,4 / −25,8 / +44,3 $ (toplam +38,9 $, ayda ~900 işlem, %60 kazanan) — ince avantaj. Kasa 100 $'dan yeniden (uclu2.json).
# Sadık: "bütün botları kaldıralım, 1 yeni scalp: 2 günlük trend var mı, sonra 1 saatlik, sonra 15 dakika — aynı yöndeyse işlem açsın"
# 3 aylık 15 dk verisinde (40 coin, 54 ayar denendi) 4 dönemin dördünde de artı kalan TEK ayar seçildi:
#   giriş (her 15 dk mum kapanışı): 2 gün önceye göre ≥ %10 yükseliş + son 1 saat yükselmiş (1s mum yeşil ve önceki 1s kapanışın üstü)
#          + son 15 dk mumu yeşil → LONG · tam tersi → SHORT · market giriş
#   çıkış: stop %4 · TP'ler %1 arayla (sınırsız) · TP2'de stop TP1'e, TP3'te TP2'ye… (▲) · en çok 6 saat
#   para : 100 $ kağıt · 3 $ × 5x · en çok 30 açık · aynı coine 30 dk sonra tekrar
#   test : 3 ayda 4.679 işlem, %60 kazanan, +85,9 $ (dönemler +2,2 / +10,6 / +14,5 / +61,2) — avantaj ince (işlem başı ~2 sent), kârın çoğu son dönemde
# U1.4: panelde TP çubukları TP5'ten sonra da çoğalır (TP6, TP7…)
# U1.3: stop olunca kapanış fiyatı = stop fiyatı (+ kayma) — gerçek borsadaki stop emri gibi; önceden 4 sn gecikmeyle o anki fiyattan kapanıyordu (EVAA/INIT)
# U1.2: aynı yönde en çok 5 işlem (5 long + 5 short) — piyasa tek yöne gidince toplu stop riskini azaltır
# U1.1: stop %4 → %8 (Sadık: biraz geniş) — 3 ayda +85,9 → +123,2 $, dört dönemde de artı (+17 / +7 / +20 / +81)
# Eski Momentum botları (ani patlama / merdiven / serbest) arsiv/ klasöründe.
import json, os, threading, time, traceback, base64, hmac
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import requests
import gercek                                                           # U7.0 · U9.0: 💵 Dipten Long gerçek ikizi
import importlib.util                                                   # U9.1: aynı gercek.py'nin 2. kopyası → 🎈 Pompa Sonu gerçek
_sp = importlib.util.spec_from_file_location("gercek_ps", os.path.join(os.path.dirname(os.path.abspath(__file__)), "gercek.py"))
gps = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(gps)
gps.BOT, gps.DOSYA_AD, gps.BOT_AD = "PS", "gercek_ps.json", "🎈 Pompa Sonu"
gps.MJ, gps.LEV, gps.MAXG, gps.STOP_MAX = 3.0, 2, 2, 0.30                # 2x izole tasfiye ~%45 → stop en çok %30
gps.DURDUR = True; gercek.DURDUR = True   # U12.0: gerçekte sadece 🎲 Sürekli Long yeni işlem açar
  # U11.1: gerçekte sadece 🎈 Pompa Sonu yeni işlem açar                                # U11.0: gerçekte sadece ⚡ Hızlı yeni işlem açar
_sh = importlib.util.spec_from_file_location("gercek_hz", os.path.join(os.path.dirname(os.path.abspath(__file__)), "gercek.py"))
ghz = importlib.util.module_from_spec(_sh); _sh.loader.exec_module(ghz)   # U11.0: ⚡ Hızlı Dip gerçek ikizi
_sl = importlib.util.spec_from_file_location("gercek_hl", os.path.join(os.path.dirname(os.path.abspath(__file__)), "gercek.py"))
ghl = importlib.util.module_from_spec(_sl); _sl.loader.exec_module(ghl)   # U12.0: 🎲 Sürekli Long gerçek ikizi
ghl.BOT, ghl.DOSYA_AD, ghl.BOT_AD = "HL", "gercek_hl.json", "🎲 Sürekli Long"
ghl.MJ, ghl.LEV, ghl.MAXG, ghl.STOP_MAX, ghl.ZARAR_SINIR = 1.0, 10, 4, 0.05, -3.0   # 10x tasfiye ~%9,5 > stop %5
_sf = importlib.util.spec_from_file_location("gercek_ft", os.path.join(os.path.dirname(os.path.abspath(__file__)), "gercek.py"))
ghf = importlib.util.module_from_spec(_sf); _sf.loader.exec_module(ghf)   # U14.0: 🕯️ Uzun Fitil gerçek ikizi
ghf.BOT, ghf.DOSYA_AD, ghf.BOT_AD = "FT", "gercek_ft.json", "🕯️ Uzun Fitil"
ghf.MJ, ghf.LEV, ghf.MAXG, ghf.STOP_MAX, ghf.ZARAR_SINIR = 1.0, 10, 4, 0.09, -3.0   # 10x tasfiye ~%9,5 → borsa stopu en çok %9
ghf.DURDUR = True                                                       # U15.0: 🕯️ gerçekte yeni işlem yok (Sadık "çevir")
_sy = importlib.util.spec_from_file_location("gercek_sy", os.path.join(os.path.dirname(os.path.abspath(__file__)), "gercek.py"))
ghs = importlib.util.module_from_spec(_sy); _sy.loader.exec_module(ghs)   # U15.0: 📉 Sahte Yükseliş Short gerçek ikizi
ghs.BOT, ghs.DOSYA_AD, ghs.BOT_AD = "SY", "gercek_sy.json", "📉 Sahte Yükseliş Short"
ghs.MJ, ghs.LEV, ghs.MAXG, ghs.STOP_MAX, ghs.ZARAR_SINIR, ghs.TP_YUZDE = 1.0, 10, 4, 0.06, -3.0, None   # 10x tasfiye ~%9,5 > stop %6
_ld = importlib.util.spec_from_file_location("gercek_ld", os.path.join(os.path.dirname(os.path.abspath(__file__)), "gercek.py"))
gld = importlib.util.module_from_spec(_ld); _ld.loader.exec_module(gld)   # U16.0: 💥 Likidasyon Devam Short gerçek ikizi
gld.BOT, gld.DOSYA_AD, gld.BOT_AD = "LD", "gercek_ld.json", "💥 Likidasyon Devam Short"
gld.MJ, gld.LEV, gld.MAXG, gld.STOP_MAX, gld.ZARAR_SINIR, gld.TP_YUZDE = 1.0, 10, 3, 0.04, -3.0, 0.04   # U16.1: borsada %4 limit TP
_pp = importlib.util.spec_from_file_location("gercek_pp", os.path.join(os.path.dirname(os.path.abspath(__file__)), "gercek.py"))
gpp = importlib.util.module_from_spec(_pp); _pp.loader.exec_module(gpp)   # U17.0: 🚀📉 Pompa Short gerçek ikizi
gpp.BOT, gpp.DOSYA_AD, gpp.BOT_AD = "PP", "gercek_pp.json", "TEREKEME-1"
_gpp_log = gpp.log
def _gpp_log_tg(m):                                                     # U19.1: gerçek açılış/kapanış/uyarı → Telegram
    _gpp_log(m)
    if any(k in m for k in ("GERÇEK SHORT", "GERÇEK KAPANDI", "⚠️", "DURDU", "durdu")): tg(m[:400])
gpp.log = _gpp_log_tg
gpp.MJ, gpp.LEV, gpp.MAXG, gpp.STOP_MAX, gpp.ZARAR_SINIR, gpp.TP_YUZDE = 2.0, 3, 5, 0.20, -3.0, None
gpp.DURDUR = True   # U19.9 (01.01 14:25, Sadık "hepsi ters gidiyor… yeter ki kaybetme, kontrol sende"): YENİ gerçek işlem açılmaz (bot + elle). Açıklar stop/merdivenle yönetilir. Geri açmak: False
_sc = importlib.util.spec_from_file_location("gercek_sc", os.path.join(os.path.dirname(os.path.abspath(__file__)), "gercek.py"))
gsc = importlib.util.module_from_spec(_sc); _sc.loader.exec_module(gsc)   # U20.0: ⚡ TEREKEME-2 scalp gerçek ikizi
gsc.BOT, gsc.DOSYA_AD, gsc.BOT_AD = "SC", "gercek_sc.json", "TEREKEME-1 ⚡ Scalp"
_gsc_log = gsc.log
def _gsc_log_tg(m):
    _gsc_log(m)
    if any(k in m for k in ("GERÇEK LONG", "GERÇEK KAPANDI", "⚠️", "🚨")): tg("⚡ SCALP\n" + m[:400])
gsc.log = _gsc_log_tg
gsc.MJ, gsc.LEV, gsc.MAXG, gsc.STOP_MAX, gsc.ZARAR_SINIR, gsc.TP_YUZDE, gsc.TP_KADEME = 2.0, 5, 6, 0.05, -1e9, None, None   # U20.0: Sadık "kural koyma, bütün bakiyeyi kullansın" → zarar sınırı yok
gsc.DURDUR = False
gpp.TP_KADEME = [(0.35, 1.0)]   # U18.5: borsada TP %35 ·  # U18.3: borsada TP yok, merdiven stop takip eder. Eski: [(0.30, 1.0)]   # U17.9: tek TP %30 (lab: 15dk +30,9 / 4sa +23,1 / 400g +23,3 — %20: +13,2/+12,8/+23,5)                              # borsada iki limit TP
gld.DURDUR = True                                                       # U16.2: Sadık "gerçeği kapat" — yeni gerçek işlem yok
ghs.DURDUR = True                                                       # U15.3: Sadık "gerçek botu durdur" — yeni işlem yok, açıklar kapanana kadar yönetilir
ghf.TP_YUZDE = 0.04                                                     # U14.1 (14.12, Sadık onayı): borsada +%4 reduce-only limit TP
ghl.DURDUR = True                                                       # U14.0: 🎲 gerçekte yeni işlem yok
ghz.BOT, ghz.DOSYA_AD, ghz.BOT_AD = "HZ", "gercek_hz.json", "⚡ Hızlı Dip"
ghz.MJ, ghz.LEV, ghz.MAXG, ghz.STOP_MAX = 3.0, 5, 3, 0.05; ghz.DURDUR = True   # U11.1: lab −66 $ → durduruldu
                # kağıtla aynı 3 $ × 5x; stop ≤%4 (tasfiye ~%19)

V = "U20.4 (02.01)"
ESKI_KAPALI = True                                                       # U19.6: sadece TEREKEME-1 (🚀📉 PP + gpp) çalışır
BG = "https://api.bitget.com/api/v2/mix/market/"
KASA0, MJ, LEV, MAXA = 100.0, 3.0, 5, 10
YON_MAX = 5                                                             # U1.2: aynı yönde en çok 5 (3 ayda +123 → +148 $, en büyük düşüş 35 → 28 $)
GUN2, SL, TP_ADIM, MAX_SAAT, BEKLE = 0.10, 0.15, 0.02, 6, 1800
GERI, GERI_SAAT = 0.05, 8                                              # U2.0: %5 geri çekilmede limit, 8 saat geçerli
EVREN, MIN_HAC = 40, 3e6
TAKER, MAKER, KAYMA = 0.0006, 0.0002, 0.0005
ESKI = {"BTC", "ETH", "XRP", "ADA", "DOGE", "TRX", "LTC", "BCH", "BNB", "XLM", "ETC", "DOT", "LINK", "SHIB", "AVAX", "XMR", "UNI", "ATOM",
        "FIL", "NEAR", "SOL", "HBAR", "AAVE", "QNT", "ALGO", "VET", "ICP", "EOS", "XTZ", "THETA", "MKR", "AXS", "SAND", "MANA"}
KLASOR = os.getenv("DATA_DIR") or ("/data" if os.path.isdir("/data") else ".")
DOSYA = os.path.join(KLASOR, "uclu2.json")
KIL = threading.RLock()
S = {"v": 1, "nakit": KASA0, "acik": {}, "bek": {}, "gecmis": [], "log": [], "t0": int(time.time()), "son_kapanis": {}, "bar": 0}
SEN = {"nakit": KASA0, "acik": {}, "bek": {}, "gecmis": [], "log": [], "t0": int(time.time()), "son_kapanis": {}}   # U3.0: 🧪 Sadık'ın stratejisi
BNF = {"nakit": KASA0, "acik": {}, "bek": {}, "gecmis": [], "log": [], "t0": int(time.time()), "son_kapanis": {}}   # U4.0: 🇯🇵 BNF
UCLU_DUR = True                                                         # U4.3: Üçlü Onay yeni işlem açmıyor (açıklar kurala göre kapanır)
PS = {"nakit": KASA0, "acik": {}, "bek": {}, "gecmis": [], "log": [], "t0": int(time.time()), "son_kapanis": {}}   # U5.0: 🎈 Pompa Sonu
PS_POMP, PS_KIR, PS_ADIM, PS_SAAT, PS_BEKLE, PS_UZAK, PS_GEN = 0.60, 16, 0.05, 48, 86400, 0.35, 0.50   # 3 günde %60+ pompa · 4 sa dip kırılımı · TP adımı %5 · 48 sa · coin başına 24 sa bekleme
DL = {"nakit": KASA0, "acik": {}, "bek": {}, "gecmis": [], "log": [], "t0": int(time.time()), "son_kapanis": {}}   # U9.0: 🟢 Dipten Long
FT = {"nakit": KASA0, "acik": {}, "bek": {}, "gecmis": [], "log": [], "t0": int(time.time()), "son_kapanis": {}}   # U14.0: 🕯️ Uzun Fitil
FT_FITIL, FT_HAC, FT_TP, FT_SAAT, FT_MAX = 0.03, 3.0, 0.04, 6, 4
SY = {"nakit": KASA0, "acik": {}, "bek": {}, "gecmis": [], "log": [], "t0": int(time.time()), "son_kapanis": {}}   # U15.0: 📉 Sahte Yükseliş Short
SY_FIY, SY_SL, SY_DK, SY_MAX, SY_BEKLE = 0.02, 0.06, 60, 4, 3600
SY_HEDEF, SY_KILIT, SY_IZ, SY_IZ_SAAT = 0.041, 0.03, 0.02, 6
LD = {"nakit": KASA0, "acik": {}, "bek": {}, "gecmis": [], "log": [], "t0": int(time.time()), "son_kapanis": {}}   # U16.0: 💥
SC = {"nakit": KASA0, "acik": {}, "bek": {}, "gecmis": [], "log": [], "t0": int(time.time()), "son_kapanis": {}}   # U20.0 ⚡ scalp
PP = {"nakit": KASA0, "acik": {}, "bek": {}, "gecmis": [], "log": [], "t0": int(time.time()), "son_kapanis": {}}   # U17.0 🚀📉
PP_ESIK, PP_HAC, PP_SL, PP_TP1, PP_TP2, PP_GUN, PP_MAX = 0.30, 1e6, 0.20, 9.0, 0.35, 3, 3   # U18.5: TP %35   # U18.3: TP yok (merdiven)   # U17.9: tek TP %30 (TP1 kapalı)
LD_FIY, LD_OI, LD_SL, LD_DK, LD_MAX, LD_HEDEF, LD_KILIT, LD_IZ, LD_IZ_SAAT = 0.02, 0.02, 0.04, 60, 3, 0.04, 0.01, 0.03, 6       # U15.1: %4,1 (≈+0,40 $) → stop %3 kâra, dipten %2 iz, 6 sa
HL_AKTIF = False                                                        # U14.0: 🎲 yeni işlem açmaz
HL = {"nakit": KASA0, "acik": {}, "bek": {}, "gecmis": [], "log": [], "t0": int(time.time()), "son_kapanis": {}}   # U12.0: 🎲 Sürekli Long
HL_MAX, HL_SL, HL_TP, HL_SAAT = 4, 0.05, 0.05, 168
HL_LIM, HL_LIM_SN = 0.01, 1800                                        # U12.1: limit %1 aşağıda, 30 dk
HZ = {"nakit": KASA0, "acik": {}, "bek": {}, "gecmis": [], "log": [], "t0": int(time.time()), "son_kapanis": {}}   # U10.0: ⚡ Hızlı Dip (kağıt)
HZ_DUS, HZ_HAC, HZ_SL, HZ_TP, HZ_SAAT, HZ_MAX, HZ_BEKLE = 0.05, 2.0, 0.04, 0.015, 1, 10, 900   # U10.1: 5 dk mum
DL_HAC = 5.0                                                            # U9.2: kapitülasyon hacmi (24 sa ort. katı)
DL_DUS, DL_SL, DL_TP, DL_SAAT, DL_MAX, DL_BEKLE = 0.15, 0.05, 0.02, 6, 4, 7200   # 24 sa'te %25+ düşmüş · stop %5 · TP %2 merdiven · 6 sa · en çok 4 · coin başı 2 sa bekleme
ESKI_BOTLAR = False; PS_AKTIF = False; DL_AKTIF = False   # U13.0: sadece gerçek (🎲) çalışır                                       # U9.1: Pompa Sonu geri
                                                    # U9.0: Sadık 04.12 — eski botların hepsi kaldırıldı (Üçlü, Senin, BNF, Pompa, Zayıf)
ZS = {"nakit": KASA0, "acik": {}, "bek": {}, "gecmis": [], "log": [], "t0": int(time.time()), "son_kapanis": {}, "gun": ""}   # U8.0: 📉 Zayıf Short
ZS_N, ZS_SAAT, ZS_HAC = 3, 48, 3e6                                      # her gün en zayıf 3 coin (7 günlük getiri) · 48 sa tut · 24s hacim ≥ 3M
BNF_FON = 0.005                                                         # U4.4: saatlik fonlama eşiği (%) ≈ ±0,04 / 8 saat
BNF_SAP, BNF_TP, BNF_IZ = 0.20, 0.10, 0.03                                            # 25 günlük ortalamadan sapma eşiği, tek hedef
D = {"ps_izle": [], "ma": {}, "durum": {}, "fiyat": {}, "izle": [], "tarama_t": 0, "hata": "", "mum": {}, "kripto": set(), "kripto_t": 0}

def get(yol, **q):
    for i in range(3):
        try:
            r = requests.get(BG + yol, params={"productType": "USDT-FUTURES", **q}, timeout=10).json()
            if r.get("code") == "00000": return r["data"]
        except Exception: pass
        time.sleep(0.5 + i)
    return None

def log(m, H=None):
    H = S if H is None else H
    with KIL: H["log"].append([int(time.time()), m]); del H["log"][:-200]
    print(("🧪 " if H is SEN else "🇯🇵 " if H is BNF else "🎈 " if H is PS else "📉 " if H is ZS else "🟢 " if H is DL else "⚡ " if H is HZ else "🎲 " if H is HL else "🕯️ " if H is FT else "") + m, flush=True)

def kaydet():
    with KIL:
        tmp = DOSYA + ".tmp"
        with open(tmp, "w") as f: json.dump(dict(S, sen=SEN, bnf=BNF, ps=PS, zs=ZS, dl=DL, hz=HZ, hl=HL, ft=FT, sy=SY, ld=LD, pp=PP, sc=SC), f, ensure_ascii=False); f.flush(); os.fsync(f.fileno())
        os.replace(tmp, DOSYA)

def yukle():
    try:
        d = json.load(open(DOSYA))
        if d.get("v") == 1:
            BNF.update(d.pop("bnf", None) or {}); PS.update(d.pop("ps", None) or {}); ZS.update(d.pop("zs", None) or {}); DL.update(d.pop("dl", None) or {}); HZ.update(d.pop("hz", None) or {}); HL.update(d.pop("hl", None) or {}); FT.update(d.pop("ft", None) or {}); SY.update(d.pop("sy", None) or {}); LD.update(d.pop("ld", None) or {}); PP.update(d.pop("pp", None) or {}); SC.update(d.pop("sc", None) or {})
            if "sen" in d: SEN.update(d.pop("sen") or {})
            else: SEN["bek"] = json.loads(json.dumps(d.get("bek", {})))   # U3.0 ilk açılış: Üçlü'nün bekleyen limitleriyle başla (adil karşılaştırma)
            S.update(d)
    except Exception: pass

def ad(s): return s[:-4]

def mumlar(s, g, n):
    d = get("candles", symbol=s, granularity=g, limit=str(n))
    if not d: return None
    return [[int(x[0]), float(x[1]), float(x[2]), float(x[3]), float(x[4]), float(x[5]) if len(x) > 5 else 0.0] for x in sorted(d, key=lambda x: int(x[0]))]

def kapali15(s):
    m = mumlar(s, "15m", 200)
    if not m: return None
    if m[-1][0] + 900_000 > time.time() * 1000: m = m[:-1]             # oluşan mumu at
    return m

def kripto_listesi():
    if time.time() - D["kripto_t"] < 600 and D["kripto"]: return D["kripto"]          # U14.2: 1 sa → 10 dk (delist duyurusu hızlı yakalansın)
    ks = get("contracts") or []
    if ks: D["kripto"] = {x["symbol"] for x in ks if x.get("isRwa") != "YES" and x.get("symbolStatus") == "normal"
                          and str(x.get("offTime", "-1")) in ("-1", "", "None") and str(x.get("limitOpenTime", "-1")) in ("-1", "", "None")}; D["kripto_t"] = time.time()
    return D["kripto"]

# ───────────────────────── İŞLEM ─────────────────────────
def tp_fiyat(q, k): return q["giris"] * (1 + q["u"] * q.get("adim", TP_ADIM) * (k + 1))      # k=0 → TP1

def ac(s, u, c, neden, ters=0, H=None, tek=None, stop=None, adim=None, saat=None, ucret=TAKER):
    H = S if H is None else H
    g = c * (1 + u * KAYMA); st = stop if stop else g * (1 - u * SL); ad_ = adim or TP_ADIM
    with KIL:
        H["nakit"] -= MJ + MJ * LEV * ucret
        H["acik"][s] = {"u": u, "giris": g, "stop": st, "stop0": st, "tik": 0, "tik_t": 0, "tikler": [],
                        "adet": MJ * LEV / g, "t": int(time.time()), "neden": neden, "ters": ters, "tek": tek, "adim": ad_, "saat": saat or MAX_SAAT}
    log(f"{'🟢 LONG' if u == 1 else '🔴 SHORT'} {ad(s)} @ {g:.6g} · {neden} · stop {st:.6g} · " + (f"hedef {g * (1 + u * tek):.6g}" if tek else "TP yok" if ad_ >= 1 else f"TP1 {g * (1 + u * ad_):.6g}"), H)

def kapat(s, cik, neden, H=None):
    H = S if H is None else H
    with KIL:
        q = H["acik"].pop(s, None)
        if not q: return
        u = q["u"]; brut = q["adet"] * u * (cik - q["giris"]) - q["adet"] * cik * TAKER
        H["nakit"] += MJ + brut; top = brut - MJ * LEV * TAKER + q.get("yar", 0.0)        # U17.0: kısmi kapanış kârı dahil
        H["gecmis"].append({"s": ad(s), "yon": "long" if u == 1 else "short", "giris": q["giris"], "cik": cik, "t": q["t"], "tk": int(time.time()),
                            "pnl": round(top, 3), "neden": neden, "tik": q["tik"]})
        del H["gecmis"][:-500]; H["son_kapanis"][s] = time.time()
    log(f"{'💰' if top > 0 else '🔻'} {ad(s)} kapandı · {neden} · {top:+.3f} $", H); kaydet()

def yonet(H=None, ters_ac=True, kontrol=False, sinir=True):                         # her 4 sn · U3.0: hesap + kural seçenekleri
    H = S if H is None else H
    if H is S and UCLU_DUR:
        ters_ac = False
        if H["bek"]:
            with KIL: n = len(H["bek"]); H["bek"].clear()
            log(f"⏸ Üçlü Onay durduruldu — {n} bekleyen limit iptal, açık işlemler kurala göre kapanacak", H); kaydet()
    if H is SEN:                                                        # U6.0: eski kuralın %5 limitlerini temizle
        for k in [k for k, b in H["bek"].items() if not b.get("sessiz")]: H["bek"].pop(k, None)
    for s, b in list(H["bek"].items()):                                 # U2.0: bekleyen geri çekilme limitleri
        c = D["fiyat"].get(s)
        if time.time() > b["son"]:
            with KIL: H["bek"].pop(s, None)
            if b.get("stopemri") or b.get("sessiz"): continue                              # U5.1: pompa sonu stop emri her taramada yenilenir — sessiz
            log(f"⌛ {ad(s)} limit {b['p']:.6g} — {GERI_SAAT} saatte dolmadı, iptal", H); continue
        if not c or s in H["acik"]: continue
        if (b["u"] * (c - b["p"]) < 0) if b.get("stopemri") else (b["u"] * (c - b["p"]) > 0): continue   # U5.1: stop emri kırılınca dolar
        if kontrol and s not in D["durum"]: continue                    # U3.0: bu coin henüz taranmadı (yeniden başlama) — tarama bekle
        with KIL: H["bek"].pop(s, None)
        if (sinir and (len(H["acik"]) >= MAXA or sum(1 for q in H["acik"].values() if q["u"] == b["u"]) >= YON_MAX)) or H["nakit"] < MJ * 1.1:
            log(f"✖️ {ad(s)} limit doldu ama sınır dolu — girilmedi", H); continue
        if kontrol and D["durum"].get(s) != (b["u"], b["u"], b["u"]):     # U3.0 🧪: son kontrol — üçü hâlâ aynı yönde mi?
            dd = D["durum"].get(s); ok = lambda v: "▲" if v == 1 else "▼" if v == -1 else "–"
            log(f"🚫 {ad(s)} limit doldu ama son kontrol tutmadı (2G {ok(dd[0]) if dd else '?'} · 1S {ok(dd[1]) if dd else '?'} · 15D {ok(dd[2]) if dd else '?'}) — girilmedi", H); continue
        if b.get("stopemri"):
            ac(s, b["u"], c, b["neden"] + f" · dip {b['p']:.6g} kırıldığı an girdi", H=H, stop=b["tepe"] * 1.01, adim=PS_ADIM, saat=PS_SAAT); continue
        if b.get("maker"):
            ac(s, b["u"], b["p"] / (1 + b["u"] * KAYMA), b["neden"], H=H, ucret=MAKER); continue
        ac(s, b["u"], b["p"] / (1 + b["u"] * KAYMA), b["neden"] + f" · %{GERI * 100:g} geri çekilmede limit" + (" · son kontrol ✓" if kontrol else ""), H=H)
    for s, q in list(H["acik"].items()):
        c = D["fiyat"].get(s)
        if not c: continue
        u = q["u"]; k = q["tik"]
        if u * (c - q["stop"]) <= 0:
            asil = u * (q["stop"] - q["giris"]) < 0                     # kâr kilidi değil, asıl stop
            kapat(s, q["stop"] * (1 - u * KAYMA * 2), (f"🔒 kâr kilidi (TP{k} sonrası)" if not asil else "⛔ stop"), H)
            if ters_ac and asil and not q.get("ters") and len(H["acik"]) < MAXA and sum(1 for x in H["acik"].values() if x["u"] == -u) < YON_MAX and H["nakit"] >= MJ * 1.1:
                ac(s, -u, c, f"↩️ ters — {'long' if u == 1 else 'short'} stop oldu, trend döndü", ters=1, H=H)   # U2.1
            continue
        if time.time() - q["t"] > q.get("saat", MAX_SAAT) * 3600: kapat(s, c * (1 - u * 0.0003), f"⌛ süre ({q.get('saat', MAX_SAAT)} saat)", H); continue
        if q.get("tek"):                                                # U4.0 BNF: tek hedef, merdiven yok
            hd = q["giris"] * (1 + u * q["tek"])                        # U4.2: hedefte kapatma yok → iz süren stop (en iyi fiyattan %3 geride)
            q["ex"] = c if "ex" not in q else (max(q["ex"], c) if u == 1 else min(q["ex"], c))
            if u * (q["ex"] - hd) >= 0:
                yeni = q["giris"] * (1 + u * (q["tek"] - BNF_IZ)); iz = q["ex"] * (1 - u * BNF_IZ)
                yeni = max(yeni, iz) if u == 1 else min(yeni, iz)
                if u * (yeni - q["stop"]) > 0:
                    if not q["tik"]:
                        q["tik"] = 1; q["tik_t"] = int(time.time()); q["tikler"].append([int(time.time()), hd, "🎯 %10"])
                        log(f"🎯 {ad(s)} hedef %{q['tek'] * 100:g} ✓ · kapatmadı, iz süren stop %{BNF_IZ * 100:g} geride", H)
                    q["stop"] = yeni; kaydet()
            continue
        if u * (c - tp_fiyat(q, k)) >= 0:
            with KIL:
                while u * (c - tp_fiyat(q, k)) >= 0:
                    q["tikler"].append([int(time.time()), tp_fiyat(q, k), f"TP{k + 1}"]); k += 1
                del q["tikler"][:-15]
                if k >= 2 and u * (tp_fiyat(q, k - 2) - q["stop"]) > 0: q["stop"] = tp_fiyat(q, k - 2)
                elif k >= 1 and q.get("be"):
                    kil = q["giris"] * (1 + u * ((q["kn"] / (q["adet"] * q["giris"]) + 0.0025) if q.get("kn") else 0.002))   # U10.2: kn = net kilit $
                    if u * (kil - q["stop"]) > 0: q["stop"] = kil   # U9.0: TP1'de stop başa baş
                q["tik"] = k; q["tik_t"] = int(time.time())
            log(f"▲ {ad(s)} TP{k} ✓ · " + (f"stop → {q['stop']:.6g} · kilitli {q['adet'] * u * (q['stop'] - q['giris']):+.3f} $" if k >= 2 or q.get("be") else "stop yerinde"), H); kaydet()

# ───────────────────────── TARAMA (her 15 dk kapanışı) ─────────────────────────
def son_fon(s):                                                         # U4.4: son açıklanan fonlama, saat başına % (aralık 1/4/8 sa olabilir)
    r = get("history-fund-rate", symbol=s, pageSize=3, pageNo=1)
    try:
        a = sorted((int(x["fundingTime"]), float(x["fundingRate"])) for x in r)
        sa = (a[-1][0] - a[-2][0]) / 3600_000 if len(a) >= 2 and a[-1][0] > a[-2][0] else 8
        return a[-1][1] / sa * 100
    except Exception: return None

def bnf_ma(s):                                                         # U4.0: 25 günlük ortalama (150 × 4 saatlik kapanış), saatte bir yenilenir
    x = D["ma"].get(s)
    if x and time.time() - x[0] < 3600: return x[1]
    m = mumlar(s, "4H", 150); ma = None
    if m and len(m) >= 120: ma = sum(k[4] for k in m) / len(m)
    D["ma"][s] = (time.time(), ma); return ma

def tara(tk):
    kr = kripto_listesi()
    ad_ = [x for x in tk if x["symbol"] in kr and ad(x["symbol"]) not in ESKI and float(x.get("usdtVolume") or 0) >= MIN_HAC]
    ad_.sort(key=lambda x: -abs(float(x.get("change24h") or 0))); ad_ = ad_[:EVREN]
    hac = {x["symbol"]: float(x.get("usdtVolume") or 0) for x in ad_}
    ss = [x["symbol"] for x in ad_]
    with ThreadPoolExecutor(8) as ex: MM = dict(zip(ss, ex.map(kapali15, ss))); list(ex.map(bnf_ma, ss)); M1 = dict(zip(ss, ex.map(lambda x: mumlar(x, "1H", 73), ss)))   # U5.0: 3 günlük tepe/dip   # U4.0: BNF ortalamaları paralel
    izle = []; bz = []; D["ps_izle"] = []; dlz = []
    chg = {x["symbol"]: float(x.get("change24h") or 0) for x in tk}
    for s in ss:
        m = MM.get(s)
        if not m or len(m) < 194: continue
        C = [x[4] for x in m]; O = [x[1] for x in m]
        g2 = C[-1] / C[-193] - 1                                        # 2 gün (192 × 15 dk)
        s1 = 1 if (C[-1] > O[-4] and C[-1] > C[-5]) else -1 if (C[-1] < O[-4] and C[-1] < C[-5]) else 0     # son 1 saat
        d15 = 1 if C[-1] > O[-1] else -1 if C[-1] < O[-1] else 0        # son 15 dk mumu
        t2 = 1 if g2 >= GUN2 else -1 if g2 <= -GUN2 else 0
        D["durum"][s] = (t2, s1, d15)                                   # U3.0: son kontrol için
        if t2: izle.append({"s": ad(s), "c": C[-1], "g2": round(g2 * 100, 1), "s1": s1, "d15": d15, "tam": t2 == s1 == d15, "hac": round(hac.get(s, 0) / 1e6, 1),
                            "spark": C[-96::4]})
        y4 = [1 if x[4] > x[1] else -1 if x[4] < x[1] else 0 for x in m[-4:]]   # U6.0 🧪 Senin: son 4 mum hepsi yeşil → SHORT, hepsi kırmızı → LONG
        u4 = -1 if all(v == 1 for v in y4) else 1 if all(v == -1 for v in y4) else 0
        if ESKI_BOTLAR and u4 and s not in SEN["acik"] and time.time() - SEN["son_kapanis"].get(s, 0) >= BEKLE:
            with KIL: SEN["bek"][s] = {"u": u4, "p": C[-1], "t": int(time.time()), "son": int(time.time()) + 15 * 60, "c0": C[-1], "sessiz": 1, "maker": 1,
                                       "neden": f"son 4 mum {'yeşil' if u4 == -1 else 'kırmızı'} → {'SHORT' if u4 == -1 else 'LONG'} (limit {C[-1]:.6g})"}
        for H in (() if UCLU_DUR else (S,)):                           # U4.3: Üçlü Onay durduruldu · U6.0: Senin artık kendi kuralıyla
            if t2 and t2 == s1 == d15 and s not in H["acik"] and s not in H["bek"] and time.time() - H["son_kapanis"].get(s, 0) >= BEKLE:
                p = C[-1] * (1 - t2 * GERI)                             # U2.0: hemen girme — %5 geri çekilmeyi bekle
                with KIL: H["bek"][s] = {"u": t2, "p": p, "t": int(time.time()), "son": int(time.time()) + GERI_SAAT * 3600, "c0": C[-1],
                                         "neden": f"2 gün {g2 * 100:+.0f}% · 1s ✓ · 15dk ✓"}
                log(f"⏳ {ad(s)} {'LONG' if t2 == 1 else 'SHORT'} sinyali @ {C[-1]:.6g} → limit {p:.6g} (%{GERI * 100:g} geri çekilme bekleniyor, {GERI_SAAT} saat)", H)
        L_ = [x[3] for x in m]; H_ = [x[2] for x in m]                  # U9.0 🟢 Dipten Long: 24 sa'te %25+ düşmüş, son 1 saatte 24 sa dibi, ilk dönüş mumu → LONG
        d24 = C[-1] / C[-97] - 1; yenidip = min(L_[-4:]) <= min(L_[-99:-4]); don = C[-1] > O[-1] and C[-1] > H_[-2]
        V_ = [x[5] for x in m[-96:]]; hacx = max(V_[-4:]) / (sum(V_) / len(V_)) if sum(V_) > 0 else 0   # U9.2: kapitülasyon hacmi
        if d24 <= -0.15: dlz.append({"s": ad(s), "c": C[-1], "d24": round(d24 * 100, 1), "dip": yenidip, "don": don, "hx": round(hacx, 1), "uygun": d24 <= -DL_DUS and yenidip and hacx >= DL_HAC, "spark": C[-96::4]})
        if DL_AKTIF and d24 <= -DL_DUS and yenidip and don and hacx >= DL_HAC and s not in DL["acik"] and s not in PS["acik"] and s not in PS["bek"] and time.time() - DL["son_kapanis"].get(s, 0) >= DL_BEKLE:
            if len(DL["acik"]) < DL_MAX and DL["nakit"] >= MJ * 1.1:
                ac(s, 1, D["fiyat"].get(s) or C[-1], f"24 sa'te {d24 * 100:+.0f}% · hacim {hacx:.1f}x · yeni dip sonrası ilk dönüş mumu", H=DL, stop=(D["fiyat"].get(s) or C[-1]) * (1 - DL_SL), adim=DL_TP, saat=DL_SAAT)
                DL["acik"][s]["be"] = 1
            else: log(f"✖️ {ad(s)} dip sinyali ama en çok {DL_MAX} işlem dolu", DL)
        if False and d24 <= -HZ_DUS and yenidip and don and hacx >= HZ_HAC and s not in HZ["acik"] and time.time() - HZ["son_kapanis"].get(s, 0) >= HZ_BEKLE:   # U10.0 ⚡ Hızlı Dip (kağıt)
            if len(HZ["acik"]) < HZ_MAX and HZ["nakit"] >= MJ * 1.1:
                c_ = D["fiyat"].get(s) or C[-1]
                ac(s, 1, c_, f"24 sa'te {d24 * 100:+.0f}% · hacim {hacx:.1f}x · dönüş mumu", H=HZ, stop=c_ * (1 - HZ_SL), adim=HZ_TP, saat=HZ_SAAT); HZ["acik"][s]["be"] = 1
        m1 = M1.get(s)                                                  # U5.0 🎈 Pompa Sonu: 3 günde %60+ pompa, sonra 4 saatlik dip kırılınca SHORT
        if (ESKI_BOTLAR or PS_AKTIF) and m1 and len(m1) >= 60:
            tepe = max(max(x[2] for x in m1), max(x[2] for x in m[-4:])); taban = min(x[3] for x in m1[:-1])
            ll = min(x[3] for x in m[-PS_KIR:]); pomp = tepe / taban - 1       # U5.1: son 4 saatin dibi (kapanan mum dahil)
            gen = D.get("genislik")                                         # U5.2: piyasa çok coşkuluysa (altcoinlerin yarısından fazlası 7 gün ort. üstünde) short yok
            uygun = pomp >= PS_POMP and C[-1] > ll and ll > taban * (1 + PS_POMP / 3) and tepe / ll - 1 <= PS_UZAK and (gen is None or gen <= PS_GEN)
            if pomp >= PS_POMP: D["ps_izle"].append({"s": ad(s), "c": C[-1], "pomp": round(pomp * 100), "uzak": round((tepe / C[-1] - 1) * 100, 1), "ll": ll,
                                                     "kir": round((C[-1] / ll - 1) * 100, 1), "uygun": uygun, "spark": C[-96::4]})
            if uygun and s not in PS["acik"] and s not in DL["acik"] and time.time() - PS["son_kapanis"].get(s, 0) >= PS_BEKLE:   # U5.1: dibe STOP emri — kırıldığı an girer
                yeni = s not in PS["bek"]
                with KIL: PS["bek"][s] = {"u": -1, "p": ll, "t": int(time.time()), "son": int(time.time()) + 16 * 60, "c0": C[-1], "stopemri": 1, "tepe": tepe,
                                          "neden": f"3 günde %{pomp * 100:.0f} pompa · tepe {tepe:.6g}"}
                if yeni: log(f"🎯 {ad(s)} pompa sonu emri: 4 sa dibi {ll:.6g} kırılırsa SHORT (şu an %{(C[-1] / ll - 1) * 100:.1f} yukarıda)", PS)
        ma = bnf_ma(s)                                                  # U4.0 🇯🇵 BNF: 25 günlük ortalamadan sapma
        if ESKI_BOTLAR and ma:
            sp, spo = C[-1] / ma - 1, C[-2] / ma - 1
            bz.append({"s": ad(s), "c": C[-1], "sp": round(sp * 100, 1), "spark": C[-96::4]})
            u = 1 if sp <= -BNF_SAP < spo else -1 if sp >= BNF_SAP > spo else 0
            fr = son_fon(s) if u else None                              # U4.4: kalabalık filtresi (saatlik fonlama %)
            if u and fr is not None and ((u == -1 and fr < -BNF_FON) or (u == 1 and fr > BNF_FON)):
                log(f"👥 {ad(s)} BNF {'SHORT' if u == -1 else 'LONG'} sinyali ({sp * 100:+.0f}%) ama herkes zaten {'short' if u == -1 else 'long'}'ta (fonlama {fr * 8:+.3f}%/8sa) — girilmedi", BNF); u = 0
            if u and s not in BNF["acik"] and time.time() - BNF["son_kapanis"].get(s, 0) >= BEKLE:
                if len(BNF["acik"]) < MAXA and sum(1 for x in BNF["acik"].values() if x["u"] == u) < YON_MAX and BNF["nakit"] >= MJ * 1.1:
                    ac(s, u, C[-1], f"25 gün ort. {sp * 100:+.0f}% {'altında → toparlanma' if u == 1 else 'üstünde → geri dönüş'}", H=BNF, tek=BNF_TP)
                else: log(f"✖️ {ad(s)} BNF sinyali ({sp * 100:+.0f}%) ama sınır dolu", BNF)
        if s in S["acik"] or s in SEN["acik"] or s in BNF["acik"] or s in PS["acik"] or s in ZS["acik"] or s in DL["acik"] or s in HZ["acik"] or s in HL["acik"] or t2: D["mum"][s] = {"t": time.time(), "m": m[-40:]}
    izle.sort(key=lambda x: (not x["tam"], -abs(x["g2"])))
    bz.sort(key=lambda x: -abs(x["sp"])); D["bnf_izle"] = bz[:25]
    dlz.sort(key=lambda x: x["d24"]); D["dl_izle"] = dlz[:15]
    D["izle"] = izle[:15]; D["tarama_t"] = int(time.time()); kaydet()

def grafik_guncelle():
    ist = [s for s in set(S["acik"]) | set(SEN["acik"]) | set(BNF["acik"]) | set(PS["acik"]) | set(ZS["acik"]) | set(DL["acik"]) | set(HZ["acik"]) | set(HL["acik"]) if time.time() - D["mum"].get(s, {}).get("t", 0) > 50]
    if ist:
        with ThreadPoolExecutor(8) as ex:
            for s, m in zip(ist, ex.map(lambda s: mumlar(s, "15m", 40), ist)):
                if m: D["mum"][s] = {"t": time.time(), "m": m}
    for s in list(D["mum"]):
        if s not in S["acik"] and s not in SEN["acik"] and s not in BNF["acik"] and s not in PS["acik"] and s not in ZS["acik"] and s not in DL["acik"] and s not in HZ["acik"] and time.time() - D["mum"][s]["t"] > 1800: D["mum"].pop(s, None)

def dongu():
    yukle(); log(f"🎯 Üçlü Onay {V} başladı · kağıt"); son_g = 0
    while True:
        try:
            tk = get("tickers")
            if tk:
                D["fiyat"] = {x["symbol"]: float(x["lastPr"]) for x in tk if x.get("lastPr")}
                if not ESKI_KAPALI:                                         # U19.6: eski kağıt botlar kapalı (Railway RAM/maliyet) — sadece fiyat
                    yonet(DL, ters_ac=False); yonet(PS, ters_ac=False); yonet(HZ, ters_ac=False); yonet(HL, ters_ac=False)                # U9.0 Dipten Long · U9.1 + Pompa Sonu
                    b = int((time.time() - 6) // 900)
                    if b != S.get("bar"):
                        S["bar"] = b
                        try: tara(tk)
                        except Exception as e: D["hata"] = "tarama: " + str(e)[:100]; traceback.print_exc()
                    if time.time() - son_g >= 60: son_g = time.time(); grafik_guncelle()
            D["hata"] = "" if tk else "Bitget'e ulaşılamadı"
        except Exception as e: D["hata"] = str(e)[:120]; traceback.print_exc()
        time.sleep(4)

def hesap_veri(H):
    P = []; acik_pnl = 0
    for s, q in H["acik"].items():
        c = D["fiyat"].get(s) or q["giris"]; u = q["u"]
        p = q["adet"] * u * (c - q["giris"]) - q["adet"] * c * TAKER - MJ * LEV * TAKER; acik_pnl += p + MJ * LEV * TAKER
        P.append({"s": ad(s), "yon": "long" if u == 1 else "short", "giris": q["giris"], "c": c, "stop": q["stop"], "stop0": q["stop0"],
                  "tp": [q["giris"] * (1 + u * q["tek"])] if q.get("tek") else [] if q.get("adim", 0) >= 1 else [tp_fiyat(q, k) for k in range(max(5, q["tik"] + 2))], "tek": bool(q.get("tek")), "tik": q["tik"], "tik_t": q["tik_t"], "t": q["t"], "neden": q["neden"],
                  "pnl": round(p, 3), "roe": round(p / MJ * 100, 1), "kilit": round(q["adet"] * u * (q["stop"] - q["giris"]), 3),
                  "mum": D["mum"].get(s, {}).get("m", []), "tikler": q.get("tikler", [])})
    P.sort(key=lambda p: -p["pnl"])
    G = H["gecmis"]; n = len(G); kaz = sum(1 for g in G if g["pnl"] > 0)
    art = sum(g["pnl"] for g in G if g["pnl"] > 0); eks = -sum(g["pnl"] for g in G if g["pnl"] < 0)
    gun = time.strftime("%Y-%m-%d", time.gmtime(time.time() + 3600))
    bugun = sum(g["pnl"] for g in G if time.strftime("%Y-%m-%d", time.gmtime(g["tk"] + 3600)) == gun)
    return {"oz": round(H["nakit"] + MJ * len(H["acik"]) + acik_pnl, 2), "n": n, "kaz": kaz, "pf": round(art / eks, 2) if eks else None,
            "bugun": round(bugun, 2), "acik_n": len(P), "P": P,
            "bek": sorted([{"s": ad(s), "yon": "long" if b["u"] == 1 else "short", "p": b["p"], "c0": b["c0"], "c": D["fiyat"].get(s), "son": b["son"], "t": b["t"],
                            "kalan": round(abs((D["fiyat"].get(s) or b["c0"]) / b["p"] - 1) * 100, 2)} for s, b in H["bek"].items()], key=lambda x: x["kalan"]),
            "son": G[-30:][::-1], "log": H["log"][-30:][::-1], "t0": H["t0"]}

def veri():
    with KIL:
        return dict(hesap_veri(S), v=V, kasa0=KASA0, maxa=MAXA, izle=D["izle"], tarama_t=D["tarama_t"], hata=D["hata"], sen=hesap_veri(SEN), bnf=hesap_veri(BNF), dl=hesap_veri(DL), hz=hesap_veri(HZ), hz_izle=D.get("hz_izle", []), hz_t=D.get("hz_t"), hz_kural={"dus": HZ_DUS * 100, "hac": HZ_HAC, "sl": HZ_SL * 100, "tp": HZ_TP * 100, "saat": HZ_SAAT, "max": HZ_MAX}, gercek_ps=gps.veri(), gercek_hz=ghz.veri(), gercek_ft=ghf.veri(), ft=hesap_veri(FT), gercek_pp=gpp.veri(), pp=hesap_veri(PP), gercek_sc=gsc.veri(), sc=hesap_veri(SC), pp_izle=PP.get("izle") or {}, pp_aday=PP.get("aday") or {}, radar=RADAR, yor=YOR, tg=TG_DURUM, gercek_ld=gld.veri(), ld=hesap_veri(LD), gercek_sy=ghs.veri(), sy=hesap_veri(SY), sy_kural={"fiy": SY_FIY * 100, "sl": SY_SL * 100, "dk": SY_DK, "max": SY_MAX}, ft_kural={"fitil": FT_FITIL * 100, "hac": FT_HAC, "tp": FT_TP * 100, "saat": FT_SAAT, "max": FT_MAX}, gercek_hl=ghl.veri(), hl=hesap_veri(HL), hl_bek=D.get("hl_bek_g", []), hl_kural={"lim": HL_LIM * 100, "max": HL_MAX, "sl": HL_SL * 100, "tp": HL_TP * 100, "saat": HL_SAAT}, dl_izle=D.get("dl_izle", []), dl_kural={"hac": DL_HAC, "dus": DL_DUS * 100, "sl": DL_SL * 100, "tp": DL_TP * 100, "saat": DL_SAAT, "max": DL_MAX}, ps=hesap_veri(PS), zs=hesap_veri(ZS), zs_liste=ZS.get("liste", []), zs_gun=ZS.get("gun", ""), gercek=gercek.veri(), ps_izle=sorted(D.get("ps_izle", []), key=lambda x: -x["pomp"])[:15], ps_kural={"gen": PS_GEN * 100, "genislik": D.get("genislik"), "uzak": PS_UZAK * 100, "pomp": PS_POMP * 100, "kir": PS_KIR / 4, "adim": PS_ADIM * 100, "saat": PS_SAAT}, bnf_izle=D.get("bnf_izle", []), bnf_kural={"sap": BNF_SAP * 100, "tp": BNF_TP * 100, "iz": BNF_IZ * 100},
                    dur=UCLU_DUR, kural={"geri": GERI * 100, "geri_saat": GERI_SAAT, "yon": YON_MAX, "g2": GUN2 * 100, "sl": SL * 100, "tp": TP_ADIM * 100, "saat": MAX_SAAT, "mj": MJ, "lev": LEV, "maxa": MAXA})

SAYFA = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "panel.html"), encoding="utf-8").read()

class Panel(BaseHTTPRequestHandler):
    def _izin(self):
        sif = os.getenv("PANEL_SIFRE", "")
        if not sif: return True
        a = self.headers.get("Authorization", "")
        try:
            if a.startswith("Basic ") and hmac.compare_digest(base64.b64decode(a[6:]).decode().split(":", 1)[1], sif): return True
        except Exception: pass
        self.send_response(401); self.send_header("WWW-Authenticate", 'Basic realm="panel"'); self.end_headers(); return False

    def do_POST(self):                                                  # U7.0: ✋ gerçek işlemi kapat (ISLEM_SIFRE)
        if not self._izin(): return
        try:
            n = int(self.headers.get("Content-Length") or 0); j = json.loads(self.rfile.read(min(n, 2000)) or b"{}")
            yol_ = self.path.split("?")[0].rstrip("/")
            if yol_ not in ("/api/kapat", "/api/ac"): raise ValueError("yok")
            ok, m = gercek.sifre_dogru(j.get("sifre"))
            s_ = str(j.get("s", ""))[:20]
            sm = s_.upper() + "USDT"
            if ok and yol_ == "/api/ac":                                # U17.6: 📉 manuel SHORT (Pompa Short kurallarıyla)
                tk_ = {x["symbol"]: x for x in (get("tickers") or [])}
                if sm not in tk_ or sm not in kripto_listesi(): ok, m = False, f"{s_} bulunamadı"
                elif sm in PP["acik"] or sm in gpp.G["islem"]: ok, m = False, f"{s_} zaten açık"
                elif len(PP["acik"]) >= PP_MAX + PP_ELLE or len(gpp.G["islem"]) >= gpp.MAXG: ok, m = False, f"Boş yer yok (bot {PP_MAX} + elle {PP_ELLE} = en çok {PP_MAX + PP_ELLE}) — önce birini kapat"   # U17.8: elle 1 fazladan
                elif (gpp.X.get("bakiye") or 0) - gpp.MJ * len(gpp.G["islem"]) < gpp.MJ * 1.15: ok, m = False, f"Bakiye yetersiz ({gpp.X.get('bakiye') or 0:.2f} $) — açık işlemlerin teminatı düşülünce {gpp.MJ} $ kalmıyor"
                elif gpp.G.get("dur"): ok, m = False, "Bot durdurulmuş (zarar sınırı)"
                else:
                    p_ = float(tk_[sm]["lastPr"]); g_ = p_ * (1 - KAYMA)
                    ac(sm, -1, p_, f"✋📉 MANUEL short (panelden) · stop %20 · 🪜 merdiven (%15'te kilit, her %5'te basamak) · en çok 3 gün", H=PP, stop=g_ * (1 + PP_SL), adim=9, saat=PP_GUN * 24)
                    PP["son_kapanis"][sm] = time.time(); kaydet()
                    ok, m = True, f"✅ {s_} SHORT açıldı @ {p_:g} — gerçek işlem birkaç saniye içinde borsada açılır (stop {g_*(1+PP_SL):.6g})"
            elif ok: ok, m = (gsc if sm in gsc.G["islem"] else gpp if sm in gpp.G["islem"] else gld if sm in gld.G["islem"] else ghs if sm in ghs.G["islem"] else ghf if sm in ghf.G["islem"] else ghl if sm in ghl.G["islem"] else ghz if sm in ghz.G["islem"] else gps if sm in gps.G["islem"] else gercek).kapat(s_)
        except Exception as e: ok, m = False, "Hata: " + str(e)[:80]
        b = json.dumps({"ok": ok, "m": m}, ensure_ascii=False).encode()
        self.send_response(200); self.send_header("Content-Type", "application/json; charset=utf-8"); self.end_headers(); self.wfile.write(b)

    def do_GET(self):
        if not self._izin(): return
        yol = self.path.split("?")[0].rstrip("/")
        if yol == "/api": b, t = json.dumps(veri(), ensure_ascii=False).encode(), "application/json; charset=utf-8"
        elif yol == "/api/poz_gecmis":                                  # U15.2: salt okunur — Bitget pozisyon geçmişi (kapanış/likidasyon teşhisi)
            try:
                sm = (self.path.split("s=")[1].split("&")[0].upper() + "USDT") if "s=" in self.path else None
                q_ = {"productType": "USDT-FUTURES", "limit": "20"}
                if sm: q_["symbol"] = sm
                r_ = ghs.ex().private_mix_get_v2_mix_position_history_position(q_)
                b = json.dumps((r_.get("data") or {}).get("list") or [], ensure_ascii=False).encode()
            except Exception as e: b = json.dumps({"hata": str(e)[:200]}).encode()
            t = "application/json; charset=utf-8"
        else: b, t = SAYFA.encode(), "text/html; charset=utf-8"
        self.send_response(200); self.send_header("Content-Type", t); self.send_header("Cache-Control", "no-store"); self.end_headers(); self.wfile.write(b)

    def log_message(self, *a): pass

def zayif_dongu():                                                      # U8.0 📉: her gün UTC 00:00'dan sonra son 7 günün en zayıf 3 coinini SHORT'la
    while True:
        try:
            gun = time.strftime("%Y-%m-%d", time.gmtime())
            if ZS.get("gun") != gun and time.gmtime().tm_hour == 0 and time.gmtime().tm_min < 30:
                tk = get("tickers") or []; kr = kripto_listesi()
                ss = [x["symbol"] for x in tk if x["symbol"] in kr and ad(x["symbol"]) not in ESKI and float(x.get("usdtVolume") or 0) >= ZS_HAC]
                def r7(s):
                    m = mumlar(s, "1D", 9)
                    if not m or len(m) < 9: return None
                    return (s, m[-2][4] / m[-9][4] - 1, m[-1][4])
                with ThreadPoolExecutor(6) as ex: R = sorted([x for x in ex.map(r7, ss) if x], key=lambda x: x[1])
                ZS["gun"] = gun; ZS["liste"] = [[ad(s), round(g * 100, 1)] for s, g, c in R[:10]]
                for s, g, c in R[:ZS_N]:
                    if s in ZS["acik"]: log(f"↻ {ad(s)} zaten açık (7 günde {g * 100:+.0f}%)", ZS); continue
                    if ZS["nakit"] < MJ * 1.1: log(f"✖️ {ad(s)} nakit yetmedi", ZS); continue
                    ac(s, -1, D["fiyat"].get(s) or c, f"son 7 günün en zayıflarından ({g * 100:+.0f}%) · 48 sa tut", H=ZS, adim=9.0, saat=ZS_SAAT)
                kaydet()
        except Exception as e: print("zayıf hata", e, flush=True); traceback.print_exc()
        time.sleep(60)

def hl_dongu():                                                         # U12.0 🎲 · U12.1: limit emirle, %1 geri çekilmede gir
    import random
    bek = D.setdefault("hl_bek", {})
    while True:
        if not HL_AKTIF: bek.clear(); D["hl_bek_g"] = []; time.sleep(10); continue   # U14.0
        try:
            tk = get("tickers") or []; fy = {x["symbol"]: float(x["lastPr"]) for x in tk if x.get("lastPr")}
            for s, b in list(bek.items()):                              # bekleyen limit emirler
                c_ = fy.get(s)
                if c_ and c_ <= b["lim"] and len(HL["acik"]) < HL_MAX and s not in HL["acik"]:
                    del bek[s]
                    ac(s, 1, min(c_, b["lim"]), f"🎯 limit {b['lim']:g} doldu (%{HL_LIM*100:g} geri çekilme)", H=HL, stop=min(c_, b["lim"]) * (1 + KAYMA) * (1 - HL_SL), adim=HL_TP, saat=HL_SAAT)
                    HL["acik"][s]["be"] = 1; HL["acik"][s]["kn"] = 0.15        # kağıt 15 $ → gerçek 10 $'da net +0,10 kilit fiyatı
                elif time.time() - b["t"] > HL_LIM_SN: del bek[s]; log(f"⌛ {ad(s)} limit emir dolmadı, iptal", HL)
            if len(HL["acik"]) + len(bek) < HL_MAX and HL["nakit"] >= MJ * 1.1:
                kr = kripto_listesi()
                dolu = set(HL["acik"]) | set(bek) | set(PS["acik"]) | set(PS["bek"]) | set(DL["acik"]) | set(HZ["acik"]) | set(gps.G["islem"])
                ad_ = [x for x in tk if x["symbol"] in kr and ad(x["symbol"]) not in ESKI and float(x.get("usdtVolume") or 0) >= MIN_HAC
                       and x["symbol"] not in dolu and time.time() - HL["son_kapanis"].get(x["symbol"], 0) >= 3600]
                ad_.sort(key=lambda x: -float(x.get("usdtVolume") or 0)); ad_ = ad_[:100]
                if ad_:
                    x = random.choice(ad_); s = x["symbol"]; lim = float(x["lastPr"]) * (1 - HL_LIM)
                    bek[s] = {"lim": lim, "t": time.time()}; log(f"🎯 {ad(s)} limit LONG emri {lim:g} (şu an %{HL_LIM*100:g} yukarıda, 30 dk geçerli)", HL)
            D["hl_bek_g"] = [{"s": ad(s), "lim": b["lim"], "c": fy.get(s), "kalan": int(HL_LIM_SN - (time.time() - b["t"]))} for s, b in bek.items()]
        except Exception as e: print("hl hata", e, flush=True); traceback.print_exc()
        time.sleep(10)

def ft_dongu():                                                         # U14.0 🕯️: uzun alt fitil → LONG, sabit TP %4, 6 sa
    son5 = 0
    while True:
        try:
            tk = get("tickers") or []; fy = {x["symbol"]: float(x["lastPr"]) for x in tk if x.get("lastPr")}
            for s, q in list(FT["acik"].items()):                       # yönet (her 5 sn)
                c = fy.get(s)
                if not c: continue
                if c <= q["stop"]: kapat(s, c * (1 - KAYMA), "⛔ stop", H=FT)
                elif c >= q["giris"] * (1 + FT_TP): kapat(s, c, f"🎯 TP %{FT_TP*100:g}", H=FT)
                elif time.time() - q["t"] > FT_SAAT * 3600: kapat(s, c * (1 - KAYMA), "⌛ 6 sa doldu", H=FT)
            b5 = int((time.time() - 8) // 300)
            if b5 != son5 and len(FT["acik"]) < FT_MAX:
                son5 = b5; kr = kripto_listesi()
                dolu = set(FT["acik"]) | set(ghl.G["islem"]) | set(gps.G["islem"]) | set(gercek.G["islem"])
                ss = [x for x in tk if x["symbol"] in kr and ad(x["symbol"]) not in ESKI and float(x.get("usdtVolume") or 0) >= MIN_HAC and x["symbol"] not in dolu]
                ss.sort(key=lambda x: -float(x.get("usdtVolume") or 0))
                for x in ss[:150]:
                    s = x["symbol"]
                    if len(FT["acik"]) >= FT_MAX: break
                    if time.time() - FT["son_kapanis"].get(s, 0) < 300: continue
                    m = mumlar(s, "5m", 300)
                    if not m or len(m) < 250: continue
                    if m[-1][0] + 300_000 > time.time() * 1000: m = m[:-1]
                    _, o, hh, l, c, v = m[-1]; ort = sum(r[5] for r in m[-288:]) / len(m[-288:])
                    if c > 0 and hh > l and ort > 0 and (min(o, c) - l) / c >= FT_FITIL and (c - l) >= 0.66 * (hh - l) and v >= FT_HAC * ort:
                        fyat = fy.get(s) or c; g_ = fyat * (1 + KAYMA)
                        st = max(min(l * 0.998, g_ * 0.99), g_ * 0.90)
                        ac(s, 1, fyat, f"🕯️ alt fitil %{(min(o, c) - l) / c * 100:.1f} · hacim {v / ort:.1f}x · TP %4", H=FT, stop=st, adim=9, saat=FT_SAAT)
        except Exception as e: print("ft hata", e, flush=True); traceback.print_exc()
        time.sleep(5)

SY_OI = {}
def sy_dongu():                                                         # U15.0 📉: fiyat ≥+%2 (15 dk) ama OI düşmüş → SHORT, stop %6, 60 dk
    son_dk = 0
    while True:
        try:
            tk = get("tickers") or []; fy = {x["symbol"]: float(x["lastPr"]) for x in tk if x.get("lastPr")}
            for s, q in list(SY["acik"].items()):                       # yönet (her 5 sn)
                c = fy.get(s)
                if not c: continue
                q["en"] = min(q.get("en", q["giris"]), c)                   # U15.1: hedef + iz
                if not q.get("iz") and q["en"] <= q["giris"] * (1 - SY_HEDEF):
                    q["iz"] = 1; q["tik"] = 1; log(f"🎯 {ad(s)} net ≈+0,40 $ hedefe ulaştı → stop kâra (≈+0,30 $), iz başladı", SY)
                if q.get("iz"): q["stop"] = min(q["stop"], q["giris"] * (1 - SY_KILIT), q["en"] * (1 + SY_IZ))
                if c >= q["stop"]: kapat(s, c * (1 + KAYMA), f"🔒 iz stop (dip −%{(1 - q['en'] / q['giris']) * 100:.1f})" if q.get("iz") else "⛔ stop", H=SY)
                elif time.time() - q["t"] > (SY_IZ_SAAT * 3600 if q.get("iz") else SY_DK * 60): kapat(s, c * (1 + KAYMA), "⌛ 6 sa" if q.get("iz") else f"⌛ {SY_DK} dk", H=SY)
            for s, q in list(LD["acik"].items()):                       # U16.0 💥 yönet
                c = fy.get(s)
                if not c: continue
                if c <= q["giris"] * (1 - LD_HEDEF): kapat(s, q["giris"] * (1 - LD_HEDEF), "🎯 TP %4", H=LD)      # U16.1: sabit TP %4
                elif c >= q["stop"]: kapat(s, c * (1 + KAYMA), "⛔ stop", H=LD)
                elif time.time() - q["t"] > LD_DK * 60: kapat(s, c * (1 + KAYMA), f"⌛ {LD_DK} dk", H=LD)
            dk = int(time.time() // 60)
            if dk != son_dk and tk:
                son_dk = dk; now = time.time(); kr = kripto_listesi()
                dolu = set(SY["acik"]) | set(LD["acik"]) | set(gld.G["islem"]) | set(ghs.G["islem"]) | set(FT["acik"]) | set(ghf.G["islem"]) | set(ghl.G["islem"]) | set(gps.G["islem"]) | set(gercek.G["islem"])
                for x in tk:
                    s = x["symbol"]
                    if s not in kr or ad(s) in ESKI or float(x.get("usdtVolume") or 0) < MIN_HAC: continue
                    try: p = float(x["lastPr"]); oi = float(x.get("holdingAmount") or 0)
                    except Exception: continue
                    if p <= 0 or oi <= 0: continue
                    L = [z for z in SY_OI.get(s, []) if z[0] > now - 20 * 60] + [(now, p, oi)]; SY_OI[s] = L
                    eski = [z for z in L if now - 17 * 60 <= z[0] <= now - 14 * 60]
                    if not eski or s in dolu: continue
                    _, p0, oi0 = eski[0]; dp = p / p0 - 1; doi = oi / oi0 - 1
                    if dp <= -LD_FIY and doi <= -LD_OI and len(LD["acik"]) < LD_MAX and now - LD["son_kapanis"].get(s, 0) >= SY_BEKLE:   # U16.0 💥
                        g_ = p * (1 - KAYMA)
                        ac(s, -1, p, f"💥 likidasyon devam: 15 dk fiyat %{dp*100:.1f}, OI %{doi*100:.1f} · stop %4 · TP %4", H=LD, stop=g_ * (1 + LD_SL), adim=9, saat=1)
                        LD["son_kapanis"][s] = now; dolu.add(s); continue
                    if dp >= SY_FIY and doi < 0 and len(SY["acik"]) < SY_MAX and now - SY["son_kapanis"].get(s, 0) >= SY_BEKLE:
                        g_ = p * (1 - KAYMA)
                        ac(s, -1, p, f"📉 sahte yükseliş: 15 dk fiyat +%{dp*100:.1f}, OI %{doi*100:+.1f} · stop %6 · 60 dk", H=SY, stop=g_ * (1 + SY_SL), adim=9, saat=1)
                        SY["son_kapanis"][s] = now; dolu.add(s)
        except Exception as e: print("sy hata", e, flush=True); traceback.print_exc()
        time.sleep(5)

RADAR = {"t": 0, "liste": []}
def radar_dongu():                                                      # U17.5 📡 en çok yükselenler + zirveden düşüş
    while True:
        try:
            tk = get("tickers") or []; kr = kripto_listesi(); L = []
            for x in tk:
                s = x["symbol"]
                try: v = float(x.get("usdtVolume") or 0); p = float(x["lastPr"]); ch = float(x.get("change24h") or 0)
                except Exception: continue
                if s not in kr or ad(s) in ESKI or v < PP_HAC or p <= 0: continue
                L.append((s, p, v))
            out = []
            for s, p, v in L:
                k = get("candles", symbol=s, granularity="4H", limit="19") or []
                time.sleep(0.12)
                if len(k) < 7: continue
                c = [float(m[4]) for m in k]; h = [float(m[2]) for m in k]
                def deg(n): return (p / c[-1 - n] - 1) if len(c) > n else None
                tepe = max(h[-18:] + [p])
                out.append({"s": ad(s), "p": p, "v": round(v / 1e6, 1), "g1": deg(6), "g2": deg(12), "g3": deg(18), "tepe": tepe, "dd": 1 - p / tepe})
            RADAR["liste"] = out; RADAR["t"] = time.time()
        except Exception as e: print("radar hata", e, flush=True)
        time.sleep(1200)

def _env1(*ad_): 
    for a in ad_:
        v = os.getenv(a)
        if v: return a, v
    return None, None
TG_TOK_AD, TG_TOK = _env1("TELE_TOKEN", "TELEGRAM_TOKEN", "TELEGRAM_BOT_TOKEN", "TG_TOKEN", "BOT_TOKEN", "TELEGRAM_API_TOKEN")   # U19.1 📲
TG_CHAT_AD, TG_CHAT = _env1("MY_CHAT_ID", "TELEGRAM_CHAT_ID", "TG_CHAT_ID", "CHAT_ID", "TELEGRAM_CHAT", "TELEGRAM_ID")
TG_DURUM = {"ok": bool(TG_TOK and TG_CHAT), "tok": TG_TOK_AD, "chat": TG_CHAT_AD, "son_hata": "", "gonderilen": 0}
def tg(m):                                                              # U19.1 📲 Telegram bildirimi (hata olursa sessiz geçer)
    if not TG_DURUM["ok"]: return
    def _g():
        try:
            r = requests.post(f"https://api.telegram.org/bot{TG_TOK}/sendMessage", json={"chat_id": TG_CHAT, "text": "TEREKEME-1\n" + m}, timeout=10)
            if r.status_code == 200: TG_DURUM["gonderilen"] += 1; TG_DURUM["son_hata"] = ""
            else: TG_DURUM["son_hata"] = f"{r.status_code} {r.text[:120]}"
        except Exception as e: TG_DURUM["son_hata"] = str(e)[:120]
    threading.Thread(target=_g, daemon=True).start()
YOR_ONCE = {}
BASKI_DOSYA = os.path.join(KLASOR, "baski.json")                          # U19.8 🩸 satış baskısı gözlem kaydı (işlem açmaz)
try: BASKI = json.load(open(BASKI_DOSYA))
except Exception: BASKI = {"kayit": [], "son": {}}
OIH = {}
def baski_olc(s, p):                                                    # U19.8: son 100 işlemde satış payı + OI değişimi (≈1 sa)
    sat = oi1 = None
    try:
        f_ = get("fills", symbol=s, limit="100") or []
        b_ = sum(float(x["size"]) * float(x["price"]) for x in f_ if x.get("side") == "buy"); s_ = sum(float(x["size"]) * float(x["price"]) for x in f_ if x.get("side") == "sell")
        if b_ + s_ > 0: sat = s_ / (b_ + s_)
    except Exception: pass
    try:
        o_ = get("open-interest", symbol=s); oi = float(o_["openInterestList"][0]["size"]) if o_ else None
        if oi:
            h_ = OIH.setdefault(s, []); h_.append((time.time(), oi)); OIH[s] = h_ = [z for z in h_ if time.time() - z[0] < 7200]
            eski = [z for z in h_ if time.time() - z[0] >= 3000]
            if eski: oi1 = oi / eski[-1][1] - 1
    except Exception: pass
    return sat, oi1
YOR = {"liste": [], "t": 0}                                              # U18.9 🔔 yorulma radarı (elle giriş için)
def yor_dongu():
    while True:
        try:
            tk = get("tickers") or []; kr = kripto_listesi(); out = []
            for x in tk:
                s = x["symbol"]
                try: v = float(x.get("usdtVolume") or 0); p = float(x["lastPr"]); ch = float(x.get("change24h") or 0)
                except Exception: continue
                if ch < 0.25 or s not in kr or ad(s) in ESKI or v < PP_HAC or p <= 0: continue
                m = mumlar(s, "1H", 200); time.sleep(0.12)
                if not m or len(m) < 60: continue
                if m[-1][0] + 3_600_000 > time.time() * 1000: m = m[:-1]
                c_ = [q[4] for q in m]; R_ = rsi_w(c_); E9 = ema_l(c_, 9)
                rmax = max(R_[-6:]); teyit = rmax >= PP_RSI and c_[-1] < E9[-1]
                hazir = teyit and p < E9[-1] * 1.01                         # U19.7: fiyat yeniden EMA9 üstüne kaçtıysa YORULDU sayma (TRIA dersi)
                geri = teyit and not hazir
                k4 = mumlar(s, "4H", 60); time.sleep(0.12)
                y4 = None
                if k4 and len(k4) > 25:
                    c4 = [q[4] for q in k4]; y4 = "↑" if p > ema_l(c4, 20)[-1] else "↓"
                sat, oi1 = baski_olc(s, p); time.sleep(0.12)
                tepe24 = max(q[2] for q in m[-24:]); dd24 = 1 - p / tepe24
                if time.time() - BASKI["son"].get(ad(s), 0) >= 3600:          # U19.8: coin başına saatte bir kayıt (sonra: puan yüksekken gerçekten düştü mü?)
                    BASKI["son"][ad(s)] = time.time()
                    BASKI["kayit"].append({"s": ad(s), "t": int(time.time()), "p": p, "ch": round(ch, 3), "rmax": round(rmax, 1), "sat": None if sat is None else round(sat, 3),
                                           "oi1": None if oi1 is None else round(oi1, 4), "dd": round(dd24, 3), "hz": int(hazir)})
                    BASKI["kayit"] = BASKI["kayit"][-5000:]
                    try: json.dump(BASKI, open(BASKI_DOSYA, "w"))
                    except Exception: pass
                out.append({"s": ad(s), "p": p, "ch": ch, "sat": sat, "oi1": oi1, "dd": dd24, "v": round(v / 1e6, 1), "rmax": round(rmax, 1), "rsi": round(R_[-1], 1),
                            "esik": E9[-1], "kap": c_[-1], "hazir": int(hazir), "geri": int(geri), "uz": p / E9[-1] - 1, "y4": y4,
                            "acik": ad(s) in [ad(z) for z in PP["acik"]]})
            for z in out:                                                   # U19.1: yeni yorulan coin → Telegram
                if z["hazir"] and not YOR_ONCE.get(z["s"]) and not z["acik"]:
                    tg(f"🔔 {z['s']} YORULDU\n24 sa +%{z['ch']*100:.0f} · RSI zirvesi {z['rmax']:.0f} · 1 sa EMA9 altında kapandı\nfiyat {z['p']:.6g} · 4 sa yön {z['y4'] or '?'}\nPanelden 📉 açabilirsin")
                YOR_ONCE[z["s"]] = z["hazir"]
            out.sort(key=lambda z: (-z["hazir"], -(z["rmax"] >= PP_RSI), z["uz"]))
            YOR["liste"] = out; YOR["t"] = time.time()
        except Exception as e: print("yor hata", e, flush=True)
        time.sleep(300)

PP_ELLE = 2                                                                 # U19.0: elle en çok 2 fazladan
PP_YORULMA = True    # U18.7: yorulma teyidine geri dönüldü · U18.5: False = kağıt kuralı (hemen gir); True = yorulma teyidi
PP_BEK, PP_RSI, PP_STOP_BEK = 48, 80, 12   # U18.1: stop sonrası aynı coine 12 sa sonra yeniden aday olabilir
#                                                 # U18.0: aday en çok 48 sa izlenir; 1 sa RSI eşiği
def rsi_w(c, n=14):                                                     # U18.0: Wilder RSI (borsa ile aynı yöntem)
    if len(c) < n + 1: return [50.0] * len(c)
    g = [max(c[i] - c[i-1], 0) for i in range(1, len(c))]; l = [max(c[i-1] - c[i], 0) for i in range(1, len(c))]
    ag, al = sum(g[:n]) / n, sum(l[:n]) / n; o = [50.0] * (n + 1)
    for i in range(n, len(g)):
        ag = (ag * (n - 1) + g[i]) / n; al = (al * (n - 1) + l[i]) / n
        o.append(100 - 100 / (1 + ag / al) if al else 100.0)
    o[n] = 100 - 100 / (1 + (sum(g[:n]) / n) / (sum(l[:n]) / n)) if sum(l[:n]) else 100.0
    return o
def ema_l(c, n):
    a = 2 / (n + 1); o = [c[0]]
    for x in c[1:]: o.append(a * x + (1 - a) * o[-1])
    return o

def pp_dongu():                                                          # U17.0 🚀📉 Pompa Short (kağıt; gerçek gpp aynalar)
    son5 = 0
    while True:
        try:
            tk = get("tickers") or []; fy = {x["symbol"]: float(x["lastPr"]) for x in tk if x.get("lastPr")}
            for s, q in list(PP["acik"].items()):
                c = fy.get(s)
                if not c: continue
                g = q["giris"]
                if s not in gpp.G["islem"] and f"{s}:{q['t']}" in gpp.G.get("kullanilan", {}) and time.time() - q["t"] > 60 and not any(h.get("s") == ad(s) and h.get("t", 0) >= q["t"] - 5 for h in (gpp.G.get("gecmis") or [])):   # U19.5: gerçek açılamadıysa kağıdı da kapat (yer tutmasın, "zaten açık" demesin)
                    kapat(s, c * (1 + KAYMA), "✖️ gerçekte açılamadı (iptal)", H=PP); PP["son_kapanis"].pop(s, None); kaydet(); continue
                if s not in gpp.G["islem"] and any(h.get("s") == ad(s) and h.get("t", 0) >= q["t"] - 5 for h in (gpp.G.get("gecmis") or [])):   # U17.7: gerçek kapandıysa (TP/stop/elle) kağıt da kapanır, yer boşalır
                    kapat(s, c * (1 + KAYMA), "💵 gerçekte kapandı (eşitlendi)", H=PP)
                    if not q.get("kilit") and c > g: PP["son_kapanis"][s] = time.time() - PP_GUN * 86400 + PP_STOP_BEK * 3600; kaydet()   # U18.1: stoptan sonra 12 sa
                    continue
                dd_ = 1 - c / g                                             # U18.3 🪜 MERDİVEN: %15'te stop −%10, sonra her %5 düşüşte stop %5 aşağı (TP yok)
                if dd_ >= 0.15:
                    kl_ = 0.10 + int((dd_ - 0.15) / 0.05 + 1e-9) * 0.05; ns_ = g * (1 - kl_)
                    if ns_ < q["stop"] * 0.9999:
                        with KIL: q["stop"] = ns_; q["kilit"] = 1
                        log(f"🪜 {ad(s)} %{dd_*100:.0f} kârda: stop {ns_:.6g}'e (giriş −%{kl_*100:.0f}) · garanti ≈ +{6*(kl_-0.0015):.2f} $", PP); kaydet()
                if c >= q["stop"]:
                    if not q.get("kilit") and not q.get("tik"):                 # U17.4: stop → 3 gün izle
                        PP.setdefault("izle", {})[s] = {"t": time.time(), "tepe": c, "giris": g, "uyari": 0}
                    kapat(s, c * (1 + KAYMA), "🔒 kâr kilidi" if q.get("kilit") and not q.get("tik") else "🔒 kalan yarı girişte" if q.get("tik") else "⛔ stop %20", H=PP)
                    if not q.get("kilit") and not q.get("tik"): PP["son_kapanis"][s] = time.time() - PP_GUN * 86400 + PP_STOP_BEK * 3600; kaydet()   # U18.1: stoptan sonra 12 sa
                elif c <= g * (1 - PP_TP2): kapat(s, g * (1 - PP_TP2), f"🎯 TP %{PP_TP2*100:.0f}", H=PP)
                elif not q.get("tik") and c <= g * (1 - PP_TP1):
                    with KIL:
                        yar = q["adet"] / 2 * g * PP_TP1 - q["adet"] / 2 * c * TAKER
                        q["yar"] = q.get("yar", 0.0) + yar; q["adet"] /= 2; q["tik"] = 1; q["stop"] = g * 1.005
                    log(f"🎯 {ad(s)} TP1 %20: yarısı kapandı (+{yar:.2f} $), stop girişe, hedef TP2 %35", PP); kaydet()
                elif time.time() - q["t"] > PP_GUN * 86400: kapat(s, c * (1 + KAYMA), f"⌛ {PP_GUN} gün", H=PP)
            for s, z in list((PP.get("izle") or {}).items()):              # U17.4 👀 izleme alarmı
                c = fy.get(s)
                if time.time() - z["t"] > 3 * 86400: PP["izle"].pop(s, None); continue
                if not c: continue
                z["tepe"] = max(z["tepe"], c); z["fiyat"] = c
                if not z["uyari"] and c <= z["tepe"] * 0.85:
                    z["uyari"] = 1; z["ut"] = time.time()
                    log(f"👀 ALARM: {ad(s)} tepe yapmış olabilir — stop sonrası zirve {z['tepe']:.6g}, şimdi {c:.6g} (−%{(1-c/z['tepe'])*100:.0f}). Bot girmez, karar senin.", PP); kaydet()
            b5 = int(time.time() // 300)
            if b5 != son5 and tk:
                son5 = b5; kr = kripto_listesi(); now = time.time()
                dolu = set(PP["acik"]) | set(gpp.G["islem"]) | set(gld.G["islem"]) | set(ghs.G["islem"]) | set(ghf.G["islem"])
                for x in sorted(tk, key=lambda x: -float(x.get("change24h") or 0)):
                    s = x["symbol"]
                    try: ch = float(x.get("change24h") or 0); p = float(x["lastPr"]); v = float(x.get("usdtVolume") or 0)
                    except Exception: continue
                    if ch < PP_ESIK: break
                    if s not in kr or ad(s) in ESKI or v < PP_HAC or p <= 0 or s in dolu: continue
                    if now - PP["son_kapanis"].get(s, 0) < PP_GUN * 86400: continue
                    if not PP_YORULMA:                                             # U18.5: kağıt kuralı — HEMEN gir
                        if len(PP["acik"]) >= PP_MAX: continue
                        g_ = p * (1 - KAYMA)
                        ac(s, -1, p, f"🚀📉 pompa: 24 sa +%{ch*100:.0f}, hacim {v/1e6:.1f}M $ · hemen giriş · stop %20 · 🪜 %15'te kilit + merdiven · TP %35 · en çok 3 gün", H=PP, stop=g_ * (1 + PP_SL), adim=9, saat=PP_GUN * 24)
                        PP["son_kapanis"][s] = now; dolu.add(s); kaydet(); continue
                    ad_ = PP.setdefault("aday", {})                                # U18.0: hemen girme → ⏳ yorulma teyidi bekle
                    if s not in ad_:
                        ad_[s] = {"t": now, "ch": ch, "v": v, "ks": 0}
                        log(f"⏳ {ad(s)} pompa: 24 sa +%{ch*100:.0f} — yorulma teyidi bekleniyor (1 sa RSI≥80 sonrası EMA9 altı kapanış, en çok {PP_BEK} sa)", PP); kaydet()
                ad_ = PP.get("aday") or {}                                         # U18.0 ⏳ adayları 1 sa mum kapanışlarında denetle
                for s, a in list(ad_.items()):
                    if now - a["t"] > PP_BEK * 3600:
                        ad_.pop(s, None); log(f"⌛ {ad(s)} {PP_BEK} sa içinde yorulma teyidi gelmedi — girilmedi", PP); kaydet(); continue
                    if s in dolu or now - PP["son_kapanis"].get(s, 0) < PP_GUN * 86400: ad_.pop(s, None); continue
                    if now - a.get("kt", 0) < 300: continue                         # U18.8: 5 dk'da bir güncelle (panel durumu)
                    a["kt"] = now
                    m = mumlar(s, "1H", 200); time.sleep(0.1)
                    if not m or len(m) < 60: continue
                    if m[-1][0] + 3_600_000 > now * 1000: m = m[:-1]                # oluşan mumu at
                    c_ = [x[4] for x in m]; R_ = rsi_w(c_); E9 = ema_l(c_, 9)
                    a["rmax"], a["rsi"], a["e9"], a["kap"] = round(max(R_[-7:-1]), 1), round(R_[-1], 1), E9[-1], c_[-1]   # U18.8 panel: yorulma durumu
                    a["fy"] = fy.get(s) or c_[-1]; a["hazir"] = int(a["rmax"] >= PP_RSI and c_[-1] < E9[-1])
                    if m[-1][0] <= a.get("ks", 0): continue                          # bu saat zaten denetlendi
                    if a["hazir"] and len(PP["acik"]) >= PP_MAX: continue            # yoruldu ama yer yok → sonraki saat tekrar bakar
                    a["ks"] = m[-1][0]
                    if max(R_[-7:-1]) >= PP_RSI and c_[-1] < E9[-1]:
                        p = fy.get(s) or c_[-1]; g_ = p * (1 - KAYMA)
                        ac(s, -1, p, f"🔔📉 yorulma teyidi: pompa +%{a['ch']*100:.0f} ({(now - a['t'])/3600:.0f} sa önce), 1 sa RSI {max(R_[-7:-1]):.0f}→EMA9 altı · stop %20 · 🪜 merdiven (%15'te kilit, her %5'te basamak) · en çok 3 gün", H=PP, stop=g_ * (1 + PP_SL), adim=9, saat=PP_GUN * 24)
                        PP["son_kapanis"][s] = now; dolu.add(s); ad_.pop(s, None); kaydet()   # U17.2: hemen kaydet
        except Exception as e: print("pp hata", e, flush=True); traceback.print_exc()
        time.sleep(10)

def hizli_dongu():                                                      # U10.1 ⚡: 5 dk mumlarla hızlı dip long (kağıt)
    son = 0
    while True:
        try:
            b = int((time.time() - 5) // 300)
            if b != son:
                son = b; tk = get("tickers") or []; kr = kripto_listesi(); hz = []
                ad_ = [x for x in tk if x["symbol"] in kr and ad(x["symbol"]) not in ESKI and float(x.get("usdtVolume") or 0) >= MIN_HAC and float(x.get("change24h") or 0) <= -HZ_DUS]
                ad_.sort(key=lambda x: float(x.get("change24h") or 0)); ss = [x["symbol"] for x in ad_[:40]]
                def m5(s):
                    m = mumlar(s, "5m", 300)
                    if m and m[-1][0] + 300_000 > time.time() * 1000: m = m[:-1]
                    return m
                with ThreadPoolExecutor(6) as ex: MM = dict(zip(ss, ex.map(m5, ss)))
                for s in ss:
                    m = MM.get(s)
                    if not m or len(m) < 292: continue
                    C = [x[4] for x in m]; L_ = [x[3] for x in m]; H_ = [x[2] for x in m]; O = [x[1] for x in m]; V_ = [x[5] for x in m[-288:]]
                    d24 = C[-1] / C[-289] - 1; yenidip = min(L_[-3:]) <= min(L_[-291:-3]); don = C[-1] > O[-1] and C[-2] > O[-2] and C[-1] > H_[-2]   # U10.3: iki yeşil mum
                    hacx = max(V_[-3:]) / (sum(V_) / len(V_)) if sum(V_) > 0 else 0
                    hz.append({"s": ad(s), "c": C[-1], "d24": round(d24 * 100, 1), "dip": yenidip, "don": don, "hx": round(hacx, 1), "uygun": d24 <= -HZ_DUS and yenidip and hacx >= HZ_HAC, "spark": C[-288::12]})
                    if d24 <= -HZ_DUS and yenidip and don and hacx >= HZ_HAC and s not in HZ["acik"] and time.time() - HZ["son_kapanis"].get(s, 0) >= HZ_BEKLE:
                        if len(HZ["acik"]) < HZ_MAX and HZ["nakit"] >= MJ * 1.1:
                            c_ = D["fiyat"].get(s) or C[-1]
                            st_ = min(max(min(L_[-6:]) * 0.995, c_ * (1 - 0.04)), c_ * (1 - 0.025))   # U10.3: dibin %0,5 altı, %2,5–4 arası
                            ac(s, 1, c_, f"24 sa'te {d24 * 100:+.0f}% · hacim {hacx:.1f}x · 5 dk 2 yeşil mum · stop dip altı %{(1 - st_ / c_) * 100:.1f}", H=HZ, stop=st_, adim=HZ_TP, saat=HZ_SAAT); HZ["acik"][s]["be"] = 1; HZ["acik"][s]["kn"] = 0.10
                        else: log(f"✖️ {ad(s)} sinyal ama en çok {HZ_MAX} işlem dolu", HZ)
                D["hz_izle"] = sorted(hz, key=lambda x: x["d24"])[:15]; D["hz_t"] = int(time.time())
        except Exception as e: print("hızlı hata", e, flush=True); traceback.print_exc()
        time.sleep(5)

SC_CH, SC_HAC, SC_K, SC_HX, SC_TP, SC_SL, SC_SAAT, SC_MAX, SC_BEK = -9.0, 5e6, 3.0, 2.0, 3.0, 2.0, 3, 6, 3600
SC_BUYUK = {"BTC", "ETH", "XRP", "ADA", "DOGE", "BNB", "SOL", "LTC", "TRX", "BCH", "LINK", "DOT", "XLM", "AVAX", "TON", "USDC"}
def _ema(x, n):
    a = 2 / (n + 1); o = [x[0]]
    for v in x[1:]: o.append(a * v + (1 - a) * o[-1])
    return o
def sc_dongu():                                                          # U20.0 ⚡ TEREKEME-2: yükselen coinde sert 5 dk düşüş mumu → LONG, TP 3×ATR, stop 2×ATR, en çok 3 sa
    son_bar = 0
    while True:
        try:
            tk = get("tickers") or []; fy = {x["symbol"]: float(x["lastPr"]) for x in tk if x.get("lastPr")}
            for s, q in list(SC["acik"].items()):
                c = fy.get(s)
                if not c: continue
                gec = gsc.G.get("gecmis") or []
                if s not in gsc.G["islem"] and any(h.get("s") == ad(s) and h.get("t", 0) >= q["t"] - 5 for h in gec):
                    kapat(s, c * (1 - KAYMA), "💵 gerçekte kapandı (eşitlendi)", H=SC); continue
                if s not in gsc.G["islem"] and f"{s}:{q['t']}" in gsc.G.get("kullanilan", {}) and time.time() - q["t"] > 60:
                    kapat(s, c, "✖️ gerçekte açılamadı (iptal)", H=SC); SC["son_kapanis"].pop(s, None); continue
                if c <= q["stop"]: kapat(s, c * (1 - KAYMA), "⛔ stop", H=SC)
                elif c >= q.get("hedef", 9e18): kapat(s, c * (1 - KAYMA), "🎯 TP", H=SC)
                elif time.time() - q["t"] > SC_SAAT * 3600: kapat(s, c * (1 - KAYMA), f"⏱️ {SC_SAAT} sa doldu", H=SC)
            b = int((time.time() - 20) // 300)
            if b != son_bar and tk:
                son_bar = b; kr = kripto_listesi(); dolu = set(gpp.G["islem"]) | set(SC["acik"])
                ad_ = [x for x in tk if x["symbol"] in kr and ad(x["symbol"]) not in SC_BUYUK and ad(x["symbol"]) not in ESKI and float(x.get("change24h") or 0) >= SC_CH and float(x.get("usdtVolume") or 0) >= SC_HAC]
                for x in ad_:
                    s = x["symbol"]
                    if s in dolu or len(SC["acik"]) >= SC_MAX or time.time() - SC["son_kapanis"].get(s, 0) < SC_BEK: continue
                    m = mumlar(s, "5m", 400); time.sleep(0.1)
                    if not m or len(m) < 320: continue
                    if m[-1][0] + 300_000 > time.time() * 1000: m = m[:-1]
                    o_ = [z[1] for z in m]; h_ = [z[2] for z in m]; l_ = [z[3] for z in m]; c_ = [z[4] for z in m]; v_ = [z[5] for z in m]
                    tr = [(h_[k] - l_[k]) / c_[k] if k == 0 else max(h_[k] - l_[k], abs(h_[k] - c_[k-1]), abs(l_[k] - c_[k-1])) / c_[k] for k in range(len(c_))]
                    A = _ema(tr, 168)[-1]; eg = _ema(c_, 288)[-1]; vm = _ema(v_, 288)[-1]
                    dus = (o_[-1] - c_[-1]) / c_[-1]
                    if A <= 0 or dus < SC_K * A or v_[-1] < SC_HX * vm or c_[-1] <= eg: continue
                    c = fy.get(s) or c_[-1]
                    if False and c < c_[-1] * (1 - A):                             # U20.3: fiyat sinyal mumunun kapanışından 1×ATR'den fazla aşağı kaçmışsa (düşen bıçak) girme — test, giriş ≈ kapanış varsayıyordu (BAN dersi)
                        SC["log"].insert(0, [int(time.time()), f"⏭️ {ad(s)} atlandı: fiyat sinyal kapanışından %{(1 - c / c_[-1]) * 100:.1f} aşağı kaçmış (düşüş sürüyor)"]); SC["log"] = SC["log"][:200]; continue
                    sl_ = min(max(SC_SL * A, 0.006), 0.04); tp_ = SC_TP * A * (sl_ / (SC_SL * A))
                    ac(s, 1, c, f"⚡ 24 sa {float(x['change24h'])*100:+.0f}% · 5 dk düşüş %{dus*100:.1f} ({dus/A:.1f}×ATR) · hacim {v_[-1]/vm:.1f}x → LONG", H=SC, stop=c * (1 - sl_), adim=9.0)
                    SC["acik"][s]["hedef"] = c * (1 + KAYMA) * (1 + tp_); dolu.add(s); kaydet()
        except Exception as e: print("scalp hata", e, flush=True); traceback.print_exc()
        time.sleep(8)

def genislik_dongu():                                                   # U5.2: piyasa genişliği — 7 günlük ortalamasının üstündeki altcoin oranı, saatte bir
    while True:
        try:
            ss = [s for s in kripto_listesi() if s.endswith("USDT") and ad(s) not in ESKI]
            def ust(s):
                m = mumlar(s, "4H", 42)
                if not m or len(m) < 34: return None
                return m[-1][4] > sum(x[4] for x in m) / len(m)
            with ThreadPoolExecutor(6) as ex: R = [x for x in ex.map(ust, ss) if x is not None]
            if len(R) >= 100: D["genislik"] = round(sum(R) / len(R), 3); D["genislik_t"] = int(time.time()); D["genislik_n"] = len(R)
        except Exception as e: print("genişlik hata", e, flush=True)
        time.sleep(3600)

if __name__ == "__main__":
    threading.Thread(target=dongu, daemon=True).start()
    if not ESKI_KAPALI:                                                 # U19.6: eski kağıt/gerçek botlar (hepsi durmuş, 0 açık) artık başlatılmaz
      threading.Thread(target=genislik_dongu, daemon=True).start()
      threading.Thread(target=hl_dongu, daemon=True).start()              # U12.0 🎲
    # threading.Thread(target=hizli_dongu, daemon=True).start()  # U13.0: ⚡ kapalı          # U10.1 ⚡        # U9.1: Pompa Sonu filtresi
      threading.Thread(target=ft_dongu, daemon=True).start()              # U14.0 🕯️
      threading.Thread(target=sy_dongu, daemon=True).start()              # U15.0 📉
      ghs.basla(SY, KLASOR)
      gld.basla(LD, KLASOR)
    threading.Thread(target=pp_dongu, daemon=True).start()              # U17.0 🚀📉
    # U20.1: eski 📡 radar kapalı
    # threading.Thread(target=radar_dongu, daemon=True).start()
    # U20.1: eski 🔔 yorulma radarı + Telegram "YORULDU" kapalı
    # threading.Thread(target=yor_dongu, daemon=True).start()
    threading.Thread(target=sc_dongu, daemon=True).start()              # U20.0 ⚡
    gsc.basla(SC, KLASOR)
    gpp.basla(PP, KLASOR)                                               # U17.0: 💵 🚀📉 Pompa Short gerçek (2 USDT × 3x, en çok 2)                                               # U16.0: 💵 💥 Likidasyon Devam Short gerçek                                               # U15.0: 💵 📉 Sahte Yükseliş Short gerçek (1 USDT × 10x, stop %6, −3 $'da durur)
    if not ESKI_KAPALI: ghf.basla(FT, KLASOR)                                               # U14.0: 💵 🕯️ Uzun Fitil gerçek (1 USDT × 10x, −3 $'da durur)
    if not ESKI_KAPALI: ghl.basla(HL, KLASOR)                                               # U12.0: 💵 🎲 Sürekli Long gerçek (1 USDT × 10x, −3 $'da durur)
    if not ESKI_KAPALI: ghz.basla(HZ, KLASOR)                                               # U11.0: 💵 ⚡ Hızlı Dip gerçek (3 USDT × 5x, en çok 3)
    if not ESKI_KAPALI: gps.basla(PS, KLASOR)                                               # U9.1: 🎈 Pompa Sonu gerçek (3 USDT × 2x)
    if not ESKI_KAPALI: gercek.basla(DL, KLASOR)                                            # U9.0: gerçek ikiz artık Dipten Long                                            # U7.0
    if ESKI_KAPALI:
        for m_ in (ghs, gld, ghf, ghl, ghz, gps, gercek):
            try: m_.yukle(KLASOR)                                       # sadece geçmişi panelde göster, döngü yok
            except Exception: pass
    ThreadingHTTPServer(("0.0.0.0", int(os.getenv("PORT", "8080"))), Panel).serve_forever()
