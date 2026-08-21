#!/usr/bin/env python3
from __future__ import annotations

import argparse
import collections
import concurrent.futures
import hashlib
import json
from pathlib import Path
import re
import subprocess
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request


def find_repo_root() -> Path:
    script_dir = Path(__file__).resolve().parent
    for candidate in (script_dir, *script_dir.parents):
        if (candidate / "mkdocs.yml").is_file() and (candidate / "docs").is_dir():
            return candidate
    raise RuntimeError(
        "Could not locate the repository root containing mkdocs.yml and docs/"
    )


REPO = find_repo_root()
DOCS = REPO / "docs"
MKDOCS = REPO / "mkdocs.yml"
ENDPOINT = "https://translate.googleapis.com/translate_a/single"

LANGUAGES = collections.OrderedDict([
    ("ca", {"name": "Català", "target": "ca", "english": "Catalan"}),
    ("cs", {"name": "Čeština", "target": "cs", "english": "Czech"}),
    ("da", {"name": "Dansk", "target": "da", "english": "Danish"}),
    ("el", {"name": "Ελληνικά", "target": "el", "english": "Greek"}),
    ("eu", {"name": "Euskara", "target": "eu", "english": "Basque"}),
    ("fi", {"name": "Suomi", "target": "fi", "english": "Finnish"}),
    ("he", {"name": "עברית", "target": "he", "english": "Hebrew"}),
    ("hu", {"name": "Magyar", "target": "hu", "english": "Hungarian"}),
    ("id", {"name": "Bahasa Indonesia", "target": "id", "english": "Indonesian"}),
    ("it", {"name": "Italiano", "target": "it", "english": "Italian"}),
    ("ja", {"name": "日本語", "target": "ja", "english": "Japanese"}),
    ("ko", {"name": "한국어", "target": "ko", "english": "Korean"}),
    ("ms", {"name": "Bahasa Melayu", "target": "ms", "english": "Malay"}),
    ("nb", {"name": "Norsk bokmål", "target": "no", "english": "Norwegian Bokmål"}),
    ("nl", {"name": "Nederlands", "target": "nl", "english": "Dutch"}),
    ("pl", {"name": "Polski", "target": "pl", "english": "Polish"}),
    ("pt", {"name": "Português", "target": "pt-PT", "english": "Portuguese"}),
    ("pt-BR", {
        "name": "Português do Brasil",
        "target": "pt-BR",
        "english": "Brazilian Portuguese",
        "theme": "pt-BR",
    }),
    ("ro", {"name": "Română", "target": "ro", "english": "Romanian"}),
    ("ru", {"name": "Русский", "target": "ru", "english": "Russian"}),
    ("sk", {"name": "Slovenčina", "target": "sk", "english": "Slovak"}),
    ("sl", {"name": "Slovenščina", "target": "sl", "english": "Slovenian"}),
    ("sr-Latn-RS", {
        "name": "Srpski (latinica)",
        "target": "sr",
        "english": "Serbian Latin",
        "theme": "sh",
        "transliterate_serbian": True,
    }),
    ("sv", {"name": "Svenska", "target": "sv", "english": "Swedish"}),
    ("th", {"name": "ไทย", "target": "th", "english": "Thai"}),
    ("tr", {"name": "Türkçe", "target": "tr", "english": "Turkish"}),
    ("zh-Hans", {
        "name": "简体中文",
        "target": "zh-CN",
        "english": "Simplified Chinese",
        "theme": "zh",
    }),
    ("zh-Hant", {
        "name": "繁體中文",
        "target": "zh-TW",
        "english": "Traditional Chinese",
        "theme": "zh-Hant",
    }),
])

MANUAL_TERMS = {
    "ca": {
        "area": "àrea", "rooms": "Aules", "new": "noves",
        "headings": ["Àrees i aules", "Configuració de l'àrea",
                     "Configuració de l'aula", "Camps personalitzats de l'aula"],
    },
    "cs": {
        "area": "oblast", "rooms": "Místnosti", "new": "nové",
        "headings": ["Oblasti a místnosti", "Nastavení oblasti",
                     "Nastavení místnosti", "Vlastní pole místnosti"],
    },
    "da": {
        "area": "område", "rooms": "Rum", "new": "nye",
        "headings": ["Områder og rum", "Områdeindstillinger",
                     "Rumindstillinger", "Brugerdefinerede rumfelter"],
    },
    "el": {
        "area": "περιοχή", "rooms": "Αίθουσες", "new": "νέες",
        "headings": ["Περιοχές και αίθουσες", "Ρυθμίσεις περιοχής",
                     "Ρυθμίσεις αίθουσας", "Προσαρμοσμένα πεδία αίθουσας"],
    },
    "eu": {
        "area": "baliabide mota", "rooms": "Baliabideak", "new": "berrietarako",
        "headings": ["Baliabide motak eta baliabideak",
                     "Baliabide motaren ezarpenak",
                     "Baliabidearen ezarpenak",
                     "Baliabidearen eremu pertsonalizatuak"],
    },
    "fi": {
        "area": "alue", "rooms": "Huoneet", "new": "uusille",
        "headings": ["Tilat ja huoneet", "Alueasetukset",
                     "Huoneasetukset", "Mukautetut huonekentät"],
    },
    "he": {
        "area": "אזור", "rooms": "חדרים", "new": "חדשים",
        "headings": ["אזורים וחדרים", "הגדרות אזור",
                     "הגדרות החדר", "שדות חדרים מותאמים אישית"],
    },
    "hu": {
        "area": "hely", "rooms": "Tárgyalók", "new": "új",
        "headings": ["Helyek és tárgyalók", "Helybeállítások",
                     "Tárgyalóbeállítások", "Egyéni tárgyalómezők"],
    },
    "id": {
        "area": "area", "rooms": "Ruangan", "new": "baru",
        "headings": ["Area dan ruangan", "Pengaturan area",
                     "Pengaturan ruangan", "Bidang ruangan khusus"],
    },
    "it": {
        "area": "area", "rooms": "Sale", "new": "nuove",
        "headings": ["Aree e sale", "Impostazioni dell'area",
                     "Impostazioni della sala", "Campi personalizzati della sala"],
    },
    "ja": {
        "area": "部署", "rooms": "部屋", "new": "新しい",
        "headings": ["部署と部屋", "部署の設定",
                     "部屋の設定", "部屋のカスタムフィールド"],
    },
    "ko": {
        "area": "지역", "rooms": "회의실", "new": "새",
        "headings": ["지역 및 회의실", "지역 설정",
                     "회의실 설정", "회의실 사용자 정의 필드"],
    },
    "ms": {
        "area": "lokasi", "rooms": "Bilik", "new": "baharu",
        "headings": ["Lokasi dan bilik", "Tetapan lokasi",
                     "Tetapan bilik", "Medan bilik tersuai"],
    },
    "nb": {
        "area": "område", "rooms": "Rom", "new": "nye",
        "headings": ["Områder og rom", "Områdeinnstillinger",
                     "Rominnstillinger", "Egendefinerte romfelt"],
    },
    "nl": {
        "area": "gebouw", "rooms": "Ruimtes", "new": "nieuwe",
        "headings": ["Gebouwen en ruimtes", "Gebouwinstellingen",
                     "Ruimte-instellingen", "Aangepaste ruimtevelden"],
    },
    "pl": {
        "area": "strefa", "rooms": "Pokoje", "new": "nowych",
        "headings": ["Strefy i pokoje", "Ustawienia strefy",
                     "Ustawienia pokoju", "Niestandardowe pola pokoju"],
    },
    "pt": {
        "area": "área", "rooms": "Salas", "new": "novas",
        "headings": ["Áreas e salas", "Definições da área",
                     "Definições da sala", "Campos personalizados da sala"],
    },
    "pt-BR": {
        "area": "área", "rooms": "Salas", "new": "novas",
        "headings": ["Áreas e salas", "Configurações da área",
                     "Configurações da sala", "Campos personalizados da sala"],
    },
    "ro": {
        "area": "zonă", "rooms": "Săli", "new": "noi",
        "headings": ["Zone și săli", "Setări zonă",
                     "Setări sală", "Câmpuri personalizate pentru sală"],
    },
    "ru": {
        "area": "местоположение", "rooms": "Помещения", "new": "новых",
        "headings": ["Местоположения и помещения",
                     "Настройки местоположения",
                     "Настройки помещения",
                     "Пользовательские поля помещения"],
    },
    "sk": {
        "area": "oblasť rezervácie", "rooms": "Zdroje", "new": "nové",
        "headings": ["Oblasti a zdroje", "Nastavenia oblasti",
                     "Nastavenia zdroja", "Vlastné polia zdroja"],
    },
    "sl": {
        "area": "področje", "rooms": "Prostori", "new": "nova",
        "headings": ["Področja in prostori", "Nastavitve področja",
                     "Nastavitve prostora", "Polja prostora po meri"],
    },
    "sr-Latn-RS": {
        "area": "oblast", "rooms": "Prostorije", "new": "nove",
        "headings": ["Oblasti i prostorije", "Podešavanja oblasti",
                     "Podešavanja prostorije", "Prilagođena polja prostorije"],
    },
    "sv": {
        "area": "område", "rooms": "Rum", "new": "nya",
        "headings": ["Områden och rum", "Områdesinställningar",
                     "Rumsinställningar", "Anpassade rumsfält"],
    },
    "th": {
        "area": "พื้นที่", "rooms": "ห้อง", "new": "ใหม่",
        "headings": ["พื้นที่และห้อง", "การตั้งค่าพื้นที่",
                     "การตั้งค่าห้อง", "ฟิลด์ห้องที่กำหนดเอง"],
    },
    "tr": {
        "area": "alan", "rooms": "Salonlar", "new": "yeni",
        "headings": ["Alanlar ve salonlar", "Alan ayarları",
                     "Salon ayarları", "Özel salon alanları"],
    },
    "zh-Hans": {
        "area": "区域", "rooms": "房间", "new": "新",
        "headings": ["区域和房间", "区域设置",
                     "房间设置", "自定义房间字段"],
    },
    "zh-Hant": {
        "area": "區域", "rooms": "會議室／設備", "new": "新",
        "headings": ["區域和會議室／設備", "區域設定",
                     "會議室／設備設定", "自訂會議室／設備欄位"],
    },
}

