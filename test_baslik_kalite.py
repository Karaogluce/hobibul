"""Doğal başlık, kısaltma ve bozuk sorgu eleği. Ağ yok; Gemini taklit edilir."""
import unittest
from unittest import mock

import otomatik


class SorguElekTest(unittest.TestCase):
    def test_konu_disi_ve_eksik_sorgular_elenir(self):
        self.assertEqual(otomatik.sorgu_bozuk("para pul sezen aksu"), "konu-disi")
        self.assertIsNone(otomatik.sorgu_bozuk(
            "Pul & Para Başlangıç Seti: İlk Alınacaklar (2026)"))
        self.assertEqual(otomatik.sorgu_bozuk("fotoğrafçılık atama puanları"), "konu-disi")
        self.assertEqual(otomatik.sorgu_bozuk("oyun modlama ihlali"), "konu-disi")
        self.assertEqual(otomatik.sorgu_bozuk("barista kahve boykot mu"), "konu-disi")
        self.assertEqual(otomatik.sorgu_bozuk("masa oyunu al"), "eksik")
        self.assertEqual(otomatik.sorgu_bozuk("dağcılık malzemeleri isimleri"), "eksik")
        self.assertEqual(otomatik.sorgu_bozuk("kart oyunları adları"), "eksik")
        self.assertEqual(otomatik.sorgu_bozuk("lego model ai"), "eksik")

    def test_marka_model_ve_yabanci_elenir(self):
        self.assertEqual(otomatik.sorgu_bozuk("sırt çantası adidas"), "marka")
        self.assertEqual(otomatik.sorgu_bozuk("dj seti dwg"), "marka")
        self.assertIn(otomatik.sorgu_bozuk("mangal bbq a6"), ("marka", "anlamsiz"))
        self.assertIn(otomatik.sorgu_bozuk("teleskop astronomi f36050"), ("marka", "anlamsiz"))
        self.assertEqual(otomatik.sorgu_bozuk("mangal bbq grill"), "anlamsiz")
        self.assertEqual(otomatik.sorgu_bozuk("teleskop astronomi harga"), "anlamsiz")
        self.assertIn(otomatik.sorgu_bozuk("ekmek arası pasta"), ("anlamsiz", "konu-disi"))
        self.assertEqual(otomatik.sorgu_bozuk("ekmek pasta tatli ari firin"), "anlamsiz")
        self.assertEqual(otomatik.sorgu_bozuk("teleskop astronomi fizik"), "anlamsiz")

    def test_aksan_duzeltmesi_anlamli_sorguyu_birakir(self):
        self.assertIsNone(otomatik.sorgu_bozuk("barista kahve cekirdegi"))
        self.assertEqual(
            otomatik.baslik_kur("barista kahve cekirdegi"),
            "Barista Kahve Çekirdeği")
        self.assertEqual(otomatik.baslik_kur("mum yapimi resimli anlatim"), "Mum Yapımı Resimli Anlatım")

    def test_kisaltma_buyuk_harf(self):
        self.assertEqual(otomatik.baslik_kur("dj seti başlangıç"), "DJ Seti Başlangıç")
        self.assertEqual(otomatik.baslik_kisalt("Mangal Bbq Sosu"), "Mangal BBQ Sosu")
        self.assertEqual(otomatik.baslik_kur("3d yazıcı ilk katman"), "3D Yazıcı İlk Katman")
        self.assertIsNone(otomatik.sorgu_bozuk("mangal bbq sosu"))

    def test_kus_konmaz_kus_bakimina_dusmez(self):
        self.assertEqual(
            otomatik.kategori_uyumsuz("kuş konmaz cicegi bakimi", "evcil-hayvan", "kus-bakimi"),
            "kategori")
        self.assertIsNone(
            otomatik.kategori_uyumsuz("kuş kafesi bakımı", "evcil-hayvan", "kus-bakimi"))
        self.assertIsNone(
            otomatik.kategori_uyumsuz("orkide bakımı", "bahce-bitki", "ev-bitkileri"))

    def test_baslik_bozuk_yeni_kurallar(self):
        self.assertEqual(otomatik.baslik_bozuk("Masa Oyunu Al"), "eksik")
        self.assertEqual(otomatik.baslik_bozuk("Sırt Çantası Adidas"), "marka")
        self.assertEqual(otomatik.baslik_bozuk("Mangal BBQ Grill"), "anlamsiz")
        self.assertIsNone(otomatik.baslik_bozuk("Çadır Nasıl Kurulur?"))
        self.assertIsNone(otomatik.baslik_bozuk("DJ Seti Başlangıç"))

    def test_elle_baslik_otomatik_sayilmaz(self):
        elle = {
            "sorgu": "kamp ateşi nasıl yakılır",
            "h1": "Kamp Ateşi Nasıl Yakılır? Başlangıç İçin Güvenli Yöntem",
            "title": "Kamp Ateşi Nasıl Yakılır? Başlangıç İçin Güvenli Yöntem",
            "siniflandirma": {"neden": "elle eklendi (2026-11-19)", "durum": "uygun", "tip": "bilgi"},
        }
        self.assertTrue(otomatik.elle_baslik_mi(elle))
        self.assertTrue(otomatik.baslik_korunur(elle))
        self.assertFalse(otomatik.baslik_otomatik_mi(elle["h1"], elle["sorgu"]))
        otomatik_taslak = {
            "sorgu": "kampçılık için gerekli malzemeler",
            "title": "Kampçılık İçin Gerekli Malzemeler",
        }
        self.assertTrue(otomatik.baslik_otomatik_mi(otomatik_taslak["title"], otomatik_taslak["sorgu"]))
        self.assertFalse(otomatik.baslik_korunur(otomatik_taslak))


