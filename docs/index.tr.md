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

    1. [Gereksinimleri](getting-started/requirements.md) kontrol edin.
    2. [Kurulum kılavuzunu](getting-started/installation.md) izleyin.
    3. [İlk kurulumu](getting-started/first-setup.md) tamamlayın.

=== "Mevcut kurulum"

    1. [Yükseltme kılavuzunu](operations/upgrading.md) okuyun.
    2. Hem veritabanını hem de yapılandırmayı yedekleyin.
    3. [1.12.2 sürüm notlarını](reference/release-notes.md) inceleyin.

=== "Bir şeyi yapılandırmanız gerekiyor"

    [Yapılandırmaya genel bakış](admin-guide/configuration.md) ile başlayın, ardından ilgili ayarı bulmak için [yapılandırma referansını](reference/configuration.md) kullanın.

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
