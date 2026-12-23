# Yükseltme

MRBS yükseltmesini hem uygulama hem de veritabanı değişikliği olarak ele alın.

## Yükseltmeden önce

1. Geçilen her sürümün sürüm notlarını okuyun.
2. Veritabanını yedekleyin ve geri yüklenebileceğini doğrulayın.
3. Yedekleme `config.inc.php`, özel temalar, site SSS dosyaları ve diğer yerel değişiklikler.
4. Geçerli PHP, veritabanı, kimlik doğrulama ve posta yapılandırmasını kaydedin.
5. Üretim sistemleri için bir bakım aralığı planlayın.

!!! warning

    Kurulumun üzerine yazmayın ve yerel değişikliklerin geçerli olacağını varsayın. Yapılandırmanızı yeni örnekle karşılaştırın ve kasıtlı geçersiz kılmaları yeniden uygulayın.

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[MRBS 1.14.2 sürüm notları](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Çerez tabanlı oturumlar](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- `$auth['session_cookie']['secret']` tanımlanmamışsa, boşsa veya eski varsayılan değerini koruyorsa MRBS rastgele bir imzalama anahtarı oluşturup veritabanına kaydeder. Kullanıcıların yeniden oturum açması gerekir.
- `$auth['session_cookie']['include_ip']` artık çalışıyor. Varsayılan değer `true` olduğunda IP adresi değişirse yeniden oturum açmak gerekir. Yalnızca sık adres değişiklikleri erişimi zorlaştırıyorsa `false` değerini seçin.

## 1.14.0 → 1.14.1 {#calendar-url}

**URL ile takvim içe aktarma**

Nihai HTTP veya HTTPS URL'sini kullanın. Ana bilgisayar adı yalnızca genel IP adreslerine çözümlenmeli ve web sunucusu hedefe doğrudan erişebilmelidir. MRBS yönlendirmeleri izlemez.

İntranetteki veya özel bir adresteki takvimi indirip dosya olarak içe aktarın.

## 1.13.x → 1.14.0

- Web dizinindeki eski `checklang.php` kopyalarını kaldırın. [`check_language.php`](../admin-guide/text-and-translations.md) dosyasını bir test kopyasında çalıştırın. Yalnızca `$auth['check_language_users']` listesinde yer alan yöneticiler erişebilir.
- [`config`](../authentication/index.md) yöntemi artık örnek hesap içermez. Kendi kullanıcılarınızı `config.inc.php` dosyasında `$auth['user']` ile tanımlayın.
- Parolayla [LDAP](../authentication/ldap.md) kimlik doğrulaması varsayılan olarak LDAPS veya StartTLS gerektirir. StartTLS başarısız olursa bağlantı her zaman reddedilir.
- [POP3](../authentication/external.md#pop3) USER/PASS işlemi varsayılan olarak şifreli bağlantı gerektirir.
- Kimlik doğrulamalı [SMTP](../admin-guide/email.md) varsayılan olarak TLS gerektirir. `$smtp_settings['secure']` boşsa STARTTLS kullanılır.

!!! warning

    Bu istisnaları devre dışı bırakın. Etkinleştirirseniz parolalar ağda açığa çıkabilir.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

`db` ile parola sıfırlamak için `$url_base` değerine protokol, sunucu adı ve yolu içeren tam genel URL’yi girin. Aksi halde bağlantı gizlenir ve istekler giriş sayfasına yönlendirilir.

```php
$url_base = "https://example.org/mrbs";
```

- `ext` ve `nw` için boşluk içeren bağımsız değişkenleri dizi olarak iletin. Metinler tırnak içinde bile boşluklardan bölünür.
- CSV dışa aktarımı `=`, `+`, `-`, `@`, `TAB`, `CR` ile başlayan metinlerin başına tek tırnak ekler. Sayılar değişmez.
- `$clipped` ayarını kaldırın. Aylık görünüm hâlâ `$clipped_month` ayarını kullanır.

[Harici program](../authentication/external.md) · [Arama ve raporlar](../user-guide/search-and-reports.md)

## Uygulama dosyalarını değiştirin

`web/` içeriğini yeni bir dizine kurun. Eski dizinin üzerine yazarsanız eski sürümden kalan dosyalar olabilir.

Özellikle:

- yeni `config.inc.php-sample` ile başlayın;
- gerekli değerleri eski `config.inc.php`'den aktarın;
- özel temaları ve SSS içeriğini bilinçli olarak yeniden uygulayın; Ve
- yeni varsayılan dosyaları eski kopyalarla değiştirmeyin.

## Veritabanı yükseltmesi

Standart şema sürümü 82 olarak kalır. Kurulum betiklerini yeniden çalıştırmayın.

MRBS uygulama ilk çalıştırıldığında desteklenen geçmiş şemaları otomatik olarak yükseltir. Tabloları değiştirme haklarına sahip veritabanı kimlik bilgileri isteyebilir.

Uygulamanın normal veritabanı hesabı şemayı değiştiremiyorsa yükseltme için ayrı bir hesap kullanın.

## Doğrulama

Sıfırlama bağlantısındaki sunucu adını ve yolu denetleyin. İki oturumda aynı salonu aynı saat için eşzamanlı olarak ayırtın. Yalnızca bir rezervasyon başarılı olmalıdır.

Yükseltmeden sonra şunları test edin:

- oturum açma ve oturum kapatma;
- yönetici erişimi;
- gün, hafta ve ay görünümleri;
- oluşturma, düzenleme ve silme;
- yinelenen rezervasyonlar;
- etkinleştirildiğinde onay ve kayıt;
- arama, raporlama ve dışa aktarma;
- e-posta teslimi; Ve
- LDAP, SAML veya CMS girişi gibi arka plan veya entegrasyon yolları.

Beklenen MRBS ve şema sürümleri için yönetici **Yardım** sayfasını kontrol edin.

## Geri alma

Geri alma işlemi, hem önceki uygulama dosyalarını hem de uyumlu bir veritabanı yedeklemesini gerektirir. Yalnızca dosyaların geri yüklenmesi eski uygulamanın daha yeni bir şemaya bağlı kalmasına neden olabilir.
