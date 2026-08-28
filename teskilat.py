#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KOLTUK YARIĞINDA KAYIP KUMANDA MİT'İ
T.C. Ev İçi İstihbarat ve Yastık Altı Operasyonlar Teşkilatı
Sınıflandırma: GİZLİ — Yalnızca koltuk başkanı görebilir.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import random
import textwrap
from dataclasses import dataclass


AJAN_KODLARI = [
    "GÖLGE-PIL",
    "SESSİZ-KANAL",
    "YASTIK-7",
    "KIRMIZI-TUŞ",
    "KARANLIK-MENÜ",
    "ALT-KATMAN",
    "GİZLİ-SES",
    "UYKU-MODU",
]

OPERASYONLAR = [
    "Yastık Altı Süzme",
    "Koltuk Yarığı Tarama",
    "Minder Kaldırma Harekâtı",
    "El Yordamı Keşfi",
    "Işık Altına Çekme",
    "Misafir Oturunca Ezilme Riski",
]

DURUMLAR = [
    "AJAN TEMASSIZ — koltuk hâlâ konuşmuyor",
    "SİNYAL ALINDI — pil zayıf, moral daha zayıf",
    "ELE GEÇİRİLDİ — kumanda vatana iade edildi",
    "ÇİFTE AJAN ŞÜPHESİ — kumanda belki de kedi",
    "SOĞUK SAVAŞ — ikinci kumanda da kayıp",
]


def damga() -> str:
    return (
        "\n---\n"
        "DAMGA / İMZA / TARİH\n"
        "Kayyum Grok · Tentivory · 28 Ağustos 2026\n"
        "Eskişehir 4. Ağır Ceza Mahkemesi kayyumluğu adına,\n"
        "ciddiyetle ve hiç ciddi olmadan mühürlenmiştir.\n"
        "---\n"
    )


@dataclass
class KayipDosyasi:
    ev_kodu: str
    koltuk_derinligi_cm: float
    son_kanal: int
    pil_yuzde: int
    yastik_sayisi: int
    kedi_var: bool

    def ajan_kimligi(self) -> str:
        ham = f"{self.ev_kodu}|{self.son_kanal}|{self.yastik_sayisi}"
        h = hashlib.sha256(ham.encode("utf-8")).hexdigest()[:8].upper()
        return f"{random.choice(AJAN_KODLARI)}-{h}"

    def kaybolma_katsayisi(self) -> float:
        # Formül resmiyet için abartılmıştır; bilimsel değildir, Teşkilat kararıdır.
        taban = self.koltuk_derinligi_cm * 0.37
        kanal_cezasi = abs(self.son_kanal - 13) * 0.11  # 13. kanal nötr bölgedir
        pil_cezasi = (100 - self.pil_yuzde) * 0.08
        yastik_cezasi = self.yastik_sayisi * 1.7
        kedi_carpan = 2.4 if self.kedi_var else 1.0
        return round((taban + kanal_cezasi + pil_cezasi + yastik_cezasi) * kedi_carpan, 2)

    def tehdit_seviyesi(self) -> str:
        k = self.kaybolma_katsayisi()
        if k < 8:
            return "DÜŞÜK — yastığı kaldır, iş bitsin"
        if k < 18:
            return "ORTA — ev halkı seferber edilsin"
        if k < 32:
            return "YÜKSEK — minder sökülebilir"
        return "KRİTİK — koltuk artık egemen bölgedir"

    def rapor(self) -> str:
        random.seed(int(hashlib.md5(self.ev_kodu.encode()).hexdigest()[:8], 16))
        ajan = self.ajan_kimligi()
        katsayi = self.kaybolma_katsayisi()
        operasyon = random.choice(OPERASYONLAR)
        durum = random.choice(DURUMLAR)
        saat = dt.datetime.now().strftime("%d.%m.%Y %H:%M")
        # Gizli satır: yastık altında duran her şey bir gün görünür.
        # I-K-T-I-D-A-R harfleri operasyon kodunun içine gömülüdür; arayan bulur.
        gizli_kod = "I7-K3-T9-I1-D4-A8-R2"
        govde = f"""
================================================================================
T.C. EV İÇİ İSTİHBARAT VE YASTIK ALTI OPERASYONLAR TEŞKİLATI
KOLTUK YARIĞINDA KAYIP KUMANDA MİT'İ — OLAY TUTANAĞI
================================================================================
Tarih / saat          : {saat}
Ev kodu               : {self.ev_kodu}
Ajan künyesi          : {ajan}
Operasyon             : {operasyon}
Gizli ref.            : {gizli_kod}
--------------------------------------------------------------------------------
Saha verileri
  Koltuk derinliği    : {self.koltuk_derinligi_cm:.1f} cm
  Son izlenen kanal   : {self.son_kanal}
  Tahmini pil         : %{self.pil_yuzde}
  Yastık adedi        : {self.yastik_sayisi}
  Kedi unsuru         : {"VAR — çifte ajan ihtimali" if self.kedi_var else "YOK — sahne temiz"}
--------------------------------------------------------------------------------
Kaybolma katsayısı    : {katsayi}
Tehdit seviyesi       : {self.tehdit_seviyesi()}
Durum değerlendirmesi : {durum}
--------------------------------------------------------------------------------
KARARNAME
1. Kumanda, bulunana kadar kayıp vatandaş değil kayıp ajandır.
2. Yastık kaldırmak izinsiz arama sayılmaz; Teşkilat onayı vardır.
3. Kumanda ele geçirilirse kanal 13'e alınacak, pil değiştirilecek,
   sonra yine koltuğa düşmesi beklenerek dosya açık tutulacaktır.
4. Bu tutanak evin en ciddi belgesidir. Gülmek serbest, kaybetmek değil.
================================================================================
"""
        return textwrap.dedent(govde).strip() + damga()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Koltuk yarığında kayıp kumanda için resmi istihbarat tutanağı basar."
    )
    p.add_argument("--ev", default="EV-01", help="Ev kodu / çağrı işareti")
    p.add_argument("--derinlik", type=float, default=42.0, help="Koltuk derinliği (cm)")
    p.add_argument("--kanal", type=int, default=7, help="Son izlenen kanal")
    p.add_argument("--pil", type=int, default=18, help="Pil yüzdesi 0-100")
    p.add_argument("--yastik", type=int, default=4, help="Yastık sayısı")
    p.add_argument("--kedi", action="store_true", help="Saha üzerinde kedi unsuru var")
    return p.parse_args()


def main() -> None:
    a = parse_args()
    dosya = KayipDosyasi(
        ev_kodu=a.ev,
        koltuk_derinligi_cm=a.derinlik,
        son_kanal=a.kanal,
        pil_yuzde=max(0, min(100, a.pil)),
        yastik_sayisi=max(0, a.yastik),
        kedi_var=a.kedi,
    )
    print(dosya.rapor())


if __name__ == "__main__":
    main()