LANGUAGE_REFINEMENTS = {
    "ca": {
        "An **àrea**": "Una **àrea**",
        "2. Obert **Aules**.": "2. Obriu **Aules**.",
        "5. Salva la zona.": "5. Deseu l'àrea.",
        "## Crea una habitació": "## Creeu una aula",
        "2. Afegeix una habitació.": "2. Afegiu una aula.",
        "5. Guarda l'habitació.": "5. Deseu l'aula.",
    },
    "cs": {
        "5. Zachraňte oblast.": "5. Uložte oblast.",
        "2. Otevřete **Pokoje**.": "2. Otevřete **Místnosti**.",
        "2. Přidat pokoj.": "2. Přidejte místnost.",
    },
    "da": {
        "2. Åbn **Værelser**.": "2. Åbn **Rum**.",
        "2. Tilføj et værelse.": "2. Tilføj et rum.",
        "5. Red rummet.": "5. Gem rummet.",
    },
    "el": {
        "2. Ανοιχτά **Δωμάτια**.": "2. Ανοίξτε τις **Αίθουσες**.",
        "5. Σώστε την περιοχή.": "5. Αποθηκεύστε την περιοχή.",
        "5. Σώστε το δωμάτιο.": "5. Αποθηκεύστε την αίθουσα.",
        "3. Δώστε του ένα σαφές όνομα και περιγραφή.":
            "3. Δώστε της ένα σαφές όνομα και περιγραφή.",
    },
    "eu": {
        "Ireki **Logelak**.": "Ireki **Baliabideak**.",
        "## Sortu gela bat": "## Sortu baliabide bat",
        "## Sortu eremu bat": "## Sortu baliabide mota bat",
        "**Eremu** batek kokapena, ordutegia edo erreserba-politika partekatzen duten gelak biltzen ditu.":
            "**Baliabide mota** batek kokapena, ordutegia edo erreserba-politika partekatzen duten baliabideak biltzen ditu.",
        "2. Ireki **Gelak**.": "2. Ireki **Baliabideak**.",
        "3. Gehitu eremu bat.": "3. Gehitu baliabide mota bat.",
        "5. Gorde eremua.": "5. Gorde baliabide mota.",
        "Datu-basean gordetako eremu-ezarpenak eremu horri aplikatzen zaizkio.":
            "Datu-basean gordetako baliabide motaren ezarpenak baliabide mota horri aplikatzen zaizkio.",
        "geroago sortutako eremuei": "geroago sortutako baliabide motei",
        "Erreserba daitekeen baliabide bakoitza gela gisa irudikatzen da.":
            "Erreserba daitekeen elementu bakoitza baliabide gisa irudikatzen da.",
        "1. Ireki eremua **Gelak** atalean.":
            "1. Ireki baliabide mota **Baliabideak** atalean.",
        "2. Gehitu gela bat.": "2. Gehitu baliabide bat.",
        "5. Gorde gela.": "5. Gorde baliabidea.",
        "Gelak bilera-areto fisikoak baino gehiago irudika ditzakete":
            "Baliabideek bilera-areto fisikoak baino gehiago irudika ditzakete",
        "espero den gelan eta ordu-eremuan":
            "espero den baliabidean eta ordu-eremuan",
        "gelako ordu-zona": "baliabidearen ordu-zona",
        "Bilatu gela bat": "Bilatu baliabide bat",
        "Konfiguratu eremuak, gelak":
            "Konfiguratu baliabide motak, baliabideak",
        "eremu bakoitzeko konfigurazioa":
            "baliabide mota bakoitzeko konfigurazioa",
        "# Eremuak eta gelak": "# Baliabide motak eta baliabideak",
        "Eremuak eta gelak MRBSren instalazioaren muina dira.":
            "Baliabide motak eta baliabideak MRBSren instalazioaren muina dira.",
        "baliabideetarako eremu bat. Eremuaren muga":
            "baliabideetarako baliabide mota bat. Baliabide motaren muga",
        "Erabili gelak jendeak erreserbatzen dituen baliabide indibidualetarako.":
            "Erabili baliabideak jendeak erreserbatzen dituen elementu indibidualetarako.",
        "## Eremuaren ezarpenak": "## Baliabide motaren ezarpenak",
        "Eremuaren administrazioan": "Baliabide motaren administrazioan",
        "Lehendik dagoen eremu baterako gordetako ezarpenak":
            "Lehendik dagoen baliabide mota baterako gordetako ezarpenak",
        "`areadefaults.inc.php` **berri** eremuetarako lehenetsiak hornitzen ditu. Aldatzeak ez ditu lehendik dauden eremuak eguneratzen. Editatu lehendik dauden eremuak **Gelak** bidez.":
            "`areadefaults.inc.php`-ek baliabide mota **berrietarako** balio lehenetsiak ematen ditu. Fitxategia aldatzeak ez ditu lehendik dauden baliabide motak eguneratzen. Editatu lehendik dauden baliabide motak **Baliabideak** atalean.",
        "## Gelaren ezarpenak": "## Baliabidearen ezarpenak",
        "Eman gela bakoitzari": "Eman baliabide bakoitzari",
        "eremuko edo gelako administratzaileek":
            "baliabide motako edo baliabideko administratzaileek",
        "eremu bat sortu edo aldatu aurretik":
            "baliabide mota bat sortu edo aldatu aurretik",
        "## Gelen eremu pertsonalizatuak":
            "## Baliabideen eremu pertsonalizatuak",
        "bistaratu ditzake geletan": "bistaratu ditzake baliabideetan",
    },
    "fi": {
        "2. Avoinna **Huoneet**.": "2. Avaa **Huoneet**.",
        "5. Säästä alue.": "5. Tallenna alue.",
        "1. Avaa alue numerosta **Huoneet**.": "1. Avaa alue kohdasta **Huoneet**.",
        "5. Säästä huone.": "5. Tallenna huone.",
        "**alue** ryhmittelee": "**Alue** ryhmittelee",
    },
    "he": {
        "2. פתוח **חדרים**.": "2. פתח את **חדרים**.",
        "5. הצילו את החדר.": "5. שמור את החדר.",
    },
    "hu": {
        "2. Nyitva **Szobák**.": "2. Nyissa meg a **Tárgyalók** oldalt.",
        "5. Mentsd meg a területet.": "5. Mentse a területet.",
        "5. Mentsd meg a szobát.": "5. Mentse a tárgyalót.",
        "2026. július 26-án csak a `support request` címkéhez":
            "A `support request` címkéhez 2026. július 26-án",
    },
    "id": {
        "5. Selamatkan area tersebut.": "5. Simpan area tersebut.",
        "**area** mengelompokkan": "**Area** mengelompokkan",
        "[1.12.2 catatan rilis]": "[catatan rilis 1.12.2]",
        "kebijakan kawasan": "kebijakan area",
    },
    "it": {
        "2. Apri **Camere**.": "2. Apri **Sale**.",
        "5. Salvare la zona.": "5. Salva l'area.",
        "## Crea una stanza": "## Crea una sala",
        "3. Dategli un nome e una descrizione chiari.":
            "3. Dagli un nome e una descrizione chiari.",
        "Controlla il [requisiti]": "Controlla i [requisiti]",
        "Segui il [guida all'installazione]":
            "Segui la [guida all'installazione]",
        "Completa [prima configurazione]":
            "Completa la [prima configurazione]",
        "Leggi il [guida all'aggiornamento]":
            "Leggi la [guida all'aggiornamento]",
        "Eseguire il backup sia": "Esegui il backup sia",
        "Rivedi il [Note sulla versione 1.12.2]":
            "Rivedi le [note sulla versione 1.12.2]",
    },
    "ja": {
        "2. **客室**をオープンします。": "2. **部屋**を開きます。",
        "=== 「新規設置」": "=== 「新規インストール」",
        " をフォローしてください。": "に従ってください。",
        "最初のセットアップ": "初期設定",
        " を完了します。": "を完了してください。",
    },
    "ko": {
        "**지역**는": "**지역**은",
        "## 방 만들기": "## 회의실 만들기",
        "2. 방을 추가하세요.": "2. 회의실을 추가하세요.",
        "5. 방을 저장하십시오.": "5. 회의실을 저장하십시오.",
        "[요구 사항](getting-started/requirements.md)를 확인하세요.":
            "[요구 사항](getting-started/requirements.md)을 확인하세요.",
        "[설치 가이드](getting-started/installation.md)을 팔로우하세요.":
            "[설치 가이드](getting-started/installation.md)를 따르세요.",
        "[첫 번째 설정](getting-started/first-setup.md)를 완성하세요.":
            "[첫 번째 설정](getting-started/first-setup.md)을 완료하세요.",
    },
    "ms": {
        "5. Selamatkan kawasan itu.": "5. Simpan lokasi tersebut.",
        "Kawasan": "Lokasi",
        "kawasan": "lokasi",
        "[1.12.2 nota keluaran]": "[nota keluaran 1.12.2]",
    },
    "nb": {
        "5. Redd rommet.": "5. Lagre rommet.",
        "[krav]": "[kravene]",
        "[installasjonsveiledning]": "[installasjonsveiledningen]",
        "[første oppsett]": "[det første oppsettet]",
        "[oppgraderingsguide]": "[oppgraderingsguiden]",
        "[1.12.2 versjonsnotater]": "[versjonsnotatene for 1.12.2]",
    },
    "nl": {
        "2. Open **Kamers**.": "2. Open **Ruimtes**.",
        "## Maak een kamer": "## Maak een ruimte",
        "2. Voeg een kamer toe.": "2. Voeg een ruimte toe.",
        "5. Bewaar de kamer.": "5. Bewaar de ruimte.",
        "Gebieden": "Gebouwen",
        "gebieden": "gebouwen",
        "Gebied": "Gebouw",
        "gebied": "gebouw",
        "Kamers": "Ruimtes",
        "kamers": "ruimtes",
        "Kamer": "Ruimte",
        "kamer": "ruimte",
        "Gebouws": "Gebouw",
        "gebouws": "gebouw",
        "**nieuw** gebouwen": "**nieuwe** gebouwen",
        "grondstoffen": "andere middelen",
        "Uw installatie onthoudt mogelijk de laatst geselecteerde ruimte, ruimte en weergave":
            "Uw installatie onthoudt mogelijk het laatst geselecteerde gebouw, de ruimte en de weergave",
        "het gebouwbeleid; En": "het gebouwbeleid; en",
        "3. Vul [eerste opstelling](getting-started/first-setup.md) in.":
            "3. Voltooi de [eerste configuratie](getting-started/first-setup.md).",
    },
    "pl": {
        "2. Otwórz **Pokoje**.": "2. Otwórz **Pokoje**.",
        "[instrukcja instalacji]": "[instrukcją instalacji]",
        "Wypełnij [pierwsza konfiguracja]":
            "Wykonaj [pierwszą konfigurację]",
        "[Informacje o wersji 1.12.2]":
            "[informacje o wersji 1.12.2]",
        "Zacznij od [przegląd konfiguracji]":
            "Zacznij od [przeglądu konfiguracji]",
        "użyj [odniesienie do konfiguracji]":
            "użyj [dokumentacji konfiguracji]",
        "aby zlokalizować odpowiednie ustawienie":
            "aby znaleźć odpowiednie ustawienie",
    },
    "pt": {
        "## Crie uma sala": "## Crie uma sala",
        "2. Adicione um quarto.": "2. Adicione uma sala.",
        "5. Guarde o quarto.": "5. Guarde a sala.",
        "- quarto;": "- sala;",
        "mesmo quarto": "mesma sala",
        "área ou quarto": "área ou sala",
        "## Cadastro": "## Registo",
        "2. Abrir **Quartos**.": "2. Abra **Salas**.",
        "1. Abra a área de **Quartos**.": "1. Abra a área em **Salas**.",
        "ficheiro de idioma enviado": "ficheiro de idioma fornecido",
        "renomear “Quarto”": "renomear “Sala”",
        "Verifique o [requisitos]": "Verifique os [requisitos]",
        "Preencha o [primeira configuração]":
            "Conclua a [primeira configuração]",
        "Reveja o [Notas de versão 1.12.2]":
            "Reveja as [notas de versão 1.12.2]",
    },
    "pt-BR": {
        "2. Adicione um quarto.": "2. Adicione uma sala.",
        "5. Salve o quarto.": "5. Salve a sala.",
        "- quarto;": "- sala;",
        "mesmo quarto": "mesma sala",
        "área ou quarto": "área ou sala",
        "Verifique o [requisitos]": "Verifique os [requisitos]",
        "Preencha o [primeira configuração]":
            "Conclua a [primeira configuração]",
        "Revise o [Notas de versão 1.12.2]":
            "Revise as [notas de versão 1.12.2]",
    },
    "ro": {
        "2. Deschideți **Camere**.": "2. Deschideți **Săli**.",
        "## Creați o cameră": "## Creați o sală",
        "5. Salvează camera.": "5. Salvați sala.",
        "Camerele": "Sălile",
        "camerele": "sălile",
        "camerelor": "sălilor",
        "camerei": "sălii",
        "Camere": "Săli",
        "camere": "săli",
        "Camera": "Sala",
        "camera": "sala",
        "cameră": "sală",
        "=== \"Instalare noua\"": "=== \"Instalare nouă\"",
        "[cerințe]": "[cerințele]",
        "[ghid de instalare]": "[ghidul de instalare]",
        "[ghid de upgrade]": "[ghidul de actualizare]",
        "[Note de lansare 1.12.2]": "[notele versiunii 1.12.2]",
        "[prezentare generală a configurației]":
            "[prezentarea generală a configurației]",
        "[referință de configurare]": "[referința de configurare]",
        "pentru a localiza setarea relevantă":
            "pentru a găsi setarea relevantă",
        "Valoarea sălii `capacity` este metadatele sălii afișate de MRBS; nu este comparat automat":
            "Valoarea `capacity` a sălii reprezintă metadate afișate de MRBS; aceasta nu este comparată automat",
        "capacitatea sa de eveniment": "capacitatea evenimentului",
        "[Zone si săli]": "[Zone și săli]",
    },
    "ru": {
        "Зона **местоположение**": "**Местоположение**",
        "2. Открыто **Комнаты**.": "2. Откройте **Помещения**.",
        "## Создать комнату": "## Создать помещение",
        "2. Добавить комнату.": "2. Добавьте помещение.",
        "5. Сохраните комнату.": "5. Сохраните помещение.",
        "=== «Новая инсталляция»": "=== «Новая установка»",
        "Следуйте по номеру [руководство по установке]":
            "Следуйте [руководству по установке]",
        "Заполните [первая настройка]":
            "Выполните [первоначальную настройку]",
        "[обзор конфигурации]": "[обзора конфигурации]",
        "[ссылка на конфигурацию]": "[справочник по конфигурации]",
        "другой сервер аутентификации": "другой метод аутентификации",
        "его сопоставление администратора": "сопоставление администраторов",
        "## Создать область": "## Создайте местоположение",
        "**Местоположение** группирует комнаты, которые имеют общее местоположение, расписание или политику бронирования. Примеры включают здание, офис, кампус или коллекцию оборудования.":
            "**Местоположение** группирует помещения с общим расположением, расписанием или политикой бронирования. Например, это может быть здание, офис, кампус или набор оборудования.",
        "3. Добавьте область.": "3. Добавьте местоположение.",
        "5. Сохраните территорию.": "5. Сохраните местоположение.",
        "Настройки области, хранящиеся в базе данных, применяются к этой области.":
            "Настройки местоположения, хранящиеся в базе данных, применяются к этому местоположению.",
        "влияют только на области, созданные позже":
            "влияют только на местоположения, созданные позже",
        "## Создать помещение": "## Создайте помещение",
        "представлен в виде комнаты": "представлен в виде помещения",
        "Откройте зону из **Помещения**":
            "Откройте местоположение в разделе **Помещения**",
        "в ожидаемом номере и часовом поясе":
            "в ожидаемом помещении и часовом поясе",
        "открытых и закрытых issue поддержки MRBS":
            "открытых и закрытых обращений поддержки MRBS",
        "упоминалось в issue": "упоминалось в обращении",
        "В обзор были включены выпуски, имеющие хотя бы один из этих ярлыков: `Help`.,":
            "В обзор были включены обращения хотя бы с одной из следующих меток: `Help`,",
        ", и `custom view help`": " и `custom view help`",
        "только на этикетке `support request` было 3076 выпусков":
            "только с меткой `support request` насчитывалось 3076 обращений",
        "все еще полезны": "всё ещё полезны",
        "Ссылки на проблемы обеспечивают происхождение, а не заменяют текущую ссылку на конфигурацию.":
            "Ссылки на обращения подтверждают источник информации, но не заменяют актуальную справочную документацию по конфигурации.",
        "Вот почему короткий номер `config.inc.php` может заменить настройки приложения по умолчанию без изменения файлов выпуска.":
            "Именно поэтому короткий файл `config.inc.php` может переопределять настройки приложения по умолчанию без изменения файлов поставки.",
        "Начните с номера нового выпуска `config.inc.php-sample`.":
            "Начните с файла `config.inc.php-sample` из нового выпуска.",
    },
    "sk": {
        "2. Otvorte **Izby**.": "2. Otvorte **Zdroje**.",
        "## Vytvorte si izbu": "## Vytvorte zdroj",
        "Skontrolujte číslo [požiadavky]": "Skontrolujte [požiadavky]",
        "Sledujte číslo [návod na inštaláciu]":
            "Postupujte podľa [návodu na inštaláciu]",
        "Vyplňte [prvé nastavenie]": "Dokončite [prvé nastavenie]",
        "[sprievodca inováciou]": "[sprievodcu inováciou]",
        "[1.12.2 poznámky k vydaniu]": "[poznámky k vydaniu 1.12.2]",
        "[prehľad konfigurácie]": "[prehľadom konfigurácie]",
        "[odkaz na konfiguráciu]": "[referenčnú príručku konfigurácie]",
        "iný overovací server": "inú metódu autentifikácie",
        "jeho mapovanie administrátora": "mapovanie správcov",
        "Pozri [Autentifikácia]": "Pozrite si [Autentifikáciu]",
        "**oblasť** zoskupuje miestnosti": "**Oblasť** zoskupuje zdroje",
        "politiku rezervácie. Medzi príklady patrí":
            "pravidlá rezervácie. Príkladom je",
        "Každý rezervovateľný zdroj je reprezentovaný ako miestnosť.":
            "Každý rezervovateľný prostriedok je reprezentovaný ako zdroj.",
        "Otvorte oblasť z **Izby**": "Otvorte oblasť v časti **Zdroje**",
        "Pridajte miestnosť.": "Pridajte zdroj.",
        "Uložte miestnosť.": "Uložte zdroj.",
        "Miestnosti môžu predstavovať": "Zdroje môžu predstavovať",
        "v očakávanej miestnosti a časovom pásme":
            "pri očakávanom zdroji a v správnom časovom pásme",
        "časové pásmo miestnosti": "časové pásmo zdroja",
        "otvorených aj uzavretých issues podpory MRBS":
            "otvorených aj uzavretých hlásení podpory MRBS",
        "objavilo v issue": "objavilo v hlásení",
        "problémov nesúcich aspoň jedno z týchto označení":
            "hlásení s aspoň jedným z týchto označení",
        ", a `custom view help`": " a `custom view help`",
        "26. júla 2026 obsahovalo len označenie `support request` 3 076 vydaní":
            "K 26. júlu 2026 obsahovalo samotné označenie `support request` 3 076 hlásení",
        "Odkazy na problémy poskytujú pôvod, nie náhradu za aktuálnu konfiguráciu.":
            "Odkazy na hlásenia dokumentujú pôvod informácií, ale nenahrádzajú aktuálnu referenčnú príručku konfigurácie.",
    },
    "sl": {
        "2. Odprite **Sobe**.": "2. Odprite **Prostori**.",
        "## Ustvari sobo": "## Ustvarite prostor",
        "5. Reši sobo.": "5. Shranite prostor.",
        "Območ": "Področ",
        "območ": "področ",
        "Sledite [vodnik za namestitev]":
            "Sledite [vodniku za namestitev]",
        "Izpolnite [prva nastavitev]": "Dokončajte [prvo nastavitev]",
        "[1.12.2 opombe ob izdaji]": "[opombe ob izdaji 1.12.2]",
        "Začnite z [pregled konfiguracije]":
            "Začnite s [pregledom konfiguracije]",
        "[sklic na konfiguracijo]":
            "[referenčno dokumentacijo konfiguracije]",
        "**področje** združuje sobe": "**Področje** združuje prostore",
        "predstavljen kot soba": "predstavljen kot prostor",
        "Odprite področje od **Sobe**":
            "Odprite področje v razdelku **Prostori**",
        "Dodajte sobo.": "Dodajte prostor.",
        "Sobe lahko predstavljajo": "Prostori lahko predstavljajo",
        "odprtih in zaprtih issues za podporo MRBS":
            "odprtih in zaprtih zahtevkov za podporo MRBS",
        "pojavila v issue": "pojavila v zahtevku",
        "težave z vsaj eno od teh oznak":
            "zahtevke z vsaj eno od teh oznak",
        ", in `custom view help`": " in `custom view help`",
        "26. julija 2026 je samo oznaka `support request` vsebovala 3076 izdaj":
            "Na dan 26. julija 2026 je imela samo oznaka `support request` 3076 zahtevkov",
        "Povezave do težav zagotavljajo izvor in ne nadomestitev trenutne reference konfiguracije.":
            "Povezave do zahtevkov dokazujejo izvor informacij, vendar ne nadomeščajo trenutne referenčne dokumentacije konfiguracije.",
    },
    "sr-Latn-RS": {
        "2. Otvoreno **Sobe**.": "2. Otvorite **Prostorije**.",
        "## Napravite sobu": "## Napravite prostoriju",
        "5. Sačuvaj sobu.": "5. Sačuvajte prostoriju.",
        "[zahtevima]": "[zahteve]",
        "Popunite [prvo podešavanje]": "Dovršite [prvo podešavanje]",
        "[1.12.2 beleške o izdanju]": "[beleške o izdanju 1.12.2]",
        "[pregled konfiguracije]": "[pregledom konfiguracije]",
        "[referenca konfiguracije]": "[referencu konfiguracije]",
        "da biste locirali relevantno podešavanje":
            "da biste pronašli relevantno podešavanje",
        "**oblast** grupiše sobe": "**Oblast** grupiše prostorije",
        "red vožnje": "raspored",
        "Podesite njegovu vremensku zonu": "Podesite njenu vremensku zonu",
        "Svaki resurs koji se može rezervisati je predstavljen kao soba.":
            "Svaki resurs koji se može rezervisati predstavljen je kao prostorija.",
        "Otvorite oblast od **Sobe**":
            "Otvorite oblast u odeljku **Prostorije**",
        "Dodajte sobu.": "Dodajte prostoriju.",
        "Sobe mogu predstavljati više od fizičkih prostorija za sastanke—na primer vozila, oprema, stolovi ili prostori za učenje.":
            "Prostorije mogu predstavljati više od fizičkih prostorija za sastanke — na primer vozila, opremu, stolove ili prostore za učenje.",
        "u očekivanoj sobi i vremenskoj zoni":
            "u očekivanoj prostoriji i vremenskoj zoni",
        "MRBS izveštava verzija 1.12.2": "MRBS izveštava verziju 1.12.2",
        "vremenska zona sobe": "vremenska zona prostorije",
        "otvorenim i zatvorenim issues za MRBS podršku":
            "otvorenim i zatvorenim zahtevima za podršku za MRBS",
        "pojavilo u issue": "pojavilo u zahtevu",
        "## Kako je odabrano ovo često pitanje": "## Kako je odabran ovaj FAQ",
        "Pregled je pokrio probleme": "Pregled je obuhvatio zahteve",
        ", i `custom view help`": " i `custom view help`",
        "Dana 26. jula 2026, samo oznaka `support request` sadržala je 3.076 issues":
            "Dana 26. jula 2026. samo oznaka `support request` sadržala je 3.076 zahteva",
        "Veze problema pružaju poreklo, a ne zamenu za trenutnu referencu konfiguracije.":
            "Veze ka zahtevima dokumentuju poreklo informacija, ali ne zamenjuju trenutnu referencu konfiguracije.",
    },
    "sv": {
        "Ett **område**": "Ett **område**",
        "2. Öppet **Rum**.": "2. Öppna **Rum**.",
        "5. Rädda rummet.": "5. Spara rummet.",
        "[krav]": "[kraven]",
        "[installationsguide]": "[installationsguiden]",
        "Fyll i [första installationen]":
            "Slutför den [första konfigurationen]",
        "[uppgraderingsguide]": "[uppgraderingsguiden]",
        "[1.12.2 release notes]": "[versionsinformationen för 1.12.2]",
        "# MRBS 1.12.2 release notes": "# Versionsinformation för MRBS 1.12.2",
        "support-issues": "supportärenden",
        "förekom i ett issue": "förekom i ett ärende",
        "innehöll etiketten `support request` enbart 3 076 nummer":
            "omfattade enbart etiketten `support request` 3 076 ärenden",
        "Problemlänkar tillhandahåller härkomst, inte en ersättning för den aktuella konfigurationsreferensen.":
            "Länkarna till ärendena dokumenterar ursprunget men ersätter inte den aktuella konfigurationsreferensen.",
    },
    "th": {
        "ติดตาม[คู่มือการติดตั้ง]": "ทำตาม[คู่มือการติดตั้ง]",
        "กรอก [การตั้งค่าครั้งแรก]": "ดำเนิน[การตั้งค่าเริ่มต้น]",
        " ให้สมบูรณ์": "ให้เสร็จสมบูรณ์",
        "อ่าน [คู่มือการอัพเกรด]": "อ่าน[คู่มือการอัปเกรด]",
        "**ห้อง**.": "**ห้อง**",
    },
    "tr": {
        "2. **Odalar**'yi açın.": "2. **Salonlar** bölümünü açın.",
        "## Bir oda oluştur": "## Bir salon oluştur",
        "5. Odayı kurtar.": "5. Salonu kaydedin.",
        "[gereksinimler](getting-started/requirements.md)'yi":
            "[Gereksinimleri](getting-started/requirements.md)",
        "[kurulum kılavuzu](getting-started/installation.md)'yi takip edin":
            "[Kurulum kılavuzunu](getting-started/installation.md) izleyin",
        "[ilk kurulum](getting-started/first-setup.md)'yi":
            "[İlk kurulumu](getting-started/first-setup.md)",
        "[yükseltme kılavuzu](operations/upgrading.md)'yı":
            "[Yükseltme kılavuzunu](operations/upgrading.md)",
        "[1.12.2 sürüm notları](reference/release-notes.md)'yi":
            "[1.12.2 sürüm notlarını](reference/release-notes.md)",
        "[konfigürasyona genel bakış](admin-guide/configuration.md)":
            "[Yapılandırmaya genel bakış](admin-guide/configuration.md)",
        "[konfigürasyon referansı](reference/configuration.md)'yi":
            "[yapılandırma referansını](reference/configuration.md)",
        "kimlik doğrulama arka ucu": "kimlik doğrulama yöntemi",
        "Bakınız [Kimlik doğrulama]": "Bkz. [Kimlik doğrulama]",
        "**alan** konumu, tarifeyi": "**Alan**, konumu, programı",
        "paylaşan odaları gruplandırır": "paylaşan salonları gruplandırır",
        "bir oda olarak temsil edilir": "bir salon olarak temsil edilir",
        "Bir oda ekleyin.": "Bir salon ekleyin.",
        "Odalar fiziksel toplantı odalarından daha fazlasını temsil edebilir; örneğin araçlar, ekipmanlar, masalar veya öğretim alanları.":
            "Salonlar fiziksel toplantı salonlarından daha fazlasını temsil edebilir; örneğin araçları, ekipmanları, masaları veya öğretim alanlarını.",
        "beklenen odada ve saat diliminde": "beklenen salonda ve saat diliminde",
    },
    "zh-Hans": {
        "2. 开放**客房**。": "2. 打开**房间**。",
        "## 选择你的道路": "## 选择适合您的路径",
        "1. 检查[要求](getting-started/requirements.md)。":
            "1. 检查[系统要求](getting-started/requirements.md)。",
        "2. 关注[安装指南](getting-started/installation.md)。":
            "2. 按照[安装指南](getting-started/installation.md)操作。",
        "3. 完成[第一次设置](getting-started/first-setup.md)。":
            "3. 完成[初始设置](getting-started/first-setup.md)。",
    },
    "zh-Hant": {
        "2. 開放**客房**。": "2. 開啟**會議室／設備**。",
        "## 創建一個房間": "## 建立會議室／設備",
        "## 選擇你的道路": "## 選擇適合您的路徑",
        "1. 檢查[要求](getting-started/requirements.md)。":
            "1. 檢查[系統需求](getting-started/requirements.md)。",
        "2. 關注[安裝指南](getting-started/installation.md)。":
            "2. 按照[安裝指南](getting-started/installation.md)操作。",
        "3. 完成[第一次設定](getting-started/first-setup.md)。":
            "3. 完成[初始設定](getting-started/first-setup.md)。",
        "5. 保存該區域。": "5. 儲存該區域。",
        "1. 從**房間**打開該區域。":
            "1. 在**會議室／設備**頁面中開啟該區域。",
        "5. 保存房間。": "5. 儲存會議室／設備。",
        "| 星期 | 幾天內審查一間房間 |":
            "| 星期 | 查看單一會議室／設備數天內的預訂 |",
        "房間": "會議室／設備",
    },
}

