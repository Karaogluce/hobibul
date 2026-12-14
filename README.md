# 🎯 Hobi Bul — Affiliate Hobi Rehberi Sitesi

`hobibul.com.tr` için kapsamlı bir affiliate & içerik sitesi. Tüm hobi kategorilerini
kapsayan SEO uyumlu statik site + trafik/affiliate tıklama analitiği paneli.

## Özellikler

- **Geniş kategori ağacı:** 7 ana kategori, 28 alt kategori (35 kategori sayfası).
- **Her kategori/alt kategori için "En İyi 5" ürün rehberi:** 175 ürün, artı/eksi listeleri ve satın alma bağlantıları.
- **SEO:** her sayfa için özgün meta title/description, kanonik URL, breadcrumb, JSON-LD, `sitemap.xml`, `robots.txt`.
- **IndexNow:** yeni/değişen sayfalar Bing, Yandex, Seznam ve Naver'a sitemap beklemeden anında bildirilir.
- **Çoklu affiliate ağı desteği:** Amazon (aktif), Amazon TR / Trendyol / Hepsiburada (ID eklemeye hazır).
- **Analitik paneli:** `content/site.json` → `dashboard_path` altına üretilir. Menüde, site haritasında ve `robots.txt` içinde bu yol yoktur. `/dashboard/` disallow olarak kalır.
- **3 detaylı başlangıç makalesi** (1200+ kelime, H2/H3, gömülü affiliate linkleri).
- **Footer'da yasal affiliate açıklaması.**

## Dizin yapısı

```
content/            # VERİ (düzenlenecek kaynak)
  site.json         #   site adı, domain, analitik yapılandırması
  links.json        #   affiliate ağları ve tag'ler
  categories.json   #   kategori ağacı + SEO meta
  products.json     #   ürün verisi (Top 5 listeleri)
  articles/*.md     #   makaleler (markdown + frontmatter)
templates/          # Jinja2 şablonları
static/             # CSS + JS (stil, izleme, dashboard)
build.py            # statik site üretici
analytics/          # Supabase SQL şeması
docs/               # ÜRETİLEN site (GitHub Pages bunu yayınlar — commit'lenir)
```

## Yerelde çalıştırma

```bash
# 1) Siteyi üret (docs/ klasörüne)
python build.py

# 2) Önizleme
cd docs
python -m http.server 8000
# → http://localhost:8000
```

Gereksinim: Python 3 + Jinja2 (`pip install jinja2`).

### Marka görselleri

| Dosya | Kullanım |
| --- | --- |
| `static/img/logo.svg` | Üst menü logosu: pusula/büyüteç işareti + "HobiBul" yazısı (turuncu `#fb810a` → mavi `#1163f7`) |
| `static/img/favicon.svg` | Sekme ikonu (SVG) |
| `static/favicon.ico` | Sekme/kısayol ikonu, 16/32/48 px; `build.py` bunu kök dizine kopyalar |
| `static/img/logo-mark.png` | 512 px şeffaf işaret; OG görselinin kaynağı |
| `static/img/og-default.png` | 1200×630 paylaşım görseli |