class GeminiBaslikTest(unittest.TestCase):
    def test_ayikla_h1_ve_meta(self):
        raw = "H1: Çadır Nasıl Kurulur? İlk Kamp İçin Kontrol\nMETA: Çadır Kurulumu: İlk Kamp Rehberi\n"
        h1, meta = otomatik.baslik_ayikla(raw)
        self.assertEqual(h1, "Çadır Nasıl Kurulur? İlk Kamp İçin Kontrol")
        self.assertEqual(meta, "Çadır Kurulumu: İlk Kamp Rehberi")

    def test_aday_elenir_ve_kabul_edilir(self):
        sorgu = "çadır nasıl kurulur"
        iyi = "Çadır Nasıl Kurulur? İlk Kamp İçin Güvenli Sıra"
        self.assertGreaterEqual(len(iyi), 36)
        self.assertIsNone(otomatik.baslik_aday_kabul(
            iyi, "Çadır Kurulumu: İlk Kamp İçin Sıra", sorgu, [], "Kamp"))
        self.assertEqual(otomatik.baslik_aday_kabul("Kısa", "Kısa başlık", sorgu), "bozuk")
        self.assertEqual(
            otomatik.baslik_aday_kabul("İnanılmaz çadır sırrı kaçırma hemen al", "meta", sorgu),
            "bozuk")
        self.assertEqual(
            otomatik.baslik_aday_kabul(
                "Cadir Nasil Kurulur Ilk Kamp Icin Pratik Sirasi",
                "Cadir kurulumu ilk kamp", sorgu),
            "turkce")

    def test_gemini_elle_basligi_degistirmez(self):
        t = {
            "title": "Kamp Ateşi Nasıl Yakılır? Başlangıç İçin Güvenli Yöntem",
            "sorgu": "kamp ateşi nasıl yakılır",
            "slug": "kamp-atesi-nasil-yakilir-baslangic-icin-guvenli-yontem",
            "elle_baslik": True,
            "cat_name": "Outdoor",
            "sub_name": "Kampçılık",
        }
        def patlat(*_a, **_k):
            raise AssertionError("elle başlıkta Gemini çağrılmamalı")
        with mock.patch.object(otomatik, "_gemini", patlat):
            otomatik.basligi_hazirla(t, "anahtar", ["model"], [0], [])
        self.assertEqual(t["title"], "Kamp Ateşi Nasıl Yakılır? Başlangıç İçin Güvenli Yöntem")
        self.assertEqual(t["slug"], "kamp-atesi-nasil-yakilir-baslangic-icin-guvenli-yontem")

    def test_gemini_basligi_yazar_slug_bosssa_gunceller(self):
        t = {
            "title": "Çadır Nasıl Kurulur",
            "sorgu": "çadır nasıl kurulur",
            "cat": "outdoor",
            "sub": "kampcilik",
            "sub_name": "Kampçılık",
            "cat_name": "Outdoor",
            "sorgu_slug": "cadir-nasil-kurulur",
        }
        yanit = (
            "H1: Çadır Nasıl Kurulur? İlk Kamp İçin Güvenli Sıra\n"
            "META: Çadır Kurulumu: İlk Kamp İçin Sıra\n"
        )
        with mock.patch.object(otomatik, "_gemini", return_value=yanit):
            with mock.patch.object(otomatik, "_slug_dosyasi_var", return_value=False):
                otomatik.basligi_hazirla(t, "anahtar", ["model"], [0], [])
        self.assertEqual(t["title"], "Çadır Nasıl Kurulur? İlk Kamp İçin Güvenli Sıra")
        self.assertEqual(t["meta_title"], "Çadır Kurulumu: İlk Kamp İçin Sıra")
        self.assertTrue(t["slug"])
        self.assertNotEqual(t["slug"], "")

    def test_dolu_slug_yayindaki_dosyayi_ezmez(self):
        t = {
            "title": "Çadır Nasıl Kurulur",
            "sorgu": "çadır nasıl kurulur",
            "slug": "cadir-nasil-kurulur",
            "sub_name": "Kampçılık",
        }
        yanit = (
            "H1: Çadır Nasıl Kurulur? İlk Kamp İçin Güvenli Sıra\n"
            "META: Çadır Kurulumu: İlk Kamp İçin Sıra\n"
        )
        def dolu(slug):
            return slug == "cadir-nasil-kurulur"
        with mock.patch.object(otomatik, "_gemini", return_value=yanit):
            with mock.patch.object(otomatik, "_slug_dosyasi_var", side_effect=dolu):
                otomatik.basligi_hazirla(t, "anahtar", ["model"], [0], [])
        self.assertEqual(t["title"], "Çadır Nasıl Kurulur")
        self.assertEqual(t["slug"], "cadir-nasil-kurulur")

    def test_prompt_hedef_araligi_soyler(self):
        t = {"sorgu": "çadır nasıl kurulur", "title": "Çadır Nasıl Kurulur",
             "cat_name": "Outdoor", "sub_name": "Kampçılık"}
        metin = otomatik.baslik_prompt(t)
        self.assertIn("45-65", metin)
        self.assertIn("çadır nasıl kurulur", metin)
        self.assertIn("META", metin)
        self.assertNotIn("aff://", metin)


class ElleKuyrukTest(unittest.TestCase):
    def test_elle_baslik_ayni_tazelikte_one_gecer(self):
        elle = {"cat": "outdoor", "sub": "kampcilik", "elle_baslik": True}
        otomatik_konu = {"cat": "outdoor", "sub": "kampcilik"}
        skor_elle = otomatik._cesit_skor(elle, {}, {}, set(), 0)
        skor_oto = otomatik._cesit_skor(otomatik_konu, {}, {}, set(), 0)
        self.assertLess(skor_elle, skor_oto)


if __name__ == "__main__":
    unittest.main()
