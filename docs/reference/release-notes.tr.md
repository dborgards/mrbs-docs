# MRBS 1.12.2 sürüm notları

MRBS 1.12.2, 26 Mayıs 2026 tarihinde yayımlandı. Bu kılavuz özellikle bu sürümü açıklar.

## Güvenlik

Sürüm şunları içerir:

- açık yönlendirmelerin önlenmesi;
- çeşitli yollardaki potansiyel açık yönlendirmelere yönelik düzeltmeler;
- CVE-2026-46688 olarak izlenen bir kiosk modu açık yönlendirme düzeltmesi; Ve
- CVE-2026-46382 olarak izlenen, içe aktarmayla ilgili sunucu tarafı istek sahteciliği düzeltmesi.

## Uyumluluk ve bakım

Dikkate değer değişiklikler şunları içerir:

- PHP 8.5 uyumluluk düzeltmeleri;
- eksik PDO sürücülerin gelişmiş tespiti;
- `intl` ve `mbstring` uzantıları için öneriler;
- PHPMailer güncellemeleri;
- yerel ayar ve dil işleme iyileştirmeleri; Ve
- güncellenmiş saat dilimi URL verileri.

## Fonksiyonel iyileştirmeler

Sürüm şunları ekler veya geliştirir:

- iCalendar bileşenleri;
- özel alanların ithalatı ve ihracatı;
- yeni giriş özel alanları için varsayılan değerler;
- büyük/küçük harfe duyarlı olmayan kullanıcı sıralaması;
- yöneticiler için rezervasyon politikası yönetimi; Ve
- Çok bölgeli kurulumlarda kiosk davranışı.

Değişiklik geçmişinin tamamı için MRBS 1.12.2 ile birlikte gönderilen `NEWS` dosyasını okuyun.

!!! note

    Sürüm notları değişiklikleri özetler; bunlar [yükseltme prosedürü](../operations/upgrading.md)'nin veya yerel yapılandırmanın incelemesinin yerine geçmez.
