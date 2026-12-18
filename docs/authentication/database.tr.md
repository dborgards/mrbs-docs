# Veritabanı kimlik doğrulaması

Varsayılan `db` yöntemi kullanıcıları, parola özetlerini, profil alanlarını ve erişim düzeylerini MRBS veritabanında saklar.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

## İlk yönetici

Boş bir kurulumda MRBS ilk yönetici hesabını ister. Daha sonra yöneticiler kullanıcıları web arayüzü aracılığıyla yönetir.

## Kullanıcı yönetimi

Veritabanı kimlik doğrulaması şunları destekler:

- kullanıcı oluşturma ve silme;
- yönetici erişim düzeyleri;
- şifre değişiklikleri ve sıfırlamalar;
- görünen ad ve e-posta gibi profil alanları; ve
- seçilen alanların kullanıcı düzenlemelerine karşı korunması.

Varsayılan korumalı alanlar şunlardır:

```php
$auth['db']['protected_fields'] = array(
    'level',
    'name',
    'display_name'
);
```

Benzersiz e-posta adresleri zorunlu olsun istiyorsanız bu seçeneği açın. Önce yinelenen adresleri kontrol edin.

```php
$auth['db']['unique_email'] = true;
```

## Şifre sıfırlama

`db` ile parola sıfırlamak için `$url_base` değerine protokol, sunucu adı ve yolu içeren tam genel URL’yi girin. Aksi halde bağlantı gizlenir ve istekler giriş sayfasına yönlendirilir.

```php
$url_base = "https://example.org/mrbs";
```

Parola sıfırlama, geçerli bir kullanıcı e-posta adresine ve doğru yapılandırılmış giden postaya bağlıdır. Sıfırlama anahtarının sınırlı bir ömrü vardır:

```php
$auth['db']['reset_key_expiry'] = 60 * 60 * 24;
```

Hesap kurtarma için ona güvenmeden önce sıfırlama akışının tamamını test edin.

## Kullanıcı silme

MRBS rezervasyonlar tarafından referans verilen kullanıcıların silinmesini engelleyebilir:

```php
$auth['db']['prevent_deletion_of_users_in_bookings'] = true;
```

Bu, ilişkilendirme ve raporlama bütünlüğünü koruyabilir. Saklama ve gizlilik politikanızın hesap kaydının korunmasını mı yoksa kişisel verilerin kaldırılmasını mı desteklediğine karar verin.

## Operasyonel rehberlik

- Herkese ayrı bir hesap verin.
- Yönetici kimlik bilgilerini paylaşmayın.
- Parola sıfırlama için kullanılan posta dağıtımını koruyun.
- Yönetici hesaplarını düzenli olarak inceleyin.
- Kimlik deposunun tamamını içerdiğinden veritabanını yedekleyin.
