# Arama ve raporlar

Arama işlevi kullanıcıların rezervasyonları bulmasına yardımcı olur. Raporlar seçilen tarih aralığı için yapılandırılmış sonuçlar sunar ve dışa aktarılabilir.

## Ara

Bir rezervasyon başlığının, açıklamasının, oluşturucusunun veya diğer indekslenmiş alanın bir kısmını bildiğinizde aramayı kullanın. Sonuçlar sayfalandırılmıştır; varsayılan sayfa boyutu `$search["count"]` tarafından kontrol edilir.

Özel alanlar ve rezervasyon detayları erişim kontrolüne tabi olmaya devam etmektedir.

## Raporlar

Raporlar şu şekilde filtrelenebilir:

- tarih aralığı;
- alan veya oda;
- rezervasyon türü;
- yaratıcı;
- açıklama veya diğer rezervasyon alanları; ve
- Veritabanına özel alanlar eklendi.

MRBS 1.13.3'de varsayılan rapor süresi 60 gündür.

## İhracat

Rapora ve kurulum yapılandırmasına bağlı olarak sonuçlar CSV, elektronik tablo veya desteklenen diğer formatlarda indirilebilir.

Takvim girişleri aynı zamanda iCalendar verileri olarak da dışa aktarılabilir. Bu, takvim istemcileri ve diğer planlama sistemleriyle alışveriş için tasarlanmıştır.

CSV dışa aktarımı `=`, `+`, `-`, `@`, `TAB`, `CR` ile başlayan metinlerin başına tek tırnak ekler. Sayılar değişmez.

```text
@team  →  '@team
-12    →  -12
```

## Kamu raporları

Yöneticiler, rapor anahtarlarını ve izin verilenler listelerini kullanarak seçilen raporları normal kimlik doğrulaması olmadan açığa çıkarabilir. Bu, varsayılan olarak devre dışıdır.

!!! warning

    Herkese açık rapor erişimi, rezervasyon bilgilerini ortaya çıkarabilir. İzin verilen alanları ve odaları kısıtlayın, tahmin edilemeyen anahtarlar kullanın ve bir bağlantı yayınlamadan önce oturumu kapatarak sonucu doğrulayın.
