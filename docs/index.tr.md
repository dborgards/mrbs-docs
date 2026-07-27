---
hide:
  - navigation
  - toc
---

# Toplantı odalarını kâğıtsız rezerve edin

MRBS, toplantı odalarını ve diğer ortak kaynakları rezerve etmek için kullanılan ücretsiz bir web uygulamasıdır. Bu kılavuz **MRBS 1.12.2** sürümünü açıklar.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Yükle MRBS**

    ---

    PHP ve bir veritabanı hazırlayın, uygulamayı yükleyin ve ilk kurulumu tamamlayın.

    [:octicons-arrow-right-24: Başlayın](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Takvimi kullanın**

    ---

    Bir oda bulun, rezervasyonlar oluşturun ve yinelenen toplantıları yönetin.

    [:octicons-arrow-right-24: Kullanım kılavuzu](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Kurulumunuzu çalıştırın**

    ---

    Alanları, odaları, kullanıcıları, kimlik doğrulamayı, e-postayı ve rezervasyon politikasını yapılandırın.

    [:octicons-arrow-right-24: Yönetici kılavuzu](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Güvenle çalıştırın**

    ---

    Yükseltmeleri planlayın, dağıtımın güvenliğini sağlayın, sorunları giderin ve veritabanının bakımını yapın.

    [:octicons-arrow-right-24: İşlem kılavuzu](operations/security.md)

</div>

## Yolunuzu seçin

=== "Yeni kurulum"

    1. [gereksinimler](getting-started/requirements.md)'yi kontrol edin.
    2. [kurulum kılavuzu](getting-started/installation.md)'yi takip edin.
    3. [ilk kurulum](getting-started/first-setup.md)'yi tamamlayın.

=== "Mevcut kurulum"

    1. [yükseltme kılavuzu](operations/upgrading.md)'yı okuyun.
    2. Hem veritabanını hem de yapılandırmayı yedekleyin.
    3. [1.12.2 sürüm notları](reference/release-notes.md)'yi inceleyin.

=== "Bir şeyi yapılandırmanız gerekiyor"

    [konfigürasyona genel bakış](admin-guide/configuration.md) ile başlayın, ardından ilgili ayarı bulmak için [konfigürasyon referansı](reference/configuration.md)'yi kullanın.

!!! info "Sürüme özel belgeler"

    Bu kılavuzda MRBS 1.12.2 açıklanmaktadır. Geliştirme dalındaki veya eski sürümlerdeki ayarlar ve davranışlar farklılık gösterebilir.

## MRBS neler sağlar?

- Gün, hafta, ay ve yıl takvim görünümleri
- Esnek yinelenen rezervasyonlar
- Çatışma önleme ve yapılandırılabilir rezervasyon politikaları
- MySQL ve PostgreSQL desteği
- Birden fazla kimlik doğrulama yöntemi ve erişim düzeyi
- E-posta bildirimleri, raporlar ve takvimi dışa aktarma
- Çoklu dil ve alan başına yapılandırma

MRBS GNU Genel Kamu Lisansı kapsamında dağıtılmaktadır. Kaynak kodu, indirmeler ve sorun takibine [MRBS GitHub'daki proje](https://github.com/meeting-room-booking-system/mrbs-code) adresinden ulaşılabilir.
