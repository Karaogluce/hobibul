# SEO Temizlik Önerileri — Hobi Bul (Aralık 2026)

Bu rapor, **haftalık "en çok satan" / "bu haftanın en çok satan" sayfaları** ve **konu dışı (off-topic) sayfaları** listeler. `content/analytics_gsc.json` henüz veri üretmediği için (`"ok": false`) GSC gösterim/tıklama verisi yoktur; öneriler sayfa yapısı, niyet ve kanibalizasyon riskine dayanır.

> **Kural:** Hiçbir sayfa silinmez, noindex eklenmez. Sadece iyileştirme / birleştirme / yönlendirme önerisi verilir.

---

## 1. Haftalık "En Çok Satan" Sayfaları (en-cok-satan-...-wNN)

### Müzik Aleti (en-cok-satan-muzik-2026-wNN)
| Dosya | Hafta | Durum |
|-------|-------|-------|
| `en-cok-satan-muzik-2026-w51.md` | 51 (15 Ara) | Yayında |
| `en-cok-satan-muzik-2026-w50.md` | 50 | Yayında |
| `en-cok-satan-muzik-2026-w49.md` | 49 | Yayında |
| `en-cok-satan-muzik-2026-w48.md` | 48 | Yayında |
| `en-cok-satan-muzik-2026-w47.md` | 47 | Yayında |

**Yapı:** Her hafta 3 ürün, kısa açıklama, affiliate link, karşılaştırma tablosu, SSS.
**Sorun:** 5 hafta = 5 ayrı URL, neredeyse aynı şablon, neredeyse aynı anahtar kelime ("en çok satan müzik aleti"). Kanibalizasyon riski yüksek.
**Öneri:**
- **Tek kanonik sayfa:** `en-cok-satan-muzik-2026/` (yıl bazlı) oluştur, her haftayı bu sayfa içinde bir bölüm (H2) olarak topla.
- Eski haftalık slug'ları (`w47`–`w51`) **301 yönlendir** (build.py REDIRECTS'a ekle) → yeni kanonik sayfaya.
- Meta title: "En Çok Satan Müzik Aletleri 2026: Haftalık Güncel Liste"
- İçerik: Hafta seçici (tabs/accordion) veya haftalık alt başlıklar. Affiliate linkler korunur.

### LEGO (en-cok-satan-lego-2026-wNN)
| Dosya | Hafta | Durum |
|-------|-------|-------|
| `en-cok-satan-lego-2026-w50.md` | 50 | Yayında |
| `en-cok-satan-lego-2026-w49.md` | 49 | Yayında |
| `en-cok-satan-lego-2026-w48.md` | 48 | Yayında |

**Öneri:** Aynı strateji — `en-cok-satan-lego-2026/` kanonik sayfasına topla, haftalık slug'ları 301 yönlendir.

### Kutu Oyunu (en-cok-satan-kutu-oyun-2026-wNN)
| Dosya | Hafta | Durum |
|-------|-------|-------|
| `en-cok-satan-kutu-oyun-2026-w51.md` | 51 | Yayında |
| `en-cok-satan-kutu-oyun-2026-w47.md` | 47 | Yayında |
| `en-cok-satan-kutu-oyun-2026-w46.md` | 46 | Yayında |