`build.py` favicon'u yeniden çizmez, `static/favicon.ico`'yu olduğu gibi kopyalar. OG görseli
Pillow ve Arial Black/DejaVu varsa yeniden üretir; yoksa (CI'da Pillow kurulu değil) commit'li
dosya korunur.

## Affiliate link yöneticisi

Tüm ürün linkleri `content/products.json` içindeki `asin` (varsa `/dp/ASIN`) veya
`query` alanından üretilir ve `content/links.json` ile birleştirilir. Canlı Amazon.com.tr
ortaklık etiketi `hobibulsite-21` (`links.json` → `amazon_tr` ve `site.json` → `amazon_tag`).
`hobibulsite67-20` yalnızca kapalı duran Amazon.com (ABD) ağı içindir; `-20` ABD sonekidir.
Diğer ağları aktifleştirmek için `content/links.json`'da ilgili ağın `tag`/`base_url`
alanını doldurup `"active": true` yapın, sonra `python build.py` ile yeniden üretin.

> Amazon.com.tr, Trendyol ve Hepsiburada affiliate programlarına katıldığınızda ilgili
> ID/link şablonunu aynı dosyaya ekleyin — yapı buna hazır.

Yeni ürün/kategori eklemek: `content/products.json` ve/veya `content/categories.json`'ı
düzenleyin, `python build.py` çalıştırın. Her şey otomatik üretilir.

## GitHub Pages ile yayınlama

1. GitHub'da **hobibul** (veya istediğiniz ad) adında bir repo oluşturun.
2. Bu klasörün tamamını repoya push'layın:
   ```bash
   git init
   git add .
   git commit -m "Hobi Bul — ilk sürüm"
   git branch -M main
   git remote add origin https://github.com/KULLANICI_ADI/hobibul.git
   git push -u origin main
   ```
3. Repo ayarları → **Pages** → *Build and deployment* bölümünde:
   - Source: **Deploy from a branch**
   - Branch: **main**, klasör: **/docs**
   - Kaydet.
4. Birkaç dakika içinde site `https://KULLANICI_ADI.github.io/hobibul/` adresinde yayınlanır.

## Özel alan adı (hobibul.com.tr)

1. `.com.tr` alan adını kayıt operatöründen satın alın (`.com.tr` tescilinde genellikle
   kimlik/firma bilgisi ve bazı durumlarda belge istenir).
2. DNS yönetiminde **CNAME** kaydı ekleyin:
   - Host: `www`  →  Değer: `KULLANICI_ADI.github.io`
   - (Apex `hobibul.com.tr` için kayıt operatörünüz destekliyorsa GitHub Pages'in IP
     adreslerine A kaydı ekleyin — GitHub'ın güncel IP'lerini GitHub Docs'tan kontrol edin.)
3. GitHub repo ayarları → **Pages** → **Custom domain** alanına `hobibul.com.tr` yazın.
   (Bu, `docs/CNAME` dosyasına da yazılır — build.py zaten `docs/CNAME` üretir.)
4. **Enforce HTTPS** kutusunu işaretleyin. Sertifika onaylı olsa bile kutu kapalıysa
   `https://karaogluce.github.io/hobibul/` ziyaretçiyi `http://hobibul.com.tr/` adresine yollar.
   Kutu açıkken aynı adres `https://hobibul.com.tr/` adresine gider ve düz HTTP de oraya döner.

### HTTPS zinciri (28 Ekim 2026 ölçümü)

Repo bunu tek başına çeviremez. `docs/CNAME` zaten `hobibul.com.tr`. Kanonik adres `https://hobibul.com.tr`.
GitHub, `*.github.io` isteğine 301'i dosyalara bakmadan kendisi yazar. Bu çalıştırmada Pages API şunu döndü:

- `https_enforced`: **false**
- `html_url`: `http://hobibul.com.tr/`
- sertifika: **approved**, yalnızca `hobibul.com.tr` (www yok), bitiş 2027-01-23
- `https://karaogluce.github.io/hobibul/` → `301 Location: http://hobibul.com.tr/`
- `https://hobibul.com.tr/` → 200
- `http://hobibul.com.tr/` bu ortamda 200 (site şifresiz açılıyor). 500 görürsen sebep aynı anahtar:
  Enforce HTTPS kapalıyken HTTP kenarı kararsız kalabiliyor. Anahtar açılınca HTTP, 301 ile HTTPS'e döner.
- `https://www.hobibul.com.tr/` sertifika hatası: sunucu `*.github.io` sertifikası veriyor, www adıda yok.
  DNS'te `www`, `hobibul.com.tr` adresine CNAME. GitHub'ın istediği hedef `karaogluce.github.io`.

Ayar değiştirme denemesi `403 Resource not accessible by integration` ile durdu. Kutuyu Emre açar:

1. Aç: `https://github.com/Karaogluce/hobibul/settings/pages`
2. **Build and deployment** → Source: Deploy from a branch, Branch: `main`, Folder: `/docs`.
3. **Custom domain** kutusunda `hobibul.com.tr` yazsın. Değilse yaz, **Save**.
4. "DNS check successful" görününce **Enforce HTTPS** kutusunu işaretle.
5. Kutu griyse: domain'i sil, Save, bir dakika bekle, `hobibul.com.tr` yaz, Save, sertifika "approved" olunca kutuyu işaretle.
6. Kontrol:
   - `curl -sI https://karaogluce.github.io/hobibul/` → `location: https://hobibul.com.tr/`
   - `curl -sI http://hobibul.com.tr/` → `301` ve `location: https://hobibul.com.tr/`

DNS (Turkticaret, NS: `ns1/ns2/ns3.turkticaret.net`). Apex A kayıtları doğru, silme:

- `185.199.108.153`
- `185.199.109.153`
- `185.199.110.153`
- `185.199.111.153`

`www` kaydını değiştir: tür CNAME, hedef `karaogluce.github.io` (şu an `hobibul.com.tr`).
Panelde ayrı bir "HTTP yönlendir / 301" kuralı varsa kapat; o kural `http://` üretirse zinciri bozar.
İsteğe bağlı AAAA (GitHub'ın yayımladığı adresler): `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153`, `2606:50c0:8003::153`.

## Analitik paneli kurulumu (Supabase — ücretsiz)

1. [supabase.com](https://supabase.com)'da ücretsiz proje oluşturun.
2. **SQL Editor**'a gidin ve `analytics/supabase-schema.sql` içeriğini yapıştırıp çalıştırın.
3. **Project Settings → API** bölümünden şunları kopyalayın:
   - `Project URL`
   - `anon` / `public` anahtarı
4. `content/site.json` içindeki `analytics` bölümüne yapıştırın:
   ```json
   "analytics": {
     "supabase_url": "https://xxxx.supabase.co",
     "supabase_anon_key": "eyJ..."
   }
   ```
5. `python build.py` ile yeniden üretin ve GitHub'a push'layın.
6. Paneli `content/site.json` içindeki `dashboard_path` adresinden açın. Adres menüde yoktur; girişte mevcut panel parolası sorulur.

> Not: anon anahtar herkese açık olduğundan teknik olarak isteyen sahte olay yazabilir.
> Küçük bir site için önemsizdir; ciddi ölçeğe ulaştığınızda yazmayı bir sunucuya taşıyın.

## Amazon bölgesi notu

Canlı etiket Amazon.com.tr için `hobibulsite-21` (sonek `-21`). `hobibulsite67-20`
Amazon.com (ABD, sonek `-20`) etiketidir ve `links.json` içinde kapalı `amazon` ağında durur.
Ürünlerin `network` alanı `amazon_tr` olduğu sürece linkler `hobibulsite-21` ile üretilir.

## Yasal

Footer'da yer alan affiliate açıklaması, FTC/uluslararası affiliate düzenlemeleri
gereği tüm sayfalarda gösterilir. Satış/vergi/veri yükümlülükleriniz için bir hukuk
danışmanına başvurmanız önerilir.


## Yeni makale ekleme (otomatik)

```
pip install jinja2
copy .env.example .env        # içine GEMINI_API_KEY yaz (aistudio.google.com)
python yeni_makale.py --liste outdoor
python yeni_makale.py --kategori outdoor --alt kampcilik --baslik "Başlık" --urunler id1,id2 --build
python yeni_makale.py ... --build --push      # build + git push (yayın)
```

Not: `docs/` her `python build.py` çalıştırmasında sıfırdan üretilir. `docs/` içindeki dosyaları elle
düzenleme; değişiklikleri `templates/`, `static/` ve `content/` altında yap. Amazon TR tag'i:
`content/links.json` → `amazon_tr.tag`.

## Günlük otomatik makale (GitHub Actions)

`.github/workflows/gunluk-makale.yml` her 30 dakikada bir (UTC **:07** ve **:37**) `otomatik.py` çalıştırır.
`*/30` dakika :00 ve :30'a denk gelir; GitHub Actions bu dilimleri yük altında geciktirir veya düşürür.
Hedef, Türkiye takvim gününde (Europe/Istanbul) **6 yayınlanmış makale** (her biri ayrı ana kategoride) ve bunların üstüne
**2 arama-talebi makalesi**dir (toplam 8). Talep akışı düzenli 6 bittikten sonra çalışır;
`GSC_HEDEF` ile değişir (varsayılan 2). Kaynak `content/analytics_gsc.json` (gösterim, sonra
tıklama); dosya yoksa `content/gsc_seed_queries.json`. Yakın sorgular tek hedefte birleşir.
Sorgu daha önce yazıldıysa veya mevcut bir makale onu zaten karşılıyorsa yeni yazı açılmaz;
ikinci durumda loga `mevcut makaleyi güçlendir` düşer. Kota dolarsa talep akışı durur, düzenli
makaleler kalır. Betik
`content/uretim_log.json` içindeki `makaleler` kayıtlarının `tarih` alanından bugün üretilenleri sayar
ve yalnızca kalanı yazar (`6 - bugün`). Kayıtta tarih yoksa üretim anındaki İstanbul günü yazılır.
Düzenli gün doluysa `Bugünün 6 makalesi tamam` denir; arama talebi kotası açıksa Gemini yalnızca o akış için çağrılır. Elle tetikte düzenli tavan yine 6'dır.

Her biten makale hemen diske ve loga yazılır. Gemini 503/UNAVAILABLE, zaman aşımı, bağlantı hatası
veya 429 kotasında bitenler korunur ve gün bitmeden iş **exit 0** ile biter; sonraki tur kaldığı yerden devam eder.
Kuyruk boşsa veya İstanbul saati 23:00'tan sonra hâlâ 0 makale yayınlandıysa iş **kırmızı** biter.
Eksik `GEMINI_API_KEY` de kırmızı fail. Üretilen dosyalar her çalışmada commit edilip push edilir
(`git fetch` + `reset --hard origin/main`, yeniden üret, push 3 deneme). GA4 işi ile aynı
`site-yayin` grubunda sıraya girer (`cancel-in-progress: false`).
İş zaman aşımı 90 dakikadır.

`.github/workflows/konu-kuyrugu.yml` her pazar `konu_kesfet.py` ile havuza yeni sorgu ekler (mevcut kayıtları silmez)
ve `havuz_siniflandir.py --yaz` ile sınıflandırır. Tip sinyali olmayan veya doğrulanmış ürünü olmayan
(ticari niyet hariç) sorgular bilgi yazısı olur. Bu iş Gemini çağırmaz ve makale yayınlamaz.
Kuyruk hâlâ boşsa o iş de kırmızı biter.

Sıra ticari niyettedir: önce `content/konu_havuzu.json` içinde `tip_onerisi: "ticari"` olan konular, sonra her alt
kategori için bir başlangıç seti. `nedir`, `nasıl yazılır`, il adı ve yabancı dil sorguları havuzdan ve Google
önerilerinden elenir. Aynı alt kategoriye art arda günlerde yazı eklenmez; son iki günde üretim yapılan grup
kuyrukta taze grupların arkasına düşer. Başlıktaki belirgin kelimelerle eşleşmeyen ürünler makaleye alınmaz,
böylece "lego model ai" gibi otomatik tamamlama artıkları ve başlıkla ilgisiz setler elenir. Kapı alt sınırı bilgi yazısında 800, diğer düzenli tiplerde 1000, arama talebinde 1500 kelimedir. Prompt aynı sayıyı zorunlu alt sınır olarak söyler; hedefe ulaştıktan sonra dolgu yazılmaz. Yumuşak hedef ticari konularda 1200, diğer tiplerde 1000, arama talebinde 1500 kelimedir.
Kısa kalan veya `finishReason: MAX_TOKENS` ile kesilen taslak, reddedilmeden önce eksik bölümleri tamamlayan bir devam çağrısından geçer. Devam çağrısı da aynı alt sınırı söyler.

Kurulum (bir kerelik): GitHub → Settings → Secrets and variables → Actions
- **Secrets (zorunlu):** `GEMINI_API_KEY` — [Google AI Studio](https://aistudio.google.com) anahtarı. Yoksa iş makale üretmeden durur.
- **Secrets (görsel için):** `UNSPLASH_ACCESS_KEY` — unsplash.com/developers → New Application → Access Key. Yoksa makale kategori görseliyle çıkar, iş durmaz.
- **Variables:** `TASLAK_MODU` — varsayılan `false`: makaleler doğrudan yayınlanır. `true` yaparsan makaleler
  `draft: "true"` ile taslak yazılır; beğendiğin makalenin `content/articles/…md` dosyasında `draft: "true"` → `"false"`
  yapıp kaydedince site otomatik güncellenir. (Değişkeni hiç tanımlamazsan da yayın modu geçerli.)
- Opsiyonel `GEMINI_MODEL`: model adı eskirse AI Studio'dan güncel adı yaz. Tanımsızsa `gemini-flash-latest`.
- Opsiyonel `GEMINI_MODEL_YEDEK` (variable): ana model günlük kota (429) verince sırayla denenecek
  yedek model(ler), virgülle. **Tanımlı değilse** workflow `gemini-flash-lite-latest` kullanır;
  AI Studio'daki ad değiştiyse güncel flash adını bu variable'a yaz. Ana model zaten
  `gemini-flash-lite-latest` ise yedeği ondan farklı bir güncel flash yap.
  Günlük kota algılanınca beklenmeden yedek modele geçilir. Kota dolunca, ya da 503/UNAVAILABLE,
  zaman aşımı veya bağlantı hatası sürerse biten makaleler kaydedilir ve gün bitmeden iş **exit 0** ile biter
  (sonraki tur dener). Kuyruk boşsa veya gün sonunda 0 yayın varsa schedule kırmızı biter.
  Eksik `GEMINI_API_KEY` hâlâ kırmızı fail.
  Kota her gece Pasifik saatiyle 00:00'da sıfırlanır. Dakikalık 429 yine bekleyip yeniden dener.

Kalite kapıları (geçemeyen makale yayınlanmaz, `content/uretim_log.json` → `atlanan`): minimum kelime,
H2 sayısı, SSS bölümü, ürün linki, ticari konuda paket tablosu, fiyat/abartı yasağı, yazım ritmi,
boş başlık, yinelenen H2, başlıkta kelime tekrarı ("Ürün Ürün" gibi), mevcut makalelerle benzerlik kontrolü.
Meta açıklama 120–160 karaktere çekilir; modele site adı eklememesi söylenir, kalan `| Hobi Bul`
eki `seo.fit_description` içinde ayıklanır. Aynı metin kart özeti (excerpt) olarak da kullanılır.
Sıradaki konuları görmek için: `python otomatik.py --konu-listesi`

- Yazım kuralları ve yasaklı kalıplar: `content/yazim_rehberi.md` (düzenlenebilir). Çalışma planı: `PLAN.md`.

## GA4 analitik paneli

`fetch_analytics.py` + `.github/workflows/analytics.yml`, GA4'ten günlük veriyi **sunucu
tarafında** (GitHub Actions) çekip `content/analytics_ga4.json`'a yazar; aynı kimlikle
Search Console `searchAnalytics.query` sonucunu `content/analytics_gsc.json`'a yazar.
Panel ikisini de okur. Servis hesabı anahtarı hiçbir zaman tarayıcıya/koda konmaz.
Kurulum adımları aşağıda. Panel adresi sitede linklenmez.

Search Console için aynı `GA4_SERVICE_ACCOUNT_JSON` anahtarı kullanılır
(`webmasters.readonly` kapsamı script içindedir). Search Console → Ayarlar →
Kullanıcılar ve izinler ekranına, bu JSON'daki `client_email` adresini kullanıcı
olarak ekle. `content/site.json` → `gsc_property`: `auto` (önce
`sc-domain:hobibul.com.tr`, olmazsa `https://hobibul.com.tr/`), ya da bu iki
değerden biri. API izin vermezse iş kırmızı olmaz; panelde "Search Console verisi
henüz yok" görünür, GA4 dosyası yine yazılır.

Secrets (GitHub → Settings → Secrets and variables → Actions):
- `GA4_PROPERTY_ID` — GA4 mülk numarası (örn. 123456789)
- `GA4_SERVICE_ACCOUNT_JSON` — servis hesabı JSON anahtarının tüm içeriği

`content/site.json` → `ga4_id` alanına gerçek `G-XXXXXXXXXX` ölçüm kodunu yaz (ziyaretçi
takibini [gtag.js] başlatır; panel verisiyle aynı şey değildir, ikisi de gerekli).

Search Console meta kodu `google_site_verification`. Boşsa şablona meta basılmaz.
HTML dosyası yöntemi için `google_site_verification_file` dosya adını yaz; boşsa dosya üretilmez.

## IndexNow (Bing / Yandex anında bildirim)

`indexnow.py`, sitemap'in taranmasını beklemeden yeni ve değişen sayfaları IndexNow
API'sine bildirir. Google bu protokolü kullanmaz; Google tarafı Search Console +
sitemap ile yürür. Bing, Yandex, Seznam ve Naver kullanır.

Kurulum gerekmez, hazır:
- `content/site.json` → `indexnow_key` anahtarı tutar (gizli değildir, protokol gereği
  sitenin kökünde herkese açık yayınlanır).
- `build.py` bu anahtarı `docs/<anahtar>.txt` olarak üretir; doğrulama bu dosya üzerinden yapılır.
- `.github/workflows/gunluk-makale.yml` son adımda yalnızca **o çalıştırmada değişen**
  sayfaları bildirir (`docs/sitemap.xml` veya anahtar dosyası değiştiyse tüm siteyi).

Elle kullanım:
```bash
python build.py
python indexnow.py                 # sitemap'teki tüm URL'ler
python indexnow.py --kuru          # göndermeden listele
python indexnow.py --degisen liste.txt
```

Anahtarı değiştirmek istersen `content/site.json` → `indexnow_key` alanına yeni bir
8–128 karakterlik hex değer yaz, `build.py` yeni doğrulama dosyasını üretir (eskisini sil).
