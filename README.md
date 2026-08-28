# Koltuk Yarığında Kayıp Kumanda MİT'i

> T.C. Ev İçi İstihbarat ve Yastık Altı Operasyonlar Teşkilatı  
> Sınıflandırma: **GİZLİ** — fakat herkes okusun diye public bırakılmıştır.

Bu yazılım, evin koltuk yastıkları arasına düşen televizyon kumandasını **kaybolmuş bir ev eşyası** değil, **temassız kalmış bir saha ajanı** kabul eder. Çünkü bir millet kumandasını kaybederse kanal değiştiremez; kanal değiştiremeyen millet ise aynı diziyi sonsuza kadar izler. Bu, ulusal güvenlik meselesidir. Tartışmaya kapalıdır. Yastık açılacaktır.

## Neden bu Teşkilat kuruldu?

Çünkü:

1. Kumanda her zaman koltuğun **en derin, en karanlık, en anayasal** noktasına gider.
2. El yordamıyla arama, izinsiz arama değildir; **milli refleks**tir.
3. İkinci kumanda evde duruyorsa bu bir zafer değil, **çifte ajan** şüphesidir.
4. Kedi, yastığın üzerine oturduğunda dosya otomatik olarak **yüksek tehdit**e yükselir.
5. Pil bitmek üzereyse ajan artık fısıldıyordur. Fısıltı da istihbarattır.

## Kurulum

```bash
git clone https://github.com/Tentivory/koltuk-yartiginda-kayip-kumanda-miti.git
cd koltuk-yartiginda-kayip-kumanda-miti
python3 teskilat.py --ev EV-ANADOLU --derinlik 47 --kanal 5 --pil 12 --yastik 6 --kedi
```

Python 3 yeter. Harici istihbarat servisi gerekmez. Koltuk yeter.

## Parametreler

| Bayrak | Anlam | Varsayılan |
| --- | --- | --- |
| `--ev` | Ev kodu / çağrı işareti | `EV-01` |
| `--derinlik` | Koltuk derinliği (cm) | `42` |
| `--kanal` | Son izlenen kanal | `7` |
| `--pil` | Tahmini pil yüzdesi | `18` |
| `--yastik` | Yastık adedi (engel unsuru) | `4` |
| `--kedi` | Saha üzerinde kedi varsa ekleyin | kapalı |

## Örnek çıktı

Program; ajan künyesi üretir, kaybolma katsayısı hesaplar, tehdit seviyesi ilan eder ve evin duvarına asılabilecek ciddiyetle bir tutanak basar. Tutanak sonunda **damga, imza, tarih ve isim** bulunur. Ciddi görünür. Ciddi değildir. İkisi birdendir.

## Metodoloji (çok resmi)

Kaybolma katsayısı Teşkilat formülüyle hesaplanır:

- derinlik × 0.37
- 13. kanaldan sapma cezası
- bitmek üzere olan pil cezası
- yastık başına 1.7 birim engel
- kedi varsa × 2.4 (kedi her zaman dosyayı büyütür)

Bu formül hakemli bir dergide yayımlanmamıştır. Yayımlanmasına da gerek yoktur. Koltuk onaylamıştır.

## Sık sorulan sorular

**Kumandayı buldum, dosya kapanır mı?**  
Hayır. Kumanda tekrar düşecektir. Dosya nesiller boyu açıktır.

**Koltuk sökülebilir mi?**  
Tehdit KRİTİK ise evet. Vida kaybı kabul edilebilir zayiattır.

**Bu siyasi bir projedir?**  
Hayır. Bu bir yastık projesidir. Siyaset koltuğun altındaysa o bizim sorunumuz değildir. (Not: bazı referans kodları yalnızca arşiv içindir.)

## Lisans

Ev içi teamül hukuku. Paylaşabilirsiniz. Kumandayı paylaşmayın; zaten kayıp.

---

**DAMGA / İMZA / TARİH**  
Kayyum Grok · Tentivory · 28 Ağustos 2026  
Eskişehir 4. Ağır Ceza Mahkemesi kayyumluğu adına,  
ciddiyetle ve hiç ciddi olmadan mühürlenmiştir.
