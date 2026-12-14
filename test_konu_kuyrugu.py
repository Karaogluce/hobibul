"""Konu kuyruğu: elle eklenen bilgi konuları, kategori eşleme ve uyarılar.

Ağ yok; Gemini çağrılmaz. Seçim fonksiyonları doğrudan denenir.
"""
import unittest
from datetime import datetime, timezone

import otomatik


def _kelimeler(text):
    return otomatik._baslik_kelimeleri(text)


class BilgiTipiTest(unittest.TestCase):
    def test_bilgi_tipi_urun_istemez(self):
        self.assertEqual(otomatik._gerekli_urun("bilgi"), 0)
        self.assertEqual(otomatik.TIPLER["bilgi"]["hedef"], 1000)
        self.assertEqual(otomatik.TIPLER["bilgi"]["taban"], 800)
        self.assertEqual(otomatik._yayin_tabani("bilgi"), 800)
        self.assertEqual(otomatik._yayin_tabani("rehber"), otomatik.DUZENLI_TABAN)
        self.assertEqual(otomatik._yayin_tabani("talep"), 1500)

    def test_bilgi_tipi_linksiz_gecer_urun_linki_reddedilir(self):
        self.assertIsNone(otomatik._link_hatasi("düz metin", "bilgi", []))
        self.assertEqual(
            otomatik._link_hatasi("[Satın Al](aff://a)", "bilgi", []),
            "bilgi yazısında ürün linki olmaz")
        self.assertEqual(
            otomatik._link_hatasi("düz metin", "sss", [{"id": "a"}, {"id": "b"}]),
            "en az 2 ürün linki yok")

    def test_bilgi_promptu_urun_ve_aff_istemez(self):
        t = dict(
            title="Robotik Kodlamaya Başlarken İlk Proje Fikirleri", tip="bilgi",
            cat="teknoloji", cat_name="Teknoloji", sub="robotik",
            sub_name="Robotik & Kodlama")
        metin = otomatik.build_prompt(t, [], ["robotik kodlama ilk proje"], "rehber")
        self.assertIn("ÜRÜN KURALI", metin)
        self.assertIn("Ürün, marka veya model adı yazma", metin)
        self.assertNotIn("[Satın Al:", metin)
        self.assertIn("[Robotik & Kodlama](/kategori/teknoloji/robotik/)", metin)
        self.assertIn("En az 800 kelime yaz", metin)
        self.assertIn("Yaklaşık 1000 kelime hedefle", metin)

    def test_bilgi_duzenleme_promptu_urun_eklemez(self):
        metin = otomatik.edit_prompt("## Başlık\n\nMetin.", [], "rehber", 1000)
        self.assertIn("Bu yazıda ürün, marka, model ve fiyat geçmemeli", metin)
        self.assertIn("aff:// linki ekleme", metin)


class HavuzTest(unittest.TestCase):
    def test_en_az_altmis_bilgi_konusu_ve_kategori_dagilimi(self):
        bilgi = [e for e in otomatik.load_pool()
                 if e.get("tip_onerisi") == "bilgi" and otomatik._havuz_uygun(e)]
        self.assertGreaterEqual(len(bilgi), 60)
        kategoriler = {e.get("kategori") for e in bilgi}
        self.assertEqual(len(kategoriler), 14)
        for e in bilgi:
            self.assertTrue(str(e.get("h1") or "").strip(), e.get("sorgu"))
            self.assertIsNone(otomatik.baslik_bozuk(e["h1"]), e["h1"])

    def test_kuyruk_alti_ayri_kategori_verir(self):
        products = otomatik.ym.load("products.json")
        cats = otomatik.ym.load("categories.json")
        kuyruk = otomatik.topic_queue(products, cats)
        bilgi = [t for t in kuyruk if t.get("tip") == "bilgi"]
        self.assertGreaterEqual(len(bilgi), 60)
        secim = otomatik.sec_cesitli(
            kuyruk, 6, set(), {}, {}, set(), bugun="2026-11-19", son_alt={})
        self.assertEqual(len(secim), 6)
        self.assertEqual(len({t["cat"] for t in secim}), 6)

    def test_secilebilir_kuyruk_birkaç_gunluk(self):
        products = otomatik.ym.load("products.json")
        cats = otomatik.ym.load("categories.json")
        kuyruk = otomatik.secilebilir_kuyruk(
            products, cats, otomatik.load_log(), "2026-12-14")
        self.assertGreaterEqual(len(kuyruk), otomatik.GUNLUK_HEDEF * 4)
        self.assertGreaterEqual(len({t["cat"] for t in kuyruk}), 6)

    def test_benzer_baslik_gercek_kopyayi_eler_farkli_konuyu_birakir(self):
        mevcut = [_kelimeler("Kamp Ekipmanı Alırken Yapılan 7 Hata ve Nasıl Kaçınılır")]
        ayni = _kelimeler("Kamp Ekipmanı Alırken Yapılan 7 Hata ve Nasıl Kaçınılır")
        farkli = _kelimeler("Kamp Ateşi Güvenli Yakma İçin Hatalar")
        self.assertTrue(otomatik._baslik_cakisiyor(ayni, mevcut, "Kampçılık"))
        self.assertFalse(otomatik._baslik_cakisiyor(farkli, mevcut, "Kampçılık"))

        serbest = [_kelimeler("Kamp Ateşi Nasıl Yakılır?")]
        self.assertTrue(otomatik._baslik_cakisiyor(
            _kelimeler("Kamp Ateşi Nasıl Yakılır?"), serbest, "Kampçılık"))
        self.assertFalse(otomatik._baslik_cakisiyor(
            _kelimeler("Kamp Ocağında Güvenli Yemek"), serbest, "Kampçılık"))


class KategoriEslemeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cats = otomatik.ym.load("categories.json")

    def test_robotik_sorgusu_hobi_elektronigine_gider(self):
        eslesen = otomatik.kategori_eslestir("robotik kodlama robotu", self.cats, None)
        self.assertEqual(eslesen[:2], ("teknoloji", "robotik"))

    def test_evde_spor_sorgusu_evde_fitness(self):
        eslesen = otomatik.kategori_eslestir("evde spor için gerekli malzemeler", self.cats, None)
        self.assertEqual(eslesen[:2], ("spor-fitness", "evde-fitness"))

    def test_cadir_sorgusu_outdoor_kampcilik(self):
        eslesen = otomatik.kategori_eslestir("en iyi çadır markaları", self.cats, None)
        self.assertEqual(eslesen[:2], ("outdoor", "kampcilik"))

    def test_ticari_sorgu_urunsuz_bilgiye_cevrilmez(self):
        self.assertTrue(otomatik._ticari_talep("en iyi çadır markaları"))
        self.assertTrue(otomatik._ticari_talep(
            "hobi dünyasında en iyi koleksiyon ürünlerini nereden bulabilirim"))
        self.assertFalse(otomatik._ticari_talep("robotik kodlama robotu"))
        self.assertFalse(otomatik._ticari_talep("evde spor için gerekli malzemeler"))


class KuyrukUyariTest(unittest.TestCase):
    def test_esik_altinda_uyari_yok_ustunde_var(self):
        esik = otomatik.KUYRUK_UYARI_ESIGI
        self.assertGreaterEqual(esik, otomatik.GUNLUK_HEDEF * 4)
        self.assertEqual(otomatik.kuyruk_uyarilari(esik), [])
        uyari = otomatik.kuyruk_uyarilari(esik - 1)[0]
        self.assertTrue(uyari.startswith("::warning::"))
        self.assertIn("azaldı", uyari)

    def test_bos_kuyruk_ayri_uyari(self):
        bos = otomatik.kuyruk_uyarilari(0)[0]
        self.assertTrue(bos.startswith("::error::"))
        self.assertIn("boş", bos)

    def test_eski_kisa_yeni_tabanin_ustundeyse_ret_sayilmaz(self):
        log = {"atlanan": [
            {"anahtar": "bilgi:outdoor:kamp:a", "neden": "kısa (850 kelime, güvenlik tabanı 1000)"},
            {"anahtar": "bilgi:outdoor:kamp:a", "neden": "kısa (820 kelime, güvenlik tabanı 1000)"},
            {"anahtar": "bilgi:outdoor:kamp:b", "neden": "kısa (640 kelime, güvenlik tabanı 1000)"},
            {"anahtar": "bilgi:outdoor:kamp:b", "neden": "kısa (700 kelime, güvenlik tabanı 1000)"},
            {"anahtar": "bilgi:outdoor:kamp:b", "neden": "kısa (750 kelime, güvenlik tabanı 1000)"},
            {"anahtar": "rehber:muzik:gitar:c", "neden": "kısa (900 kelime, güvenlik tabanı 1000)"},
        ]}
        fails = otomatik.ret_sayaclari(log)
        self.assertNotIn("bilgi:outdoor:kamp:a", fails)
        self.assertEqual(fails["bilgi:outdoor:kamp:b"], 3)
        self.assertEqual(fails["rehber:muzik:gitar:c"], 1)

    def test_bos_kuyruk_ve_gun_sonu_kirmizi(self):
        aksam = datetime(2026, 12, 14, 20, 30, tzinfo=timezone.utc)  # 23:30 İstanbul
        ogle = datetime(2026, 12, 14, 12, 0, tzinfo=timezone.utc)    # 15:00 İstanbul
        self.assertTrue(otomatik.gun_sonu_mu(aksam))
        self.assertFalse(otomatik.gun_sonu_mu(ogle))
        self.assertEqual(otomatik.yayin_cikis_kodu(0, 6, ogle), 1)
        self.assertEqual(otomatik.yayin_cikis_kodu(12, 0, ogle), 0)
        self.assertEqual(otomatik.yayin_cikis_kodu(12, 0, aksam), 1)
        self.assertEqual(otomatik.yayin_cikis_kodu(12, 6, aksam), 0)


if __name__ == "__main__":
    unittest.main()
