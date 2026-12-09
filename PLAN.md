# BitShift: Yol Haritası

(Eski adı Sürpriz Salonu. Kayıt anahtarı `surpriz-salonu-3310` ve paket adı `com.surpriz.salonu` bilerek değiştirilmedi: kayıtlar korunur, APK eski kurulumun üstüne yüklenir.)

Bu dosya, oturum özetlense ya da kesilse bile kaldığım yerden devam edebilmem için kalıcı hafızadır.
Her alt adım bitince işaretlenir.

## Kararlar (2026-12-05)
- **8 çağ:** LCD → Renkli LCD → 16-bit → 32-bit → 2.5D → Voksel → Low-poly 3D → HD 3D
- **Süreklilik kuralı ("aile benzerliği"):**
  - Sabit kalanlar: silüet ve oranlar, ana renk ve rol renkleri, imza detaylar, oyun mantığı ve vuruş alanları.
  - Gelişenler: çözünürlük, ışık, animasyon, derinlik, kamera eğimi.
  - Küçültme testi: yeni çizim 64×112 ızgaraya küçültülüp siyah-beyaza çevrildiğinde eski sprite'a benzemeli.
- **Kamera:** her çağda kademeli yatar (32-bit 0°, 2.5D ~20°, Voksel ~35°, Low-poly ~45° takip eden kamera, HD serbest).
- **Voksel çağı:** 3D modeller, mevcut piksel sprite'ların küp küp kabartılmasıyla üretilir.
- **Oynanış:** 2D mantık korunur. Tek istisna HD çağı: **Koşucu, Yılan, Uzay ve Yarış gerçek 3D oynanışa geçer.**
- **Yeni oyunlar:** 2.5D, Voksel, Low-poly ve HD çağlarının her biri kendine özgü bir yeni oyunla açılır.
- **Oyunlar (9 + çağ oyunları):** Yılan, Yarış, Zıpzıp Top, Duvar Kır, Kule, Kanat, Uzay, Çatışma (LCD), Koşucu (16-bit). Refleks, Sayı Ezberi, Renk Kapısı, Balon Avı ve Blok çıkarıldı (kullanıcı kararı). 2.5D, Voksel, Low-poly ve HD birer yeni oyun getirecek.
- **Dil:** sadece İngilizce (kullanıcı kararı). Yeni yazılar İngilizce eklenir. DEV modunda ekrandan taşan yazı konsola `OVF` olarak düşer; test: t33 (bütün menüler ve oyun tanıtımları).
- **Canlar:** her oyun 1 canla başlar, en fazla 3 (MAXL). Ekstra can oyun içi booster'la gelir: Snake kalp elması (çarpınca hayalet modu: duvardan geçer), Bounce platform üstü kalp (düşünce kurtarma zıplaması), Hopper çimde kalp (son güvenli çim sırasına döner), Racer yolda kalp, Brick Break = kapsülü (ekranı kaplayan güvenlik ağı), Space War düşen kalp, Flap boşlukta kalp, Tower 5 kusursuz üst üste, Runner çıkıntı üstü kalp, Shootout sağlık kiti.
- **Tempo:** sıfırdan HD'ye yaklaşık 5 saat oyun süresi. XP eşikleri son aşamada ölçümle ayarlanır.
- **3D çizici:** kütüphane yok, el yazımı küçük bir WebGL çizici (tek dosya, çevrimdışı çalışır).
- **Mimari:** her oyun bir nesne listesi verir (`objs()` → `{x,y,w,h,role,kind,...}`). Her çağın çizicisi bu listeyi kendi tarzında çizer.
- **Yedek:** GitHub deposu ernygen/bitshift, çalışma klasörü /home/user/bitshift. İmza anahtarları depoya girmez, kullanıcıya dosya olarak gönderildi.