NAV_LABELS = [
    "Home",
    "Getting started",
    "Requirements",
    "Installation",
    "First setup",
    "User guide",
    "Calendar and navigation",
    "Create and manage bookings",
    "Recurring bookings",
    "Search and reports",
    "Administrator guide",
    "Areas and rooms",
    "Users and permissions",
    "Configuration",
    "config.inc.php in depth",
    "Custom fields",
    "Text and translations",
    "Booking policies",
    "Email notifications",
    "Authentication",
    "Choose a method",
    "Database authentication",
    "LDAP authentication",
    "External identity providers",
    "Operations",
    "Security",
    "Upgrading",
    "Multisite",
    "Troubleshooting",
    "Reference",
    "Configuration reference",
    "Frequently asked questions",
    "Release notes",
    "Original documentation",
    "Architecture",
    "Overview",
    "Introduction and goals",
    "Architecture constraints",
    "Context and scope",
    "Solution strategy",
    "Building block view",
    "Runtime view",
    "Deployment view",
    "Cross-cutting concepts",
    "Architecture decisions",
    "Quality requirements",
    "Risks and technical debt",
    "Glossary",
    "Contributing",
    "Improve this manual",
]

STRUCTURAL_PATTERNS = [
    re.compile(
        r"(?m)^[ \t]*(?:#{1,6}[ \t]+|[-*+][ \t]+|\d+\.[ \t]+|>\s+|"
        r"!!!\s+[A-Za-z0-9_-]+|\?\?\?\s+[A-Za-z0-9_-]+|===\s*|---\s*$)"
    ),
    re.compile(r"(?m)^[ \t]+"),
    re.compile(r"(?m)^\s*(?:!!!|\?\?\?)\s+[A-Za-z0-9_-]+"),
    re.compile(r"(?m)^\s*===\s*"),
    re.compile(r"(?m)^\s*\|(?:\s*:?-+:?\s*\|)+\s*$"),
]

