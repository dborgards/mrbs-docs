# Bu kılavuzu geliştirin

Kılavuzun kaynak metni `docs/` dizininde Markdown biçiminde tutulur; web sitesi MkDocs ile oluşturulur.

## Yerel önizleme

Sanal bir ortam oluşturun ve belge bağımlılıklarını yükleyin:

```console
python3 -m venv .venv
. .venv/bin/activate
pip install --requirement requirements-docs.txt
mkdocs serve
```

MkDocs tarafından yazdırılan yerel adresi açın. Bir kaynak dosya değiştiğinde önizleme yeniden oluşturulur.

## Siteyi doğrula

Çekme isteğini açmadan önce:

```console
mkdocs build --strict
```

Katı yapı, eksik gezinme girişlerini, MkDocs tarafından tespit edilen geçersiz bağlantıları ve yapılandırma uyarılarını rapor ediyor.

## Yazım ilkeleri

- Belirli bir görev ve hedef kitle için yazın.
- Davranış sürüme özel olduğunda MRBS sürümünü belirtin.
- Kapsamlı listeler yerine test edilmiş örnekleri tercih edin.
- Hiçbir zaman gerçek kimlik bilgilerini veya özel rezervasyon verilerini eklemeyin.
- Büyük bölümleri kopyalamak yerine ilgili görevleri bağlayın.
- Uygun olduğunda mevcut tüm çevirileri güncelleyin.

## Çeviriler

İngilizce referans metnidir. Almanca, Fransızca ve İspanyolca sayfalar yerel ayar son ekiyle aynı göreli yolu kullanır:

```text
installation.md
installation.de.md
installation.fr.md
installation.es.md
```

Bir çeviri eksik olduğunda site İngilizceye geri döner. Bir çeviri, hedef dilde doğal terminolojiyi kullanırken kodu, ayar adlarını, uyarıları ve bağlantıları korumalıdır.

## Kapsam

Bu belge ağacı MRBS 1.12.2'yi hedefler. Daha sonraki bir sürümü açıklayan değişiklikler, görünür sürüm kapsamını güncellemeli veya o sürüme ait dokümantasyon setinde geliştirilmelidir.
