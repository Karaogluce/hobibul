"""Havuz sınıflandırması ve alt kategori bazlı adil kuyruk. Ağ yok, dry-run."""
import copy
import hashlib
import os
import tempfile
import unittest
from unittest import mock

import havuz_siniflandir as hs
import konu_kesfet
import otomatik

KATEGORILER = [
    {"id": "outdoor", "name": "Outdoor", "subcategories": [
        {"id": "cadir", "name": "Kamp Çadırı"},
        {"id": "matara", "name": "Matara"},
    ]},
    {"id": "muzik", "name": "Müzik", "subcategories": [
        {"id": "gitar", "name": "Gitar"},
    ]},
]


def urun(rid):
    asin = hashlib.sha1(rid.encode("utf-8")).hexdigest()[:10].upper()
    return dict(
        id=rid, name=f"Ürün {rid}", desc="Kullanışlı bir ürün.",
        query=f"ürün {rid}", network="amazon_tr", asin=asin,
        dogrulama={
            "durum": "dogrulanmis",
            "tarih": "2026-10-31",
            "kaynak_url": f"https://www.amazon.com.tr/dp/{asin}",
            "yontem": "manuel-test",
        })


def urunler(**adetler):
    """outdoor__cadir=3 → o alt kategoriye üç doğrulanmış ürün koy."""
    out = {}
    for anahtar, n in adetler.items():
        cat, sub = anahtar.split("__")
        out.setdefault(cat, {})[sub] = [urun(f"{cat}-{sub}-{i}") for i in range(n)]
    return out


def havuz_kaydi(sorgu, cat, sub, tip=None):
    return {"sorgu": sorgu, "kategori": cat, "alt": sub, "tip_onerisi": tip}


class _GeciciMakaleler(unittest.TestCase):
    def setUp(self):
        self._dir = tempfile.TemporaryDirectory()
        self.addCleanup(self._dir.cleanup)

    @property
    def articles(self):
        return self._dir.name