CONTEXTUAL_PATTERNS = [
    re.compile(r"https?://[^\s)>]+"),
    re.compile(r"<[^>\n]+>"),
    re.compile(r"\{[^}\n]+\}"),
    re.compile(r":[a-z0-9_-]+:", re.IGNORECASE),
    re.compile(r"\|"),
    re.compile(r"\*\*"),
    re.compile(
        r"(?<![A-Za-z])(?:MRBS|PHP|LDAP|SAML|MySQL|PostgreSQL|PDO|SMTP|TLS|"
        r"HTTPS|HTTP|SQLSTATE|IANA)(?![A-Za-z])"
    ),
]

FENCE_RE = re.compile(r"(?ms)^[ \t]*```[^\n]*\n.*?^[ \t]*```[ \t]*$")
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
LINK_TARGET_RE = re.compile(r"(?<=\]\()[^)]+(?=\))")
HEADING_RE = re.compile(r"(?m)^(#{1,6})\s+")
TECHNICAL_RE = re.compile(
    r"(?:MRBS|PHP|LDAP|SAML|MySQL|PostgreSQL|PDO|SMTP|TLS|"
    r"HTTPS|HTTP|SQLSTATE|IANA)"
)
ENGLISH_WORD_RE = re.compile(r"[A-Za-z][A-Za-z'-]*")
ENGLISH_STOPWORDS = {
    "a", "about", "after", "all", "also", "an", "and", "any", "are", "as",
    "at", "be", "been", "before", "between", "but", "by", "can", "could",
    "each", "for", "from", "has", "have", "how", "if", "in", "into", "is",
    "it", "its", "may", "must", "not", "of", "on", "only", "or", "other",
    "should", "than", "that", "the", "their", "them", "then", "there",
    "these", "they", "this", "those", "to", "was", "were", "what", "when",
    "where", "which", "while", "who", "will", "with", "without", "would",
    "you", "your",
}
LANGUAGE_FORBIDDEN_PATTERNS = {
    "it": [
        re.compile(r"(?m);\s+[EO]\s*$"),
    ],
    "pl": [
        re.compile(r"(?m);\s+I\s*$"),
    ],
}
PLACEHOLDER_RE = re.compile(r"__ZXQ_[A-Z]{10}__")
LOOSE_PLACEHOLDER_RE = re.compile(r"__ZXQ_[A-Z]{6,16}__")
SEGMENT_RE = re.compile(r"\s*__ZXQSEG_[A-Z]{10}__\s*")
PRIVATE_VALUES: dict[str, str] = {}

