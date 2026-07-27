# Javítsa ezt a kézikönyvet

A kézikönyv Markdown néven van karbantartva a `docs/` könyvtárban, és az MkDocs segítségével készült.

## Helyi előnézet

Hozzon létre egy virtuális környezetet, és telepítse a dokumentációs függőségeket:

```console
python3 -m venv .venv
. .venv/bin/activate
pip install --requirement requirements-docs.txt
mkdocs serve
```

Nyissa meg az MkDocs által kinyomtatott helyi címet. Az előnézet újraépül, ha egy forrásfájl megváltozik.

## Érvényesítse a webhelyet

Lehívási kérelem megnyitása előtt:

```console
mkdocs build --strict
```

A szigorú összeállítás hiányzó navigációs bejegyzéseket, az MkDocs által észlelt érvénytelen hivatkozásokat és konfigurációs figyelmeztetéseket jelent.

## Az írás alapelvei

- Írjon konkrét feladatra és közönségre.
- Adja meg az MRBS verziót, ha a viselkedés kiadás-specifikus.
- Inkább a tesztelt példákat részesítse előnyben a kimerítő listákkal szemben.
- Soha ne adjon meg valós hitelesítő adatokat vagy privát foglalási adatokat.
- Kapcsolja össze a kapcsolódó feladatokat a nagy szakaszok megkettőzése helyett.
- Ha lehetséges, frissítse az összes elérhető fordítást.

## Fordítások

Az angol a referenciaszöveg. A német, francia és spanyol oldalak ugyanazt a relatív elérési utat használják nyelvi utótaggal:

```text
installation.md
installation.de.md
installation.fr.md
installation.es.md
```

Ha a fordítás hiányzik, a webhely angol nyelvű lesz. A fordításnak meg kell őriznie a kódot, a beállításneveket, a figyelmeztetéseket és a hivatkozásokat, miközben természetes terminológiát használ a célnyelven.

## Hatály

Ez a dokumentációs fa az MRBS 1.12.2. A későbbi kiadást leíró módosításoknak frissíteni kell a látható verzió hatókörét, vagy azokat az adott kiadás dokumentációjában kell kidolgozni.