class HavuzSiniflandirmaTest(_GeciciMakaleler):
    def siniflandir(self, pool, products, log=None):
        return hs.siniflandir(pool, KATEGORILER, products,
                              articles_dir=self.articles, log=log or {})

    def test_tip_onerisi_none_kayit_siniflandirilir(self):
        pool = [havuz_kaydi("kamp çadırı nasıl seçilir", "outdoor", "cadir")]
        rapor = self.siniflandir(pool, urunler(outdoor__cadir=3))
        kayit = pool[0]
        self.assertEqual(rapor["durum"]["uygun"], 1)
        self.assertEqual(kayit["tip_onerisi"], "ticari")
        self.assertEqual(kayit["siniflandirma"]["durum"], "uygun")
        self.assertEqual(kayit["siniflandirma"]["tip"], "ticari")
        self.assertIsNone(kayit["siniflandirma"]["ham_tip_onerisi"])
        self.assertEqual(kayit["siniflandirma"]["urun"], 3)
        self.assertEqual(kayit["sorgu"], "kamp çadırı nasıl seçilir")

    def test_urun_esigi_altinda_incelemeye_alinir(self):
        pool = [havuz_kaydi("matara bakım rehberi", "outdoor", "matara")]
        rapor = self.siniflandir(pool, urunler(outdoor__matara=2))
        sinif = pool[0]["siniflandirma"]
        self.assertEqual(sinif["durum"], "incelenecek")
        self.assertIn("ürün eşiği (2/3)", sinif["neden"])
        self.assertIsNone(pool[0]["tip_onerisi"])
        self.assertEqual(rapor["incelenecek"]["ürün eşiği (2/3)"], 1)

    def test_uc_urun_varsa_ayni_rehber_uygun_olur(self):
        pool = [havuz_kaydi("matara bakım rehberi", "outdoor", "matara")]
        self.siniflandir(pool, urunler(outdoor__matara=3))
        self.assertEqual(pool[0]["siniflandirma"]["durum"], "uygun")
        self.assertEqual(pool[0]["tip_onerisi"], "rehber")

    def test_yakin_niyet_ikinci_kayit_yinelenen_olur(self):
        pool = [
            havuz_kaydi("kamp çadırı nasıl seçilir", "outdoor", "cadir"),
            havuz_kaydi("kamp çadırı nasıl seçilir acaba", "outdoor", "cadir"),
        ]
        rapor = self.siniflandir(pool, urunler(outdoor__cadir=3))
        self.assertEqual(pool[0]["siniflandirma"]["durum"], "uygun")
        ikinci = pool[1]["siniflandirma"]
        self.assertEqual(ikinci["durum"], "yinelenen")
        self.assertEqual(ikinci["neden"], "yakın niyet")
        self.assertIsNone(pool[1]["tip_onerisi"])
        self.assertEqual(rapor["yinelenen"]["yakın niyet"], 1)

    def test_tamamlanmis_konu_yinelenen_olarak_isaretlenir(self):
        pool = [havuz_kaydi("kamp çadırı nasıl seçilir", "outdoor", "cadir")]
        log = {"done": [{"anahtar": "ticari:outdoor:cadir:kamp-cadiri-nasil-secilir",
                         "tarih": "2026-10-01"}]}
        self.siniflandir(pool, urunler(outdoor__cadir=3), log=log)
        sinif = pool[0]["siniflandirma"]
        self.assertEqual(sinif["durum"], "yinelenen")
        self.assertEqual(sinif["neden"], "mevcut kuyruk")
        self.assertEqual(sinif["eslesen"], "tamamlanmış kayıt")

    def test_ayni_havuzda_ikinci_calisma_ayni_sonucu_verir(self):
        pool = [
            havuz_kaydi("kamp çadırı nasıl seçilir", "outdoor", "cadir"),
            havuz_kaydi("matara bakım rehberi", "outdoor", "matara"),
            havuz_kaydi("gitar teli nasıl değiştirilir", "muzik", "gitar"),
            havuz_kaydi("çadır fiyatları", "outdoor", "cadir"),
            havuz_kaydi("gitar akort rehberi", "muzik", "gitar", tip="rehber"),
        ]
        products = urunler(outdoor__cadir=3, outdoor__matara=2, muzik__gitar=3)
        ilk = self.siniflandir(copy.deepcopy(pool), products)
        ikinci = self.siniflandir(pool, products)
        self.assertEqual(ilk, ikinci)
        self.assertEqual(ilk["dokunulmayan"], 1)
        # Kendi atadığımız tip ikinci turda ham değere döner, kaybolmaz.
        self.assertIsNone(pool[0]["siniflandirma"]["ham_tip_onerisi"])
        self.assertEqual(pool[4]["tip_onerisi"], "rehber")
        self.assertNotIn("siniflandirma", pool[4])

    def test_elenen_ve_inceleme_bekleyen_sinif_verisi_bozulmaz(self):
        pool = [
            havuz_kaydi("çadır fiyatları ucuz", "outdoor", "cadir"),
            havuz_kaydi("çadır nasıl çizilir", "outdoor", "cadir"),
        ]
        self.siniflandir(pool, urunler(outdoor__cadir=3))
        self.assertEqual(pool[0]["siniflandirma"]["durum"], "elendi")
        self.assertEqual(pool[1]["siniflandirma"]["durum"], "incelenecek")
        self.assertEqual(pool[1]["siniflandirma"]["neden"], "başka bağlam (inceleme)")

    def test_tipsiz_sorgu_bilgi_yazisi_olur(self):
        pool = [havuz_kaydi("çadır kumaş türleri", "outdoor", "cadir")]
        self.siniflandir(pool, urunler(outdoor__cadir=3))
        self.assertEqual(pool[0]["siniflandirma"]["durum"], "uygun")
        self.assertEqual(pool[0]["tip_onerisi"], "bilgi")
        self.assertIn("bilgi yazısı", pool[0]["siniflandirma"]["neden"])
        self.assertTrue(pool[0].get("h1"))
        self.assertIsNone(otomatik.baslik_bozuk(pool[0]["h1"]))

    def test_il_adi_bilgi_yazisi_olmaz(self):
        pool = [havuz_kaydi("çadır ankara kampı", "outdoor", "cadir")]
        self.siniflandir(pool, urunler(outdoor__cadir=3))
        self.assertEqual(pool[0]["siniflandirma"]["durum"], "incelenecek")
        self.assertEqual(pool[0]["siniflandirma"]["neden"], "başlık kurulamadı")
        self.assertIsNone(pool[0]["tip_onerisi"])

    def test_urunsuz_bilgiye_duser_ticari_kalir(self):
        pool = [
            havuz_kaydi("matara nasıl temizlenir", "outdoor", "matara"),
            havuz_kaydi("en iyi matara markası", "outdoor", "matara"),
        ]
        self.siniflandir(pool, urunler())
        self.assertEqual(pool[0]["tip_onerisi"], "bilgi")
        self.assertEqual(pool[0]["siniflandirma"]["durum"], "uygun")
        self.assertEqual(pool[1]["siniflandirma"]["durum"], "incelenecek")
        self.assertIn("ürün eşiği (0/3)", pool[1]["siniflandirma"]["neden"])
        self.assertIsNone(pool[1]["tip_onerisi"])

    def test_uygun_kayit_ikinci_turda_dusmez(self):
        pool = [havuz_kaydi("kamp ateşi nasıl yakılır", "outdoor", "cadir", tip="bilgi")]
        pool[0]["h1"] = "Kamp Ateşi Nasıl Yakılır?"
        pool[0]["siniflandirma"] = {
            "durum": "uygun", "tip": "bilgi", "neden": "elle eklendi",
            "urun": 0, "ham_tip_onerisi": "bilgi",
        }
        rapor = self.siniflandir(pool, urunler())
        self.assertEqual(pool[0]["tip_onerisi"], "bilgi")
        self.assertEqual(pool[0]["siniflandirma"]["durum"], "uygun")
        self.assertEqual(pool[0]["siniflandirma"]["neden"], "elle eklendi")
        self.assertEqual(rapor["dokunulmayan"], 1)