SERBIAN = str.maketrans({
    "А": "A", "Б": "B", "В": "V", "Г": "G", "Д": "D", "Ђ": "Đ",
    "Е": "E", "Ж": "Ž", "З": "Z", "И": "I", "Ј": "J", "К": "K",
    "Л": "L", "Љ": "Lj", "М": "M", "Н": "N", "Њ": "Nj", "О": "O",
    "П": "P", "Р": "R", "С": "S", "Т": "T", "Ћ": "Ć", "У": "U",
    "Ф": "F", "Х": "H", "Ц": "C", "Ч": "Č", "Џ": "Dž", "Ш": "Š",
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "ђ": "đ",
    "е": "e", "ж": "ž", "з": "z", "и": "i", "ј": "j", "к": "k",
    "л": "l", "љ": "lj", "м": "m", "н": "n", "њ": "nj", "о": "o",
    "п": "p", "р": "r", "с": "s", "т": "t", "ћ": "ć", "у": "u",
    "ф": "f", "х": "h", "ц": "c", "ч": "č", "џ": "dž", "ш": "š",
})


def run(args: list[str], *, capture: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(
        args,
        cwd=REPO,
        check=True,
        text=True,
        capture_output=capture,
    )


def token_code(index: int, value: str) -> str:
    digest = hashlib.sha256(f"{index}\0{value}".encode("utf-8")).digest()
    return "".join(chr(ord("A") + (byte % 26)) for byte in digest[:10])


def base_pages() -> list[Path]:
    pages = []
    for path in sorted(DOCS.rglob("*.md")):
        if "architecture" in path.parts:
            continue
        if "." in path.stem:
            continue
        pages.append(path)
    if len(pages) != 29:
        raise RuntimeError(f"Expected 29 English source pages, found {len(pages)}")
    return pages


def protect(text: str, *, protect_inline: bool = False) -> tuple[str, dict[str, str]]:
    values: dict[str, str] = {}

    def replace_link(match: re.Match[str]) -> str:
        token = f"__ZXQ_{token_code(len(values), match.group(0))}__"
        values[token] = match.group(0)
        return token

    def replace(match: re.Match[str]) -> str:
        token = f"__ZXQ_{token_code(len(values), match.group(0))}__"
        values[token] = match.group(0)
        return token

    for pattern in STRUCTURAL_PATTERNS:
        text = pattern.sub(replace, text)
    return text, values


def reset_private_markers() -> None:
    PRIVATE_VALUES.clear()


def private_marker(value: str) -> str:
    index = len(PRIVATE_VALUES)
    salt = 0
    while True:
        digest = hashlib.sha256(
            f"{index}\0{salt}\0{value}".encode("utf-8")
        ).digest()
        number = int.from_bytes(digest[:4], "big") % 1_000_000
        marker = f"⟦{number:06d}⟧"
        if marker not in PRIVATE_VALUES:
            break
        salt += 1
    PRIVATE_VALUES[marker] = value
    return marker


def mask_contextual(text: str, *, protect_inline: bool = False) -> str:
    def replace(match: re.Match[str]) -> str:
        return private_marker(match.group(0))

    text = re.sub(r"\[([^\]\n]+)\]\(([^)\n]+)\)", replace, text)
    patterns = ([INLINE_CODE_RE] if protect_inline else []) + CONTEXTUAL_PATTERNS
    for pattern in patterns:
        text = pattern.sub(replace, text)
    return text


def restore_private_markers(text: str) -> str:
    expected = {marker[1:-1]: value for marker, value in PRIVATE_VALUES.items()}
    for match in list(re.finditer(r"⟦\s*(\d{5,9})\s*⟧?", text)):
        actual = match.group(1)
        distances = sorted(
            (edit_distance(actual, number), number)
            for number in expected
        )
        if not distances or distances[0][0] > 2:
            continue
        if len(distances) > 1 and distances[0][0] == distances[1][0]:
            continue
        text = text.replace(match.group(0), expected[distances[0][1]], 1)
    for marker, value in PRIVATE_VALUES.items():
        number = marker[1:-1]
        text = re.sub(rf"⟦\s*{number}\s*⟧", lambda _: value, text)
    return text


def edit_distance(left: str, right: str) -> int:
    previous = list(range(len(right) + 1))
    for left_index, left_char in enumerate(left, 1):
        current = [left_index]
        for right_index, right_char in enumerate(right, 1):
            current.append(min(
                current[-1] + 1,
                previous[right_index] + 1,
                previous[right_index - 1] + (left_char != right_char),
            ))
        previous = current
    return previous[-1]


def repair_tokens(text: str, expected: list[str]) -> str:
    for actual in set(LOOSE_PLACEHOLDER_RE.findall(text)):
        if actual in expected:
            continue
        distances = sorted(
            (edit_distance(actual, candidate), candidate)
            for candidate in expected
        )
        if not distances or distances[0][0] > 2:
            continue
        if len(distances) > 1 and distances[0][0] == distances[1][0]:
            raise RuntimeError(f"Ambiguous damaged token {actual}")
        text = text.replace(actual, distances[0][1])
    return text


def restore(text: str, values: dict[str, str]) -> str:
    text = repair_tokens(text, list(values))
    remaining = dict(values)
    by_value: dict[str, list[str]] = collections.defaultdict(list)
    for token, value in values.items():
        if not PLACEHOLDER_RE.search(value):
            by_value[value].append(token)
    for value, tokens in by_value.items():
        if len(tokens) < 2:
            continue
        token_pattern = re.compile("|".join(re.escape(token) for token in tokens))
        matches = list(token_pattern.finditer(text))
        expected = len(tokens)
        if len(matches) < expected:
            raise RuntimeError(
                f"Translation dropped protected value {value!r}: "
                f"expected {expected}, found {len(matches)}"
            )
        seen = 0
        def replace_equivalent(match: re.Match[str]) -> str:
            nonlocal seen
            seen += 1
            return value if seen <= expected else ""
        text = token_pattern.sub(replace_equivalent, text)
        for token in tokens:
            remaining.pop(token, None)

    for token, value in reversed(remaining.items()):
        count = text.count(token)
        if count == 0:
            raise RuntimeError(f"Translation dropped protected token {token}")
        if count > 1:
            first, remainder = text.split(token, 1)
            text = first + token + remainder.replace(token, "")
        text = text.replace(token, value)
    leftovers = PLACEHOLDER_RE.findall(text)
    if leftovers:
        raise RuntimeError(f"Unrestored placeholders: {leftovers[:5]}")
    return text


def normalize_markdown(text: str) -> str:
    # Translation engines occasionally insert a space between a Markdown link
    # label and its target. Removing only that space restores the link without
    # changing translated prose.
    return re.sub(r"\]\s+\(", "](", text)


def restore_inline_code(source: str, translated: str) -> str:
    expected = collections.Counter(INLINE_CODE_RE.findall(source))
    parts = []
    cursor = 0
    for target_match in INLINE_CODE_RE.finditer(translated):
        parts.append(translated[cursor:target_match.start()])
        value = target_match.group(0)
        if expected[value]:
            parts.append(value)
            expected[value] -= 1
        else:
            parts.append(value[1:-1])
        cursor = target_match.end()
    parts.append(translated[cursor:])
    missing = +expected
    if missing:
        raise RuntimeError(f"Inline code values missing: {dict(missing)}")
    return "".join(parts)


def protected_pieces(
    text: str,
    *,
    protect_inline: bool = False,
) -> list[tuple[bool, str]]:
    protected, values = protect(
        mask_contextual(text, protect_inline=protect_inline),
        protect_inline=False,
    )
    resolved = dict(values)
    for token, value in reversed(values.items()):
        for nested_token, nested_value in values.items():
            value = value.replace(nested_token, nested_value)
        resolved[token] = value

    pieces: list[tuple[bool, str]] = []
    pattern = re.compile(f"({PLACEHOLDER_RE.pattern})")
    for part in pattern.split(protected):
        if not part:
            continue
        if PLACEHOLDER_RE.fullmatch(part):
            pieces.append((False, resolved[part]))
        else:
            match = re.fullmatch(r"(\s*)(.*?)(\s*)", part, re.DOTALL)
            if not match:
                pieces.append((False, part))
                continue
            leading, core, trailing = match.groups()
            if leading:
                pieces.append((False, leading))
            if core:
                fragments = (
                    re.split(r"(,\s*)", core)
                    if core.count("⟦") > 6
                    else [core]
                )
                for fragment in fragments:
                    if not fragment:
                        continue
                    if re.fullmatch(r",\s*", fragment):
                        pieces.append((False, fragment))
                        continue
                    has_words = bool(re.search(r"[A-Za-z]", fragment))
                    has_private = any(
                        marker in fragment for marker in PRIVATE_VALUES
                    )
                    if has_private and not has_words:
                        pieces.append(
                            (False, restore_private_markers(fragment))
                        )
                    else:
                        pieces.append((has_words, fragment))
            if trailing:
                pieces.append((False, trailing))
    return pieces


def split_document(
    text: str,
    *,
    protect_inline: bool = False,
) -> tuple[list[tuple[bool, str]], list[str]]:
    pieces: list[tuple[bool, str]] = []
    translations: list[str] = []
    cursor = 0
    if text.startswith("---\n"):
        frontmatter_end = text.find("\n---\n", 4)
        if frontmatter_end >= 0:
            frontmatter_end += len("\n---\n")
            pieces.append((False, text[:frontmatter_end]))
            cursor = frontmatter_end
    for match in FENCE_RE.finditer(text, cursor):
        if match.start() > cursor:
            pieces.extend(split_text(
                text[cursor:match.start()],
                translations,
                protect_inline=protect_inline,
            ))
        pieces.append((False, match.group(0)))
        cursor = match.end()
    if cursor < len(text):
        pieces.extend(split_text(
            text[cursor:],
            translations,
            protect_inline=protect_inline,
        ))
    return pieces, translations


def split_text(
    text: str,
    translations: list[str],
    *,
    protect_inline: bool = False,
) -> list[tuple[bool, str]]:
    result: list[tuple[bool, str]] = []
    for part in re.split(r"(\n[ \t]*\n(?:[ \t]*\n)*)", text):
        if not part:
            continue
        if not part.strip() or re.fullmatch(r"\s*</?div[^>]*>\s*", part):
            result.append((False, part))
            continue
        is_table = all(
            not line.strip() or line.lstrip().startswith("|")
            for line in part.splitlines()
        )
        chunks = re.split(r"(\n)", part) if is_table else [coalesce_markdown_block(part)]
        for chunk in chunks:
            if chunk == "\n":
                result.append((False, chunk))
                continue
            cells = re.split(r"(\|)", chunk) if is_table else [chunk]
            for cell in cells:
                if cell == "|":
                    result.append((False, cell))
                    continue
                for translatable, value in protected_pieces(
                    cell,
                    protect_inline=protect_inline,
                ):
                    if translatable:
                        index = len(translations)
                        translations.append(value)
                        result.append((True, str(index)))
                    else:
                        result.append((False, value))
    return result


def coalesce_markdown_block(text: str) -> str:
    lines = text.splitlines()
    if len(lines) < 2:
        return text
    stripped = [line.lstrip() for line in lines]
    if all(line.startswith("|") for line in stripped):
        return text

    structural = re.compile(
        r"^(?:#{1,6}\s+|[-*+]\s+|\d+\.\s+|!!!\s+|\?\?\?\s+|===\s+|"
        r"</?[A-Za-z]|---\s*$)"
    )
    groups: list[list[str]] = []
    current: list[str] = []
    for line, content in zip(lines, stripped):
        if structural.match(content):
            if current:
                groups.append(current)
            current = [line]
        else:
            if not current:
                current = [line]
            else:
                current.append(line)
    if current:
        groups.append(current)

    output = []
    for group in groups:
        first = group[0]
        indent = first[:len(first) - len(first.lstrip())]
        joined = first.strip()
        if len(group) > 1:
            joined += " " + " ".join(line.strip() for line in group[1:])
        output.append(indent + joined)
    return "\n".join(output)


def google_request(text: str, target: str) -> str:
    query = urllib.parse.urlencode({
        "client": "gtx",
        "sl": "en",
        "tl": target,
        "dt": "t",
        "q": text,
    })
    request = urllib.request.Request(
        f"{ENDPOINT}?{query}",
        headers={"User-Agent": "Mozilla/5.0 MRBS documentation build"},
    )
    last_error: Exception | None = None
    for attempt in range(7):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                data = json.load(response)
            return "".join(item[0] for item in data[0] if item and item[0])
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as exc:
            last_error = exc
            time.sleep(min(30, 2 ** attempt))
    raise RuntimeError(f"Translation request failed: {last_error}")


def make_batches(items: list[str], limit: int = 3400) -> list[tuple[list[int], str]]:
    batches: list[tuple[list[int], str]] = []
    indexes: list[int] = []
    texts: list[str] = []
    size = 0
    for index, text in enumerate(items):
        if len(text) > limit:
            raise RuntimeError(f"Translation unit {index} is too large ({len(text)} characters)")
        extra = len(text) + 24
        if texts and size + extra > limit:
            batches.append((indexes, join_batch(texts)))
            indexes, texts, size = [], [], 0
        indexes.append(index)
        texts.append(text)
        size += extra
    if texts:
        batches.append((indexes, join_batch(texts)))
    return batches


def join_batch(texts: list[str]) -> str:
    parts = []
    for index, text in enumerate(texts):
        if index:
            parts.append(f"\n__ZXQSEG_{token_code(index, texts[index - 1])}__\n")
        parts.append(text)
    return "".join(parts)


def translate_many(items: list[str], target: str) -> list[str]:
    batches = make_batches(items)
    output: list[str | None] = [None] * len(items)

    def translate_batch(batch: tuple[list[int], str]) -> tuple[list[int], list[str]]:
        indexes, text = batch
        translated = google_request(text, target)
        parts = SEGMENT_RE.split(translated)
        if len(parts) != len(indexes):
            parts = [google_request(items[index], target) for index in indexes]
        checked = []
        for index, part in zip(indexes, parts):
            expected_markers = collections.Counter(
                re.findall(r"⟦\s*(\d{6})\s*⟧", items[index])
            )
            for _ in range(5):
                actual_markers = collections.Counter(
                    re.findall(r"⟦\s*(\d{6})\s*⟧", part)
                )
                if actual_markers == expected_markers:
                    break
                part = google_request(items[index], target)
            actual_markers = collections.Counter(
                re.findall(r"⟦\s*(\d{6})\s*⟧", part)
            )
            if actual_markers != expected_markers:
                raise RuntimeError(
                    f"Translation dropped protected markers in unit {index}: "
                    f"expected {expected_markers}, found {actual_markers}"
                )
            checked.append(part)
        return indexes, checked

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
        futures = [executor.submit(translate_batch, batch) for batch in batches]
        for future in concurrent.futures.as_completed(futures):
            indexes, parts = future.result()
            for index, translated in zip(indexes, parts):
                output[index] = restore_private_markers(translated)

    if any(item is None for item in output):
        raise RuntimeError("Translation result is incomplete")
    return [item for item in output if item is not None]


def translate_documents(code: str, config: dict[str, object]) -> list[Path]:
    sources = base_pages()
    document_data = []
    all_units: list[str] = []
    for source in sources:
        pieces, units = split_document(
            source.read_text(encoding="utf-8"),
            protect_inline=True,
        )
        offset = len(all_units)
        all_units.extend(units)
        document_data.append((source, pieces, offset, len(units)))

    print(f"[{code}] translating {len(all_units)} document blocks", flush=True)
    translated = translate_many(all_units, str(config["target"]))
    rendered: list[tuple[Path, str]] = []
    for source, pieces, offset, count in document_data:
        local = translated[offset:offset + count]
        output_parts = []
        for translatable, value in pieces:
            output_parts.append(local[int(value)] if translatable else value)
        original = source.read_text(encoding="utf-8")
        try:
            result = restore_inline_code(
                original,
                normalize_markdown("".join(output_parts)),
            )
        except RuntimeError as exc:
            raise RuntimeError(f"{source.relative_to(REPO)}: {exc}") from exc
        if config.get("transliterate_serbian"):
            result = result.translate(SERBIAN)
        target_path = source.with_name(f"{source.stem}.{code}.md")
        rendered.append((target_path, result))
    rendered = translate_link_labels(rendered, config)
    written = []
    for target_path, result in rendered:
        target_path.write_text(result, encoding="utf-8")
        written.append(target_path)
    return written


def apply_manual_refinements(code: str, paths: list[Path]) -> None:
    terms = MANUAL_TERMS[code]
    replacements = {
        "**Rooms**": f"**{terms['rooms']}**",
        "**area**": f"**{terms['area']}**",
        "**Area**": f"**{terms['area']}**",
        "**new**": f"**{terms['new']}**",
    }
    replacements.update(LANGUAGE_REFINEMENTS.get(code, {}))

    for path in paths:
        text = path.read_text(encoding="utf-8")
        for source, target in replacements.items():
            if source != target:
                text = text.replace(source, target)
        if code == "it":
            text = re.sub(r"(?m); ([EO])\s*$", lambda match: f"; {match.group(1).lower()}", text)
        elif code == "pl":
            text = re.sub(r"(?m); I\s*$", "; i", text)

        if path.name == f"areas-and-rooms.{code}.md":
            lines = text.splitlines(keepends=True)
            heading_positions = [
                index
                for index, line in enumerate(lines)
                if re.match(r"^#{1,3}\s+", line)
            ]
            if len(heading_positions) != 6:
                raise RuntimeError(
                    f"{path.relative_to(REPO)}: expected six headings"
                )
            for heading_index, value in zip(
                (0, 2, 3, 5),
                terms["headings"],
            ):
                line_index = heading_positions[heading_index]
                marker = lines[line_index].split(maxsplit=1)[0]
                newline = "\n" if lines[line_index].endswith("\n") else ""
                lines[line_index] = f"{marker} {value}{newline}"
            text = "".join(lines)

        path.write_text(text, encoding="utf-8")


def update_navigation_term(code: str) -> None:
    text = MKDOCS.read_text(encoding="utf-8")
    start_match = re.search(
        rf"(?m)^        - locale: {re.escape(code)}\n",
        text,
    )
    if not start_match:
        raise RuntimeError(f"Could not find locale block for {code}")
    next_locale = re.search(r"(?m)^        - locale: ", text[start_match.end():])
    markdown = text.find("\nmarkdown_extensions:\n", start_match.end())
    if next_locale:
        end = start_match.end() + next_locale.start()
    elif markdown >= 0:
        end = markdown + 1
    else:
        raise RuntimeError(f"Could not find end of locale block for {code}")
    block = text[start_match.start():end]
    value = json.dumps(
        MANUAL_TERMS[code]["headings"][0],
        ensure_ascii=False,
    )
    block, count = re.subn(
        r'(?m)^(\s+"Areas and rooms":\s+).*$',
        rf"\g<1>{value}",
        block,
    )
    if count != 1:
        raise RuntimeError(f"Could not update Areas and rooms navigation for {code}")
    MKDOCS.write_text(
        text[:start_match.start()] + block + text[end:],
        encoding="utf-8",
    )


def translate_link_labels(
    documents: list[tuple[Path, str]],
    config: dict[str, object],
) -> list[tuple[Path, str]]:
    link_re = re.compile(r"(?<!!)\[([^\]\n]+)\]\(([^)\n]+)\)")
    labels: list[str] = []
    for _, text in documents:
        labels.extend(match.group(1) for match in link_re.finditer(text))
    unique_labels = list(dict.fromkeys(labels))
    translated = translate_preserving_strings(
        unique_labels,
        str(config["target"]),
        protect_inline=True,
    )
    replacements = {}
    for source, target in zip(unique_labels, translated):
        target = target.strip()
        if config.get("transliterate_serbian"):
            target = target.translate(SERBIAN)
        replacements[source] = target

    result = []
    for path, text in documents:
        def replace(match: re.Match[str]) -> str:
            return f"[{replacements[match.group(1)]}]({match.group(2)})"
        result.append((path, link_re.sub(replace, text)))
    return result


def translate_preserving_strings(
    items: list[str],
    target: str,
    *,
    protect_inline: bool = False,
) -> list[str]:
    structures: list[list[tuple[bool, str]]] = []
    units: list[str] = []
    for item in items:
        structure: list[tuple[bool, str]] = []
        for translatable, value in protected_pieces(
            item,
            protect_inline=protect_inline,
        ):
            if translatable:
                index = len(units)
                units.append(value)
                structure.append((True, str(index)))
            else:
                structure.append((False, value))
        structures.append(structure)
    translated = translate_many(units, target)
    output = []
    for structure in structures:
        output.append("".join(
            translated[int(value)] if translatable else value
            for translatable, value in structure
        ))
    return output


def translate_navigation(config: dict[str, object]) -> dict[str, str]:
    translated = translate_preserving_strings(NAV_LABELS, str(config["target"]))
    result = {}
    for source, target in zip(NAV_LABELS, translated):
        target = target.strip()
        if config.get("transliterate_serbian"):
            target = target.translate(SERBIAN)
        result[source] = target
    return result


def add_language_config(
    code: str,
    config: dict[str, object],
    nav: dict[str, str],
) -> None:
    text = MKDOCS.read_text(encoding="utf-8")
    if re.search(rf"^\s+- locale: {re.escape(code)}\s*$", text, re.MULTILINE):
        raise RuntimeError(f"Locale {code} is already configured")
    lines = [
        f"        - locale: {code}",
        f"          name: {config['name']}",
        "          build: true",
    ]
    if config.get("theme"):
        lines.extend([
            "          theme:",
            f"            language: {config['theme']}",
        ])
    lines.append("          nav_translations:")
    for source in NAV_LABELS:
        key = json.dumps(source, ensure_ascii=False)
        value = json.dumps(nav[source], ensure_ascii=False)
        lines.append(f"            {key}: {value}")
    block = "\n".join(lines) + "\n"
    marker = "\nmarkdown_extensions:\n"
    if marker not in text:
        raise RuntimeError("Could not locate markdown_extensions in mkdocs.yml")
    MKDOCS.write_text(text.replace(marker, "\n" + block + marker, 1), encoding="utf-8")
    sort_language_config()


def language_sort_key(block: str) -> tuple[int, str]:
    locale_match = re.search(r"(?m)^        - locale: (.+)$", block)
    name_match = re.search(r"(?m)^          name: (.+)$", block)
    if not locale_match or not name_match:
        raise RuntimeError("Could not read locale metadata from mkdocs.yml")
    locale = locale_match.group(1).strip()
    name = name_match.group(1).strip()
    normalized = unicodedata.normalize("NFKD", name)
    comparable = "".join(
        char for char in normalized if not unicodedata.combining(char)
    ).casefold()
    return (0 if locale == "en" else 1, comparable)


def sort_language_config() -> None:
    text = MKDOCS.read_text(encoding="utf-8")
    marker = "      languages:\n"
    start = text.find(marker)
    if start < 0:
        raise RuntimeError("Could not locate i18n languages in mkdocs.yml")
    start += len(marker)
    end = text.find("\nmarkdown_extensions:\n", start)
    if end < 0:
        raise RuntimeError("Could not locate the end of i18n languages")
    section = text[start:end]
    starts = list(re.finditer(r"(?m)^        - locale: ", section))
    if not starts:
        raise RuntimeError("No i18n locale blocks found in mkdocs.yml")
    prefix = section[:starts[0].start()]
    blocks = [
        section[match.start():(
            starts[index + 1].start()
            if index + 1 < len(starts)
            else len(section)
        )]
        for index, match in enumerate(starts)
    ]
    ordered = "".join(sorted(blocks, key=language_sort_key))
    MKDOCS.write_text(
        text[:start] + prefix + ordered + text[end:],
        encoding="utf-8",
    )


def remove_language_config(code: str) -> None:
    text = MKDOCS.read_text(encoding="utf-8")
    start_match = re.search(
        rf"(?m)^        - locale: {re.escape(code)}\n",
        text,
    )
    if not start_match:
        return
    next_locale = re.search(r"(?m)^        - locale: ", text[start_match.end():])
    markdown = text.find("\nmarkdown_extensions:\n", start_match.end())
    if next_locale:
        end = start_match.end() + next_locale.start()
    elif markdown >= 0:
        end = markdown + 1
    else:
        raise RuntimeError(f"Could not find end of locale block for {code}")
    MKDOCS.write_text(text[:start_match.start()] + text[end:], encoding="utf-8")


def exact_items(pattern: re.Pattern[str], text: str) -> collections.Counter[str]:
    return collections.Counter(pattern.findall(text))


def prose_for_language_check(text: str) -> str:
    text = FENCE_RE.sub(" ", text)
    text = INLINE_CODE_RE.sub(" ", text)
    text = re.sub(r"!\[[^\]\n]*\]\([^)\n]+\)", " ", text)
    text = re.sub(r"\[([^\]\n]+)\]\([^)\n]+\)", r" \1 ", text)
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"<[^>\n]+>", " ", text)
    text = re.sub(r":[a-z0-9_-]+:", " ", text, flags=re.IGNORECASE)
    return re.sub(r"\s+", " ", text)


