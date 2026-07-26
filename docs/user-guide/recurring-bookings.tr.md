# Yinelenen rezervasyonlar

Yinelenen rezervasyonlar, bir rezervasyon formundan bir seri oluşturur. Haftalık ekip toplantıları, aylık incelemeler, öğretim dönemleri ve diğer düzenli etkinlikler için kullanışlıdırlar.

## Bir seri oluşturun

Tekrarlama mevcut olduğunda:

1. Normal bir şekilde rezervasyon oluşturun.
2. Tekrarlama seçeneğini etkinleştirin.
3. Yinelenme modelini ve aralığını seçin.
4. Serinin bitiş tarihini ayarlayın.
5. Oluşturulan tarihleri ​​inceleyin ve kaydedin.

Sunulan tam modeller, yapılandırılmış takvim moduna bağlıdır.

## Aylık pozisyonlar

MRBS haftanın numaralı günü ile ayın son hafta günü arasında ayrım yapar.

- **Beşinci Pazartesi** yalnızca beş Pazartesi içeren aylarda ortaya çıkar.
- **Geçen Pazartesi**, bir ayda yalnızca dört tane olduğunda dördüncü Pazartesi'yi kullanır.

Ay sonundan geriye doğru sayarken de aynı ayrım geçerlidir.

## Çatışmalar ve sınırlar

Oluşturulan her olay kontrol edilir. Bir seri şu durumlarda başarısız olabilir:

- bir veya daha fazla tarihin mevcut bir rezervasyonla çakışması;
- bir olayın bir bölge politikasını ihlal etmesi;
- seri, yapılandırılan maksimum giriş sayısını aşıyor; veya
- talep edilen bitiş tarihi, izin verilen rezervasyon aralığının dışında.

MRBS 1.12.2 varsayılan olarak maksimum 366 oluşturulmuş girişe sahiptir. Yöneticiler `$max_rep_entrys` değerini değiştirebilir ancak kazara büyük serileri önlemek için pratik bir limit korumalıdır.

## Bir seriyi değiştirme veya silme

Tekrarlanan bir ayırmayı düzenlerken veya silerken, MRBS tek bir oluşum ile seriyi birbirinden ayırır.

Taşınan toplantı gibi bir istisna için tek oluşumlu bir değişiklik kullanın. Programın kendisi değiştiğinde seriyi değiştirin.

!!! warning

    Uzun süredir devam eden bir seriyi silmeden veya önemli ölçüde değiştirmeden önce, tek tek olayların önceden değiştirilip değiştirilmediğini doğrulayın. Seri çapındaki bir eylem, planlanandan daha fazla rezervasyonu etkileyebilir.