# İlk kurulum

MRBS'yi normal kullanıcıların erişimine açmadan önce aşağıdaki adımları tamamlayın.

## İlk yöneticiyi oluşturun

Varsayılan kimlik doğrulama yöntemi `db`'dir. Yeni bir kurulumda MRBS sizden ilk yönetici hesabını oluşturmanızı ister.

Güçlü bir şifreye sahip benzersiz bir hesap kullanın. Günlük işler için yönetici hesabını kullanmak yerine normal rezervasyonlar için yönetici olmayan ayrı hesaplar oluşturun.

Başka bir kimlik doğrulama yöntemi seçtiyseniz devam etmeden önce yönetici eşlemesini tanımlayın. Bkz. [Kimlik doğrulama](../authentication/index.md).

## Bir alan oluştur

**Alan**, konumu, programı veya rezervasyon politikasını paylaşan salonları gruplandırır. Örnekler arasında bir bina, ofis, kampüs veya ekipman koleksiyonu yer alır.

1. Yönetici olarak oturum açın.
2. **Salonlar** bölümünü açın.
3. Bir alan ekleyin.
4. Saat dilimini, açılış saatlerini, zaman çözünürlüğünü ve rezervasyon politikasını ayarlayın.
5. Alanı kaydedin.

Veritabanında saklanan alan ayarları o alan için geçerlidir. `areadefaults.inc.php` veya eşdeğer geçersiz kılmalarda yapılan değişiklikler yalnızca daha sonra oluşturulan alanları etkiler.

## Bir salon oluştur

Her rezerve edilebilir kaynak bir salon olarak temsil edilir.

1. **Salonlar** kısmından alanı açın.
2. Bir salon ekleyin.
3. Ona net bir ad ve açıklama verin.
4. Gerekirse iletişim ayrıntılarını veya yönetici adresini ekleyin.
5. Salonu kaydedin.

Salonlar fiziksel toplantı salonlarından daha fazlasını temsil edebilir; örneğin araçları, ekipmanları, masaları veya öğretim alanlarını.

## Test rezervasyonu yapın

Bir takvim görünümü açın, uygun bir zaman aralığı seçin ve kısa bir test rezervasyonu oluşturun. Şunu doğrulayın:

- rezervasyon beklenen salonda ve saat diliminde görünür;
- başka bir çakışan rezervasyon reddedilir;
- yaratıcı rezervasyonu düzenleyebilir veya silebilir;
- bir yönetici bunu yönetebilir; ve
- yapılandırılmış e-posta alıcıları bir mesaj alır.

Doğrulama tamamlandığında test rezervasyonunu silin.

## Kurulumu gözden geçirin

Yönetici olarak **Yardım** öğesini açın ve onaylayın:

- MRBS 1.12.2 sürümünü bildirir;
- beklenen veritabanı sistemi bağlı;
- amaçlanan kimlik doğrulama ve oturum yöntemlerinin etkin olması;
- sunucu saati ve oda saat diliminin doğru olması; ve
- gerekli PHP uzantıları yüklendi.

Ardından şunları inceleyin:

- [Güvenlik](../operations/security.md)
- [Kullanıcılar ve izinler](../admin-guide/users-and-permissions.md)
- [Rezervasyon politikaları](../admin-guide/booking-policies.md)
- [E-posta bildirimleri](../admin-guide/email.md)