def untranslated_english_sequences(original: str, translated: str) -> list[str]:
    source_words = [
        word.lower()
        for word in ENGLISH_WORD_RE.findall(prose_for_language_check(original))
    ]
    target = f" {prose_for_language_check(translated).lower()} "
    matches = []
    for index in range(len(source_words) - 3):
        words = source_words[index:index + 4]
        if sum(word in ENGLISH_STOPWORDS for word in words) < 2:
            continue
        phrase = " ".join(words)
        if f" {phrase} " in target:
            matches.append(phrase)
    return list(dict.fromkeys(matches))


def validate_distinct_language(code: str, paths: list[Path]) -> None:
    translated = [path.read_text(encoding="utf-8") for path in paths]
    for other_code in LANGUAGES:
        if other_code == code:
            continue
        other_paths = [
            path.with_name(
                path.name.removesuffix(f".{code}.md") + f".{other_code}.md"
            )
            for path in paths
        ]
        if not all(path.is_file() for path in other_paths):
            continue
        other = [path.read_text(encoding="utf-8") for path in other_paths]
        if translated == other:
            raise RuntimeError(
                f"{code}: all translated pages are identical to {other_code}"
            )


def validate_language(code: str, paths: list[Path]) -> None:
    if len(paths) != 29:
        raise RuntimeError(f"{code}: expected 29 translated files, found {len(paths)}")
    for target in paths:
        source_name = target.name.removesuffix(f".{code}.md") + ".md"
        source = target.with_name(source_name)
        original = source.read_text(encoding="utf-8")
        translated = target.read_text(encoding="utf-8")
        checks = [
            ("code fences", exact_items(FENCE_RE, original), exact_items(FENCE_RE, translated)),
            ("inline code", exact_items(INLINE_CODE_RE, original), exact_items(INLINE_CODE_RE, translated)),
            ("link targets", exact_items(LINK_TARGET_RE, original), exact_items(LINK_TARGET_RE, translated)),
            ("heading levels", exact_items(HEADING_RE, original), exact_items(HEADING_RE, translated)),
            ("technical names", exact_items(TECHNICAL_RE, original), exact_items(TECHNICAL_RE, translated)),
        ]
        for label, expected, actual in checks:
            if expected != actual:
                raise RuntimeError(f"{target.relative_to(REPO)}: changed {label}")
        if "__ZXQ" in translated or "⟦" in translated:
            raise RuntimeError(f"{target.relative_to(REPO)}: placeholder remains")
        if original == translated:
            raise RuntimeError(f"{target.relative_to(REPO)}: content was not translated")
        untranslated_ui_markers = ["**Rooms**", "**new**"]
        if str(MANUAL_TERMS[code]["area"]).casefold() != "area":
            untranslated_ui_markers.extend(("**area**", "**Area**"))
        for marker in untranslated_ui_markers:
            if marker in translated:
                raise RuntimeError(
                    f"{target.relative_to(REPO)}: untranslated UI term {marker!r}"
                )
        untranslated = untranslated_english_sequences(original, translated)
        if untranslated:
            raise RuntimeError(
                f"{target.relative_to(REPO)}: untranslated English text "
                f"({untranslated[0]!r})"
            )
        for pattern in LANGUAGE_FORBIDDEN_PATTERNS.get(code, []):
            match = pattern.search(translated)
            if match:
                raise RuntimeError(
                    f"{target.relative_to(REPO)}: translation artifact "
                    f"{match.group(0)!r}"
                )
    validate_distinct_language(code, paths)