class AdilSiraTest(unittest.TestCase):
    def test_round_robin_ve_ardisik_kategori_yok(self):
        gruplar = [
            {"cat": "a", "sub": "a1", "konular": [{"c": "a", "n": 1}, {"c": "a", "n": 2}]},
            {"cat": "a", "sub": "a2", "konular": [{"c": "a", "n": 3}]},
            {"cat": "b", "sub": "b1", "konular": [{"c": "b", "n": 4}, {"c": "b", "n": 5}]},
        ]
        sira = otomatik._adil_sira(copy.deepcopy(gruplar),
                                   {("a", "a1"): 1, ("a", "a2"): 1, ("b", "b1"): 1}, {})
        self.assertEqual(sorted(x["n"] for x in sira), [1, 2, 3, 4, 5])
        cats = [x["c"] for x in sira]
        self.assertTrue(all(a != b for a, b in zip(cats, cats[1:])), cats)
        self.assertIn(cats[1], ("b",))

    def test_makalesiz_gruba_oncelik_ve_main_sonda(self):
        anahtar = lambda cat, sub: otomatik._grup_anahtari(
            {"cat": cat, "sub": sub},
            {("a", "dolu"): 2, ("a", "bos"): 0, ("a", "_main"): 4}, {})
        self.assertEqual(anahtar("a", "bos")[0], 0)
        self.assertEqual(anahtar("a", "dolu")[0], 1)
        self.assertEqual(anahtar("a", "_main")[0], 2)
        self.assertLess(anahtar("a", "bos"), anahtar("a", "dolu"))

    def test_en_eski_uretim_once(self):
        log = {"done": [
            {"anahtar": "rehber:outdoor:cadir:yeni", "tarih": "2026-10-10"},
            {"anahtar": "rehber:outdoor:cadir:eski", "tarih": "2026-10-01"},
            {"anahtar": "rehber:muzik:gitar:orta", "tarih": "2026-10-05"},
        ]}
        son = otomatik._son_uretim_gunu(log)
        # Grup başına en son üretim tarihi tutulur; en eski tarihli grup öne geçer.
        self.assertEqual(son[("outdoor", "cadir")], "2026-10-10")
        self.assertEqual(son[("muzik", "gitar")], "2026-10-05")
        makale = {("outdoor", "cadir"): 2, ("muzik", "gitar"): 2}
        sira = sorted(
            [{"cat": "muzik", "sub": "gitar"}, {"cat": "outdoor", "sub": "cadir"}],
            key=lambda g: otomatik._grup_anahtari(g, makale, son))
        self.assertEqual([(g["cat"], g["sub"]) for g in sira],
                         [("muzik", "gitar"), ("outdoor", "cadir")])