## Aşamalar
- [x] 1–5: temel oyunlar, renk, 16-bit, Yolculuk (sandıklar), VHS, çağa bağlı oyunlar ve skinler
- [x] 6A: 32-bit hi-res altyapısı (top, uzay, yarış, koşucu)
- [x] **A1. Mimari:** nesne listesi arayüzü, çağ çizici tablosu, küçültme testi; Yarış 32-bit'te üstten görünüme döner, Koşucu 16-bit kimliğine bağlanır
- [x] **A2. (6B)** Kalan oyunların 32-bit çizimi
- [x] **A3. 2.5D çağı:** eğik perspektifli zemin, katmanlı derinlik, yeni oyun, çağ geçiş animasyonu
- [x] **A3.5 Journey (hikaye modu):** Random Tour ana menüden kalkar, yerine Journey gelir.
  - İlerleme puanla (XP) olur, mevcut sandık yolu korunur. Sıradaki oyunu hikaye seçer ("Next stop: Flap"), oynanan oyunun XP'si yolu ilerletir.
  - Kısa diyaloglar: ana karakter **Bit** (LCD'den kaçan piksel yaratık). Duraklar arasında 1–3 satırlık konuşmalar. Çağ atladıkça Bit'in sprite'ı da gelişir (süreklilik kuralı).
  - Turlar tablosu yerine yolculuk ilerlemesi gelir; tur rozetleri (Tourist, Marathoner, Regular) hikaye rozetlerine dönüşür.
  - Pick a game serbest oyun olarak kalır.
- [x] **A4. Voksel çağı:** WebGL çekirdeği, sprite→voksel dönüştürücü, yeni oyun
- [x] **A5. Low-poly 3D:** PS1 havası, takip eden kamera, yeni oyun
- [x] **A6. HD 3D:** yumuşak gölgeleme ve gölgeler; Koşucu, Yılan, Uzay, Yarış gerçek 3D; yeni oyun
- [x] **A7. Son yayın:** DEV=false, XP eşikleri (~5 saat), düşük donanım yedeği, gerçek cihaz testi

## Notlar (A1)
- Sahne API: `o.scene()` → `{bg, objs:[{k,x,y,s,r,c,sh,cr}], hud}`; `drawScene32` çizer. `ART32[k]` / `BG32[bg]` özel çizim, yoksa `art32` = `up4(s)` (EPX×2 + eğim ışığı + göz algılama). `cr:1` keskin büyütme (ince uzuvlu sprite'lar için).
- Sabit renk harfleri: s ten, k koyu, h saç (FIXC). Küçük kapalı delikler göz olur.
- `__t.cont()` süreklilik IoU'su; hedef ≥ 0.6. Test: t26 (sahneler + IoU), t27 (sprite sayfası), t28 (koşucu).

## Notlar (A2)
- Sahnesi olmayan oyunlar `frame32`: LCD karesi (rol 1 hariç) EPX×2 + mesafe tabanlı eğim + gölge ile büyütülür; rol 1 (yazı/arayüz) keskin kalır. Arka plan `GAMES[id].b32` (lawn, panel, night, arena, sky, city, well), parametre `o.bgs()`.
- Kanat ve Duvar Kır tam sahneye geçti (yumuşak hareket): pipe, gnd, bird, brick, paddle, dball.
- Test: t29 (10 oyun, argümanlar: oyun listesi, palet).

- Yolculuk yeniden düzenlendi (18 adım); eski kayıtlar `S.rv=2` göçüyle eşlenir. Test: t30.

## Notlar (A3)
- 2.5D (`d25`, 30000 XP): 32-bit sahne düz olarak zemine (F25.fc) ve taşlara (F25.oc) çizilir; taşlar 9 px kalınlaştırılır, gölge düşer, sonra satır satır homografiyle eğilir (uzak kenar 1/1.3). Arayüz (rol 1) düz kalır. Kare oyunlarında rol 7 (arka plan) zeminde düz kalır.
- `hx` artık `let`: begin25/pieces25/end25 çizim hedefini değiştirir.
- Yeni oyun Hopper (era d25): şeritli yol/nehir atlama, kahraman Bit (BIT sprite'ı A3.5'te hikayenin karakteri olacak). Rozetler: Tilted, Frog Legs.
- ERAS: d25 30000, vox 45000, lp 65000, hd 90000 (geçici; A7'de ayarlanır). Yolculuğa 24000 altın, 30000 çağ, 32500 Hopper, 37000 altın eklendi.
- Test: t34 (argümanlar: oyunlar, çağ, palet), t35 (Hopper dört çağda).

## Çalışma kuralları
- Her alt adım test edilmiş ve çalışır durumda biter (Playwright regresyon: t9, t14, t17, t19, t23, t25 ve yenileri).
- Her aşama sonunda: artifact yayını ve git push. APK sadece kullanıcı isterse gönderilir (kullanıcı kararı).
- Artifact slug: 2f35b422-76eb-4943-9e1a-5969ee8855f6

### A3.5 notları
- Ana menü: Journey / Pick a game / Eras / Shop / Scores / Settings. Random tour, CountSel, Final, tur bonusu ve isim girişi kaldırıldı.
- JourneyHub: Bit portresi (BIT sprite'ı 2x; 32-bit ve sonrasında up4, 2.5D'de gölge), konuşma balonu (daktilo efekti), XP çubuğu, Play / Detour / Road.
- Sıradaki durak (S.nx): sandıktan yeni çıkan oyun önce (S.jq), yoksa son oynanan (S.jl) hariç rastgele oynanabilir oyun. Detour yeniden seçer.
- Hikaye: STORY tablosu (start, çağlar, yeni oyunlar 'g:id', durak sayısı j10/j50/j100). Görülenler S.sb'de; eski oyuncular için ilk girişte sadece 'start' + son çağ gösterilir. Durak sayısı S.js.
- Scores > Journey: durak, XP, çağ, sandık, oyun sayısı. Tur rozetleri: Tourist 10, Traveler 50, Globetrotter 150 durak (anahtarlar tur4/tur8/tur10 korunur).
- Fontta kesme işareti (') eklendi. Test: t37 (hub akışı).

### A4 notları
- WebGL2 voksel çekirdeği (VX): instanced küpler + eğik perspektif kamera (vxCam). Zemin = 32-bit arka plan 64x112 karoya küçültülmüş (NEAREST + karo kenarı), uzak sis, sağ-alta yumuşak gölge.
- Kimliği olan sprite'lar (o.s, ART32'si olmayanlar) aynı düşük çözünürlüklü sprite'tan voksel modele dönüşür (piksel başına küp, ortaya doğru yükselir, gözler koyu küp); önbellekli (vxModel).
- ART32 ile çizilen parçalar (top, platform, kütük, mermi...) 32-bit gibi bir katmana çizilip 64x112'ye küçültülür ve küpe çevrilir. Sahnesiz oyunlarda LCD karesi (rol 1 hariç) doğrudan küp olur, rol 7 düz kalır.
- Yandan bakışlı oyunlar (GAMES.sv: Bounce, Flap, Tower, Runner) tahtayı dik tutar, kamera hafif yukarıdan bakar (tilt -14°); diğerleri masa gibi yatık (tilt 30°).
- Hub'da Bit voksel model olarak hafifçe döner (vxSolo, Q uniform'u ile ortografik dönüş).
- WebGL2 yoksa otomatik olarak 32-bit/2.5D yoluna düşer (isVox()).
- Yeni oyun Crate Blast (era vox, m:'swipe'): ızgarada yürü, bomba bırak, sandık kır, tüm böcekleri patlatınca seviye geçer. Güçlendiriciler: kalp (can), menzil, ekstra bomba. Kahraman Bit. Rozetler: Blockhead (Voxel çağı), Demolition (seviye 5).
- Yol: 45000 vox, 48000 Crate Blast, 55000 800 altın. Göç S.rv=3 (vox sonrası alınmış adımları geri sarar).
- Testler: t38 (voksel ekran görüntüleri), t39 (hub voksel Bit), t40 (Crate Blast oynanış), t36'ya vox eklendi.

### Ek: Tower "Apartment" skin'i
- Mağaza > Skins > Tower: Blocks (bedava) / Apartment (150 altın). S.towers / S.tower.
- Apartment'ta kat vinçten iple sarkar, dokununca yukarıdan düşer, inince kesme hesaplanır. Katlar pencereli (renkli çağlarda ışıklı), zemin katta kapı, çatı çizgisi. Test: t41, t42.

### A5 notları
- Pick a game: oyunlar çağa, aynı çağda yolculukta açılma sırasına göre sıralı (gameXp).
- Low-poly (era lp, tilt 38°, ctop 30, yan oyunlarda -18°): aynı sprite → yükseklik alanı mesh'i (lpField). Hücreler ortaya doğru yükselir, köşe yükseklikleri paylaşılır (eğimler), siluetin dış köşeleri çapraz kesilir, yüz başına sabit gölgeleme (ışık JS'de pişirilir). Modeller önbellekli (lpModel), parça katmanı / LCD karesi her kare yeniden örülür.
- Zemin: 32-bit arka plan tam çözünürlükte (LINEAR) + üçgen faset gölgelemesi; gölgeler yüksek çözünürlüklü zemine çizilir.
- Hub'da Bit low-poly model olarak döner (lpSolo).
- Ekranlar: Pastel, Dawn, Mint.
- Yeni oyun Slalom (era lp, m:'drag'): Bit kayakla iner, bayrak kapılarından geç (kombo bonusu), çamlardan kaç; kalp güçlendiricisi. Kapı kaçırmak hızı düşürür. Rozetler: Smooth Operator (çağ), Gatekeeper (30 kapı).
- Yol: 65000 lp, 68000 Slalom, 76000 1000 altın. Göç S.rv=4.
- Performans: çizim ~3 ms/kare (headless). Ağır sahnelerde GPU yükü daha fazla; A7'de düşük cihaz ayarı düşünülecek.

### A6 notları
- HD çağı (era hd, tilt 42°, ctop 32): low-poly mesh'ler yumuşak gölgelemeyle (köşe normali yükseklik alanından, Gouraud + parlama). Ekranlar: Studio, Sunny, Night.
- Gerçek 3D kamera (GAMES.d3): mantık yine 2D; tahta 3D uzaya yerleşir (HDB.flat / HDB.side), perspektif kamera oyuncuyu yumuşakça takip eder (HDCAM, hdMatrix). Racer/Space War: arkadan takip; Snake: başın üstünden eğik; Runner: yan-arka 3/4 bakış. Mesafe sisi doğan nesneleri gizler. Shader'da Q.w=2 → MV matrisi.
- Dokunma → tahta koordinatı: dragMap (eğik kamerada ters projeksiyon, 3D'de odak satırında arama). Sürükleme artık y de gönderir.
- Yeni oyun Puck Duel (era hd, m:'drag'): makineye karşı hava hokeyi; gol 100×seviye, her 3 golde rakip hızlanır, kaçan gol can götürür, gollerden sonra masada kalp çıkabilir. Rozetler: Future Proof (çağ), Hat Trick (10 gol).
- Yol: 90000 hd, 94000 Puck Duel, 105000 2000 altın.
- Test: t45 (Puck bot + dokunma eşlemesi), t36'ya hd eklendi.

### Performans düzeltmesi (Runner HD FPS)
- Parça katmanı doğrudan 64x112'ye (CPU tuvali, willReadFrequently) çiziliyor: GPU geri okuma ve büyük küçültme yok; ground'un toprak benekleri bu katmanda atlanıyor (VX.lite).
- Runner 3D'de arka plan doğrudan ekrana; zemin dokusu yüklenmiyor. Low-poly/HD zemin dokusu yarım çözünürlükte yükleniyor.
- Model önbelleği sprite dizisinin üstünde (her karede anahtar metni yok); HD köşe normalleri ve ışık köşe başına bir kez.
- Otomatik kalite: kare süresi ortalaması 21 ms'yi ~1.5 sn aşarsa 3D resim yarım çözünürlüğe iner (vxPace).

### A7 notları (final)
- Test modu kapalı: DEV yalnızca sayfa ?dev ile açılırsa (testler bunu kullanır). Gerçek kayıt surpriz-salonu-3310; test kaydı ayrı kalır.
- Tempo ~5 saat: çağ eşikleri 2000 / 6000 / 13000 / 20000 / 30000 / 43000 / 60000; yol adımları 2/3 oranında küçüldü (sıra aynı, göç gerekmez).
- Oyun başına XP çarpanı (GAMES.xpm): tipik bir el her oyunda ~300 XP etsin diye (Snake 2, Bounce 0.8, Shootout 1.2, Flap 2.5, Tower 1.5, Hopper 10, Crate Blast 0.35). Altın = XP/5.
- Zayıf cihaz: WebGL2 yoksa 32-bit yoluna düşer; yavaşsa 3D yarım çözünürlüğe iner (vxPace).
- Güçlendirici sıklıkları şimdilik aynı; gerçek cihaz testinden sonra ayarlanacak.
- Test: t49 (sürüm modu, yeni oyuncu akışı).

## Repo vitrini (2026-12-05)
- README (banner, çağ şeridi, 13 oyun görseli, demo GIF, 20 sn fragman), CHANGELOG (Keep a Changelog; v0.1.0, v0.5.0, v1.0.0 etiketleri), CONTRIBUTING, SECURITY.
- Görseller `docs/media/`; üretim betikleri git dışı `brag-output/work/` içinde (cap.js, compose.py, music.py, shots.js, mkmedia.py).
- `tools/check_repo.py` (bağlantılar, anahtar dosyası, tek dosya kuralı) ve `tools/smoke.js` (13 oyun × 8 çağ, hata/OVF yok); `.github/workflows/check.yml` her push'ta ikisini çalıştırır.
- Lisans: MIT (kullanıcı kararı).
- Repo herkese açık (kullanıcı yaptı). v1.0.0 release'i APK ile yayında (kullanıcı web'den oluşturdu).
- Pages'e hazır: `.nojekyll`, index.html'de og/twitter meta (görsel `docs/media/social.png`), README'de "Play in your browser" (ernygen.github.io/bitshift) ve "Download for Android" (releases/latest) linkleri. Issue şablonları + dependabot (actions).
- Bu oturum release, ayar, etiket ve Pages API'lerine yazamaz; bunları kullanıcı yapar.

## Düşünülen özellikler (henüz başlanmadı)

### W1. Web için 16:9 yatay düzen
Karar taslağı: sıfırdan yazılmaz. Önce çerçeve (W1a), sonra gerçek geniş ekran sadece genişlikten kazanan oyunlara (W1b). APK dikey kalır. Web, ekran oranına bakıp düzeni kendi seçer: geniş ekranda yatay, telefonda bugünkü dikey.

- **Mevcut durum:** Mantık 64×112 dikey sanal ekranda (`const W=64,H=112`). Ölçekleme tek yerde, `resize()`. Ama oyunların içinde de sabit sayılar var (koddaki 112 ve 64'ler; kale, orta çizgi, duvar gibi).
- **W1a. Yatay çerçeve (1–2 aşama):**
  - Oyun ekranı dikey kalır, 16:9'un ortasına oturur.
  - Yan paneller: solda Bit ve hikaye konuşmaları; sağda XP, can, skor ve çağ bilgisi; ayrıca klavye ve dokunmatik ipuçları.
  - Çerçeve çağla gelişir: LCD'de eski telefon gövdesi, 16-bit'te el konsolu, HD'de modern arayüz.
  - Oyun mantığına dokunulmaz.
- **W1b. Gerçek geniş ekran (oyun oyun):**
  - W ve H değişken olur (örneğin 200×112). Çizim katmanı genelleştirilir: buf/ghost/role tamponları, hc/hx hi-res katmanı, VX kamera sığdırma, yüzen yazılar.
  - Her oyuna "wide" profili eklenir. Uyarlama sırası: HD 3D oyunlar (Snake, Racer, Space War, Runner), sonra Flap, Puck (yatay masa), Slalom, Hopper.
  - Dikey doğalı oyunlar (Tower, Bounce, Brick Break) ortada dar alanla oynanır ya da ayrıca tasarlanır.
  - Test: smoke.js'e "wide" turu eklenir (13 oyun × 8 çağ × 2 düzen), OVF kontrolü yatayda da çalışır.
- **Açık sorular:** Kayıtlar düzenden bağımsız olacak, skor tabloları da ortak mı olsun? Yatay düzende dokunmatik kontroller nereye gelsin?

### W2. Kendi kodumuzla efektler (itch.io paketlerinden ilham, dosya almadan)
- Dış paket eklenmez: tarz (aile benzerliği), tek dosya kuralı ve lisans (MIT repo, ham dosya dağıtımı) yüzünden.
- **Patlama animasyonu:** 4–5 karelik sprite, bütün çağlarda büyür. Crate Blast bombaları, Space War vuruşları, Shootout.
- **Dönen piksel gezegen:** Space War arka planı, kodla üretilir. LCD'de tek renk daire, HD'de gölgeli küre.
- İlham kaynakları: itch.io "Super Pixel Effects Gigapack", "PVFX Foundry", "Pixel Planet Generator". Lisansları doğrulanmadı, dosyalarına ihtiyaç yok.

## Circuit (2026-12-09, kullanıcı isteği: ekran görüntüsündeki gibi pist yarışı)
- 32-bit çağında açılır (yol adımı 15000 XP, `{k:'g',v:'pist'}`). Yol v5 göçü: `rd` yeni adımı geçmişse ona geri çekilir.
- 3 pist (Catmull-Rom kapalı eğri, PIST_N=260 örnek, yarı genişlik 4.6): klasik oval+çıkıntı, U dönüşlü, 8 şekli. Maske: 0 çim (hız .5), 1 yol (1.12), 2 kerb (1).
- Kontrol: yeni `sides` modu (sol/sağ yarıya basılı tut). Klavyede ok tuşları. Araç kendi gaz verir; direksiyon hafif hız kaybettirir.
- 3 rakip yarış çizgisini izler, virajda yavaşlar, çarpışınca şerit değiştirir. Zorluk: skill [.95,.99,1.03] + yarış başına .025 (en fazla .12).
- Yarış sonu: 1-3. olursan sonraki pist, sonuncuysan can gider. Rozet: Podium (3 galibiyet). Testler: t51 (çağ görüntüleri), t52 (bot hızı), t54 (rakip temposu), t55 (dokunmatik), t56 (göç).
- **Eski hata düzeltildi:** `if(S.rv!==2)` her açılışta çalışıp yol ilerlemesini (rd) sıfırlıyordu (v3'ten beri). Artık `if(!S.rv||S.rv<2)`.
- **Test artifact:** "BitShift (Test)", slug 37be175a-0548-4b77-880f-157503a9264e. Aynı index.html, sadece `const DEV=true;` ve başlık "(Test)". Her sürümde ana artifact ile birlikte güncellenir.
