# Rezervasyon politikaları

Rezervasyon ilkeleri öncelikle alan bazında yapılandırılır. Kullanıcıların kuralları hatırlamasına güvenmek yerine çalışma kurallarını bu ilkelerle tanımlayın.

## Zaman sınırları

Alanlar şunları tanımlayabilir:

- rezervasyon oluşturmak için minimum ve maksimum bildirim;
- bir rezervasyonun silinmesine ilişkin minimum ve maksimum bildirim;
- maksimum rezervasyon süresi;
- izin verilen en erken ve en geç rezervasyon tarihi;
- izin verilen hafta içi ve tatil günleri; ve
- rezervasyon dönem modunda açıldığında.

## Kullanım sınırları

MRBS bir kullanıcının rezervasyon sayısını veya toplam rezervasyon süresini bir gün, hafta, ay, yıl veya gelecekteki tüm rezervasyonlar üzerinden sınırlayabilir.

Bölgede ve küresel kapsamda sınırlamalar mevcuttur. Özellikle birden fazla sınırlamanın aynı anda geçerli olduğu durumlarda, kullanıcılar için ortaya çıkan politikayı belgeleyin.

## Eş zamanlı rezervasyonlar

Varsayılan olarak bir odada çakışan rezervasyonlar bulunamaz. Ek politika, bir kullanıcının odalar veya alanlar arasında eşzamanlı rezervasyon yapmasını engelleyebilir.

## Onay

Onay etkinleştirildiğinde, sorumlu yöneticiler rezervasyonları onaylanmadan önce inceler. Bildirim alıcılarını yapılandırın ve bekleyen rezervasyonların doğru kişilere göründüğünü doğrulayın.

## Yönetici davranışı

Yöneticiler geleneksel olarak bazı politikaları atlar. MRBS 1.13.3, yöneticilerin rezervasyon politikasına uymasını zorunlu kılacak yapılandırmayı da içerir.

Politikanın bir kolaylık kuralı yerine gerçek bir operasyonel veya güvenlik kısıtlamasını temsil ettiği durumlarda bunu kullanın.

## Politika muafiyetleri

Belirli rezervasyon türleri seçilen limitlerden muaf tutulabilir. Muafiyetleri dar tutun ve bunların neden var olduğunu belgeleyin.

Rezervasyon türü değiştiğinde form azami süreyi yeniden denetler. Saat ve dönem istisnalarını ayrı ayrı ayarlayın.

```php
$exempt_types['max_duration_secs'] = ['A'];
$exempt_types['max_duration_periods'] = ['B'];
```

## Sınır durumlarını test edin

Her önemli kural için şunları test edin:

- tam olarak izin verilen sınırda;
- sınırın hemen dışında;
- yinelenen bir dizi;
- çok günlü bir rezervasyon;
- normal bir kullanıcı;
- bir yönetici; Ve
- alanlar arasında bir rezervasyon taşındı.