class KuyrukTest(_GeciciMakaleler):
    def kuyruk(self, products, pool=None, log=None, rapor=None):
        with mock.patch.object(otomatik, "load_pool", return_value=copy.deepcopy(pool or [])):
            return otomatik.topic_queue(products, KATEGORILER, log=log or {},
                                        articles_dir=self.articles, rapor=rapor)

    def test_konusuz_alt_kategori_kuyruga_girmez(self):
        sira = self.kuyruk(urunler(outdoor__cadir=3))
        self.assertTrue(sira)
        self.assertEqual({k["sub"] for k in sira}, {"cadir"})

    def test_urunu_olmayan_kategoriden_konu_gelmez(self):
        sira = self.kuyruk(urunler(outdoor__cadir=3))
        self.assertNotIn("muzik", {k["cat"] for k in sira})

    def test_siniflandirmayla_elenen_kayit_kuyruga_girmez(self):
        pool = [
            dict(havuz_kaydi("kamp çadırı fiyatları", "outdoor", "cadir", tip="ticari"),
                 siniflandirma={"durum": "elendi", "tip": "ticari",
                                "neden": "fiyat/indirim niyeti", "ham_tip_onerisi": None}),
            dict(havuz_kaydi("matara bakım rehberi", "outdoor", "matara", tip="rehber"),
                 siniflandirma={"durum": "incelenecek", "tip": "rehber",
                                "neden": "başka bağlam (inceleme)", "ham_tip_onerisi": None}),
        ]
        sira = self.kuyruk(urunler(outdoor__cadir=3, outdoor__matara=3), pool=pool)
        sorgular = {k.get("sorgu") for k in sira}
        self.assertNotIn("kamp çadırı fiyatları", sorgular)
        self.assertNotIn("matara bakım rehberi", sorgular)

    def test_oncelikli_brif_adil_siranin_onune_gecer(self):
        pool = [
            havuz_kaydi("kamp çadırı nasıl seçilir", "outdoor", "cadir", tip="ticari"),
            dict(havuz_kaydi("kamp çadırı nedir", "outdoor", "matara", tip="ticari"),
                 oncelik=1, brief="yok-boyle-brif", h1="Yılbaşı Hediyesi Matara Rehberi",
                 slug="yilbasi-hediyesi-matara"),
        ]
        sira = self.kuyruk(urunler(outdoor__cadir=3, outdoor__matara=3), pool=pool)
        self.assertEqual(sira[0]["slug"], "yilbasi-hediyesi-matara")
        self.assertEqual(sira[0]["title"], "Yılbaşı Hediyesi Matara Rehberi")
        self.assertEqual(sira[0]["oncelik"], 1)
        self.assertIn("kamp çadırı nasıl seçilir", {k.get("sorgu") for k in sira[1:]})

    def test_uygun_havuz_konusu_kuyrukta_one_gelir(self):
        pool = [havuz_kaydi("kamp çadırı nasıl seçilir", "outdoor", "cadir", tip="ticari")]
        sira = self.kuyruk(urunler(outdoor__cadir=3), pool=pool)
        self.assertEqual(sira[0]["sorgu"], "kamp çadırı nasıl seçilir")
        self.assertEqual(sira[0]["kaynak"], "havuz")

    def test_main_konulari_gercek_alt_kategoriden_sonra(self):
        products = urunler(outdoor__cadir=3, outdoor__matara=3)
        products["outdoor"]["_main"] = [urun("ana-1"), urun("ana-2"), urun("ana-3")]
        sira = self.kuyruk(products)
        self.assertNotEqual(sira[0]["sub"], "_main")
        self.assertNotEqual(sira[1]["sub"], "_main")
        self.assertIn("_main", {k["sub"] for k in sira})

    def test_farkli_nasil_sorusu_kuyrukta_kalir(self):
        pool = [
            havuz_kaydi("çadır nasıl kurulur", "outdoor", "cadir", tip="nasil_yapilir"),
            havuz_kaydi("çadır nasıl sökülür", "outdoor", "cadir", tip="nasil_yapilir"),
        ]
        rapor = {}
        sira = self.kuyruk(urunler(outdoor__cadir=3), pool=pool, rapor=rapor)
        sorgular = [k.get("sorgu") for k in sira]
        self.assertIn("çadır nasıl kurulur", sorgular)
        self.assertIn("çadır nasıl sökülür", sorgular)
        self.assertEqual(rapor.get("benzer", 0), 0)

    def test_ayni_soru_yayinlanmis_baslikla_elenir(self):
        metin = """---
title: Çadır Nasıl Kurulur?
category: outdoor
subcategory: cadir
---
"""
        with open(os.path.join(self.articles, "cadir-nasil-kurulur.md"), "w", encoding="utf-8") as f:
            f.write(metin)
        pool = [
            havuz_kaydi("çadır nasıl kurulur", "outdoor", "cadir", tip="nasil_yapilir"),
            havuz_kaydi("çadır nasıl sökülür", "outdoor", "cadir", tip="nasil_yapilir"),
        ]
        rapor = {}
        sira = self.kuyruk(urunler(outdoor__cadir=3), pool=pool, rapor=rapor)
        sorgular = [k.get("sorgu") for k in sira]
        self.assertNotIn("çadır nasıl kurulur", sorgular)
        self.assertIn("çadır nasıl sökülür", sorgular)
        self.assertGreaterEqual(rapor.get("benzer", 0), 1)

    def test_bozuk_baslik_kuyruga_girmez(self):
        pool = [
            havuz_kaydi("çadır modeli ai", "outdoor", "cadir", tip="ticari"),
            havuz_kaydi("çadır seti adı", "outdoor", "cadir", tip="nasil_yapilir"),
            havuz_kaydi("çadır nasıl kurulur", "outdoor", "cadir", tip="nasil_yapilir"),
        ]
        rapor = {}
        sira = self.kuyruk(urunler(outdoor__cadir=3), pool=pool, rapor=rapor)
        sorgular = {k.get("sorgu") for k in sira}
        basliklar = {k.get("title") for k in sira}
        self.assertNotIn("çadır modeli ai", sorgular)
        self.assertNotIn("çadır seti adı", sorgular)
        self.assertNotIn("Çadır modeli ai", basliklar)
        self.assertNotIn("Çadır seti adı", basliklar)
        self.assertIn("çadır nasıl kurulur", sorgular)
        self.assertGreaterEqual(rapor.get("bozuk_baslik", 0), 2)

    def test_ayni_baslangic_sablonu_yayinlanmis_baslikla_elenir(self):
        metin = """---
title: "Kamp Çadırı Başlangıç Seti: Direk, Taban ve Rüzgar"
category: outdoor
subcategory: cadir
---
"""
        with open(os.path.join(self.articles, "cadir-baslangic.md"), "w", encoding="utf-8") as f:
            f.write(metin)
        rapor = {}
        sira = self.kuyruk(urunler(outdoor__cadir=3), rapor=rapor)
        basliklar = [k.get("title") for k in sira]
        self.assertFalse(any("Başlangıç Seti: İlk Alınacaklar" in (b or "") for b in basliklar))
        self.assertTrue(any("Yeni Başlayanlar Rehberi" in (b or "") for b in basliklar))
        self.assertGreaterEqual(rapor.get("benzer", 0), 1)

    def test_baslik_bozuk_kurallari(self):
        self.assertEqual(otomatik.baslik_bozuk("dj seti başlangıç"), "kucuk-harf")
        self.assertEqual(otomatik.baslik_bozuk("Kısa"), "kisa")
        self.assertEqual(otomatik.baslik_bozuk("Lego model ai"), "artefakt")
        self.assertEqual(otomatik.baslik_bozuk("Dj seti adı"), "artefakt")
        self.assertIsNone(otomatik.baslik_bozuk("Çadır Nasıl Kurulur?"))

    def test_havuza_yeni_sorgu_eklenir_eski_korunur(self):
        eski = [{"sorgu": "Kamp Ateşi", "kategori": "outdoor", "alt": "kampcilik",
                 "tip_onerisi": "bilgi", "h1": "Kamp Ateşi"}]
        yeni = [
            {"sorgu": "kamp ateşi", "kategori": "outdoor", "alt": "kampcilik", "tip_onerisi": None},
            {"sorgu": "çadır nasıl kurulur", "kategori": "outdoor", "alt": "cadir",
             "tip_onerisi": "nasil_yapilir"},
        ]
        birlesik, ek = konu_kesfet.havuza_ekle(eski, yeni)
        self.assertEqual(ek, 1)
        self.assertEqual(len(birlesik), 2)
        self.assertEqual(birlesik[0]["h1"], "Kamp Ateşi")
        self.assertEqual(birlesik[1]["sorgu"], "çadır nasıl kurulur")

    def test_kuyruk_deterministik(self):
        pool = [
            havuz_kaydi("kamp çadırı nasıl seçilir", "outdoor", "cadir", tip="ticari"),
            havuz_kaydi("matara bakım rehberi", "outdoor", "matara", tip="rehber"),
        ]
        products = urunler(outdoor__cadir=3, outdoor__matara=3, muzik__gitar=3)
        ilk = self.kuyruk(products, pool=pool)
        ikinci = self.kuyruk(products, pool=pool)
        self.assertEqual([k["key"] for k in ilk], [k["key"] for k in ikinci])


if __name__ == "__main__":
    unittest.main()