**Öneri:** `en-cok-satan-kutu-oyunlari-2026/` zaten var (Task A'da güçlendirildi). Haftalık sayfaları buraya 301 yönlendir. Not: Mevcut kanonik sayfa "En İyi Kutu Oyunları 2026" başlığıyla farklı niyet (seçim rehberi vs. satış sıralaması). İki sayfayı **net ayır**: "En İyi" = editörel seçim, "En Çok Satan" = Amazon verisi. Cross-link et.

### El İşi (en-cok-satan-el-isi-2026-wNN)
| Dosya | Hafta | Durum |
|-------|-------|-------|
| `en-cok-satan-el-isi-2026-w50.md` | 50 | Yayında |
| `en-cok-satan-el-isi-2026-w49.md` | 49 | Yayında |
| `en-cok-satan-el-isi-2026-w48.md` | 48 | Yayında |
| `en-cok-satan-el-isi-2026-w47.md` | 47 | Yayında |
| `en-cok-satan-el-isi-2026-w46.md` | 46 | Yayında |

**Öneri:** `en-cok-satan-el-isi-2026/` kanonik sayfasına topla. Alt kategori "el-sanatlari" altında `evde-el-sanatlari-hobileri/` ile cross-link.

### Bahçe Aleti (en-cok-satan-bahce-alet-2026-wNN)
| Dosya | Hafta | Durum |
|-------|-------|-------|
| `en-cok-satan-bahce-alet-2026-w50.md` | 50 | Yayında |
| `en-cok-satan-bahce-alet-2026-w49.md` | 49 | Yayında |
| `en-cok-satan-bahce-alet-2026-w46.md` | 46 | Yayında |

**Öneri:** `en-cok-satan-bahce-alet-2026/` kanonik sayfasına topla. `bahce-bitki` kategori sayfası ve `bonsai-baslangic-seti...` ile cross-link.

---

## 2. "Bu Haftanın En Çok Satan Kitapları" Sayfaları (bu-haftanin-en-cok-satan-kitaplari-2026-wNN)

| Dosya | Hafta | Durum |
|-------|-------|-------|
| `bu-haftanin-en-cok-satan-kitaplari-2026-w51.md` | 51 | Yayında |
| `bu-haftanin-en-cok-satan-kitaplari-2026-w50.md` | 50 | Yayında |
| `bu-haftanin-en-cok-satan-kitaplari-2026-w47.md` | 47 | Yayında |
| `bu-haftanin-en-cok-satan-kitaplari-2026-w46.md` | 46 | Yayında |

**Yapı:** Her hafta 3 kitap, kısa özet, affiliate link, karşılaştırma tablosu.
**Sorun:** Aynı "en çok satan kitaplar" keyword'ü için 4 URL kanibalizasyonu.
**Öneri:**
- Kanonik: `en-cok-satan-kitaplar-2026/` (yıl bazlı).
- Haftalık slug'ları 301 yönlendir.
- İçerik: Haftalık bölümler (H2: "Hafta 51 — 15 Aralık 2026").
- `yazi-edebiyat` kategori ve `okuma-hizini-artirirken...`, `yetiskin-hobi-setleri` ile cross-link (zaten var).

---

## 3. Konu Dışı (Off-Topic) Sayfalar

### 3.1 siber-guvenlik-baskanligi-nedir-ve-nasil-calisir.md
- **Slug:** `siber-guvenlik-baskanligi-nedir-ve-nasil-calisir`
- **Kategori:** `yazilim-kodlama` → `siber-guvenlik`
- **Tarih:** 2026-12-18
- **Odak:** "siber güvenlik başkanlığı" — kurumsal/kurumsal güvenlik operasyonları, kariyer rehberi.
- **Hobi sitesi ile uyum:** **Düşük.** "Hobi" kapsamında değil; kariyer/kurumsal BT güvenliği. Affiliate ürün yok (kategori linkleri var ama ürün havuzu boş).
- **İç link:** Kendi kategori sayfasına (`/kategori/yazilim-kodlama/siber-guvenlik/`) çoklu tekrar.
- **Öneri:**
  - **Seçenek A (tercih):** Sayfayı **pasifleştir** (draft: true) ve `content/analytics_gsc.json` veri gelince performansını izle. Trafik yoksa silme, taslak bırak.
  - **Seçenek B:** Eğer "teknoloji hobi" kapsamında "homelab / siber güvenlik öğrenme" niyeti varsa, başlığı ve içeriği **"Evde Siber Güvenlik Homelab Kurulumu: Başlangıç Rehberi"** gibi hobi odaklı yap, affiliate ürün ekle (Raspberry Pi, network switch, VPN router vb.). Mevcut slug korunsa da meta_title/H1 değişmeli.

### 3.2 karavan-zemini-nasil-olmali.md
- **Slug:** `karavan-zemini-nasil-olmali`
- **Kategori:** `seyahat-gezi` → `karavan`
- **Tarih:** 2026-12-18
- **Odak:** "karavan zemini nasıl olmalı" — karavan tabanı yalıtım, malzeme seçimi, montage.
- **Hobi sitesi ile uyum:** **Orta-Yüksek.** Karavan/kampcilik hobi kapsamındadır. İçerik derinliğinde ve pratik.
- **Sorun:** Affiliate ürün havuzu boş (ürün linki yok). Sadece kategori linkleri var.
- **Öneri:**
  - **Ürün havuzu ekle:** `content/products.json` altına `seyahat-gezi/karavan` için vinyl zemin, kauçuk yalıtım, marin kontraplak, butil levha vb. affiliate ürünleri ekle.
  - `kampcilik-baslangic-rehberi`, `evde-pizza-firini...` (karavan mutfağı için) ile cross-link.
  - Meta description: "karavan zemini malzeme ve katman rehberi" — niyeti netleştir.

---

## 4. Genel Öneriler (Uygulama Sırası)

1. **Kanonik yıl bazlı sayfalar oluştur** (build.py veya yeni_makale.py ile):
   - `en-cok-satan-muzik-2026/`
   - `en-cok-satan-lego-2026/`
   - `en-cok-satan-kutu-oyunlari-2026/` (mevcut sayfayla ayır: "En İyi" vs "En Çok Satan")
   - `en-cok-satan-el-isi-2026/`
   - `en-cok-satan-bahce-alet-2026/`
   - `en-cok-satan-kitaplar-2026/`

2. **build.py REDIRECTS'a ekle** (eski haftalık slug'lar → kanonik):
   ```python
   "/makale/en-cok-satan-muzik-2026-w47/": "/makale/en-cok-satan-muzik-2026/",
   "/makale/en-cok-satan-muzik-2026-w48/": "/makale/en-cok-satan-muzik-2026/",
   ...
   ```