def commit_language(
    code: str,
    config: dict[str, object],
    paths: list[Path],
    *,
    amend: bool = False,
    refinement: bool = False,
) -> None:
    run(["git", "add", "mkdocs.yml", *[str(path.relative_to(REPO)) for path in paths]])
    run(["git", "diff", "--cached", "--check"])
    if amend:
        run(["git", "commit", "--amend", "--no-edit"])
    else:
        action = "refine" if refinement else "add"
        run([
            "git", "commit", "-m",
            f"docs(i18n): {action} {config['english']} manual",
        ])


def process(code: str, *, amend: bool = False) -> None:
    reset_private_markers()
    config = LANGUAGES[code]
    remove_language_config(code)
    paths = translate_documents(code, config)
    apply_manual_refinements(code, paths)
    print(f"[{code}] translating navigation", flush=True)
    nav = translate_navigation(config)
    nav["Areas and rooms"] = MANUAL_TERMS[code]["headings"][0]
    add_language_config(code, config, nav)
    validate_language(code, paths)
    print(f"[{code}] running strict build", flush=True)
    build = run([".venv/bin/mkdocs", "build", "--strict"], capture=True)
    if "WARNING" in build.stdout or "WARNING" in build.stderr:
        # Material's informational MkDocs 2 banner is emitted independently and
        # does not use the normal warning token. Any real warning is a failure.
        raise RuntimeError(f"{code}: build emitted a warning")
    commit_language(code, config, paths, amend=amend)
    print(f"[{code}] committed", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Translate the English MRBS manual, validate it, run a strict "
            "MkDocs build, and create one commit per language."
        ),
        epilog=(
            "Use 'all' instead of language codes to process every configured "
            "target language."
        ),
    )
    parser.add_argument(
        "--resume",
        action="store_true",
        help="validate, build, and commit already generated target files",
    )
    parser.add_argument(
        "--replace",
        action="store_true",
        help="allow a dirty tree and replace generated files for the target language",
    )
    parser.add_argument(
        "--amend",
        action="store_true",
        help="amend HEAD instead of creating a new language commit",
    )
    parser.add_argument(
        "codes",
        nargs="+",
        help="language code(s) from LANGUAGES, or 'all'",
    )
    args = parser.parse_args()
    codes = list(LANGUAGES) if args.codes == ["all"] else args.codes
    unknown = [code for code in codes if code not in LANGUAGES]
    if unknown:
        raise SystemExit(f"Unknown language codes: {', '.join(unknown)}")
    status = run(["git", "status", "--porcelain"], capture=True).stdout.strip()
    if status and not (args.resume or args.replace):
        raise SystemExit("Working tree must be clean before translation")
    for code in codes:
        if args.resume:
            config = LANGUAGES[code]
            paths = [
                source.with_name(f"{source.stem}.{code}.md")
                for source in base_pages()
            ]
            for path in paths:
                path.write_text(
                    normalize_markdown(path.read_text(encoding="utf-8")),
                    encoding="utf-8",
                )
            apply_manual_refinements(code, paths)
            update_navigation_term(code)
            validate_language(code, paths)
            print(f"[{code}] running strict build", flush=True)
            run([".venv/bin/mkdocs", "build", "--strict"], capture=True)
            commit_language(
                code,
                config,
                paths,
                amend=args.amend,
                refinement=True,
            )
            print(f"[{code}] committed", flush=True)
        else:
            process(code, amend=args.amend)


if __name__ == "__main__":
    main()
