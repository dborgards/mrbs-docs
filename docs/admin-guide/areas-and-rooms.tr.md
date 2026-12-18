# Alanlar ve salonlar

Alanlar ve odalar bir MRBS kurulumunun temel yapısını oluşturur.

## Hiyerarşiyi planlayın

Zamanlama davranışını paylaşan kaynaklar için bir alan kullanın. İyi alan sınırları şunları içerir:

- bir bina veya kampüs;
- bir saat dilimi;
- kendi yöneticileri olan bir departman;
- bir zaman çizelgesi veya zaman çözümü; veya
- ortak bir rezervasyon ve gizlilik politikası.

İnsanların ayırdığı bireysel kaynaklar için odaları kullanın.

## Alan ayarları

Alan yönetimi aşağıdaki gibi ayarları kontrol eder:

- saat dilimi;
- zamana dayalı veya döneme dayalı planlama;
- açılış ve kapanış saatleri;
- zaman dilimi çözünürlüğü ve varsayılan süre;
- önceden rezervasyon ve iptal pencereleri;
- maksimum rezervasyon süresi ve kullanım limitleri;
- gizlilik;
- onay, hatırlatmalar ve onay;
- kayıt; ve
- varsayılan rezervasyon türü.

Mevcut bir alan için kaydedilen ayarlar veritabanında saklanır.

!!! important

    `areadefaults.inc.php`, **yeni** alanlar için varsayılanları sağlar. Bunu değiştirmek mevcut alanları güncellemez. Mevcut alanları **Salonlar** aracılığıyla düzenleyin.

## Salon ayarları

Her odaya benzersiz, tanınabilir bir ad verin. Açıklamalar kapasite, ekipman, erişilebilirlik veya konum talimatlarını içerebilir.

Yönetici iletişim alanları bildirim ve yetkilendirilmiş yönetim için kullanılabilir. Özellikle bölge veya oda yöneticileri rezervasyon mesajları aldığında adresleri güncel tutun.

## Dönem modu

Dönem modu, saat zamanlarını dersler veya vardiyalar gibi adlandırılmış aralıklarla değiştirir. Bunları kullanan bir alanı oluşturmadan veya değiştirmeden önce yapılandırmada dönemleri tanımlayın.

Canlı bir zaman çizelgesinde yapılan değişiklikler mevcut rezervasyonların görüntülenme şeklini etkileyebilir. Önemli dönem değişikliklerini üretime uygulamadan önce planlayın ve test edin.

## Özel salon alanları

MRBS odalara ilişkin ek veritabanı sütunlarını görüntüleyebilir. Özel alanlar, etiketler veya seçim seçenekleri için şema değişikliği ve yapılandırma gerektirir.

Önce veritabanını yedekleyin ve MRBS 1.13.3 için orijinal [`INSTALL.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/INSTALL.md) belgesindeki özel alan kurallarını izleyin.