3. **İçerik birleştirme:** Her kanonik sayfada haftalık bölümler (H2) + affiliate linkler korunur. Şablon tekerrür engellenir.

4. **Cross-link güçlendir:** Kanonik sayfalar ↔ ilgili derin rehberler (ör. `en-cok-satan-kutu-oyunlari-2026/` ↔ `en-iyi-kutu-oyunlari-2026/`).

5. **Off-topic sayfalar:**
   - `siber-guvenlik-baskanligi...` → draft: true (pasifleştir), GSC verisi gelince karar ver.
   - `karavan-zemini-nasil-olmali` → affiliate ürün havuzu ekle, cross-link güçlendir.

6. **Sitemap & RSS:** Yeni kanonik sayfalar sitemap'e girer, eski redirect'ler girmez (build.py zaten redirect'leri sitemap'e eklemiyor).

7. **Analytics bekle:** `content/analytics_gsc.json` dolunca (GSC API çalışınca) bu sayfaların gösterim/tıklama verisini ekleyip "Sil / Birleştir / Güncelle" kararı netleştir.

---

## 5. Dosya Listesi (Repo Yolları)

### Haftalık En Çok Satanlar
```
content/articles/en-cok-satan-muzik-2026-w51.md
content/articles/en-cok-satan-muzik-2026-w50.md
content/articles/en-cok-satan-muzik-2026-w49.md
content/articles/en-cok-satan-muzik-2026-w48.md
content/articles/en-cok-satan-muzik-2026-w47.md
content/articles/en-cok-satan-lego-2026-w50.md
content/articles/en-cok-satan-lego-2026-w49.md
content/articles/en-cok-satan-lego-2026-w48.md
content/articles/en-cok-satan-kutu-oyun-2026-w51.md
content/articles/en-cok-satan-kutu-oyun-2026-w47.md
content/articles/en-cok-satan-kutu-oyun-2026-w46.md
content/articles/en-cok-satan-el-isi-2026-w50.md
content/articles/en-cok-satan-el-isi-2026-w49.md
content/articles/en-cok-satan-el-isi-2026-w48.md
content/articles/en-cok-satan-el-isi-2026-w47.md
content/articles/en-cok-satan-el-isi-2026-w46.md
content/articles/en-cok-satan-bahce-alet-2026-w50.md
content/articles/en-cok-satan-bahce-alet-2026-w49.md
content/articles/en-cok-satan-bahce-alet-2026-w46.md
```

### Bu Haftanın En Çok Satan Kitapları
```
content/articles/bu-haftanin-en-cok-satan-kitaplari-2026-w51.md
content/articles/bu-haftanin-en-cok-satan-kitaplari-2026-w50.md
content/articles/bu-haftanin-en-cok-satan-kitaplari-2026-w47.md
content/articles/bu-haftanin-en-cok-satan-kitaplari-2026-w46.md
```

### Off-Topic
```
content/articles/siber-guvenlik-baskanligi-nedir-ve-nasil-calisir.md
content/articles/karavan-zemini-nasil-olmali.md
```

---

## 6. Sonraki Adımlar

1. Bu raporu incele, onayla.
2. Kanonik sayfaları üret (yeni_makale.py `--baslik "En Çok Satan Müzik Aletleri 2026" --kategori muzik --alt ... --build`).
3. `build.py` REDIRECTS güncelle.
4. `python build.py` → `python -m unittest discover -p 'test_*.py'` → `python site_denetim.py` → `python link_denetim.py`.
5. GSC verisi gelince (haftalık/aylık) bu listeyi güncelle.