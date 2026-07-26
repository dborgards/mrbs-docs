# Rezerwacje powtarzające się

Rezerwacje cykliczne tworzą serię z jednego formularza rezerwacji. Są przydatne podczas cotygodniowych spotkań zespołu, miesięcznych przeglądów, okresów nauczania i innych regularnych wydarzeń.

## Utwórz serię

Kiedy dostępna jest nawrót:

1. Utwórz rezerwację normalnie.
2. Włącz opcję powtarzania.
3. Wybierz wzór i interwał powtarzania.
4. Ustaw datę zakończenia serii.
5. Przejrzyj wygenerowane daty i zapisz.

Dokładne oferowane wzorce zależą od skonfigurowanego trybu kalendarza.

## Pozycje miesięczne

MRBS rozróżnia numerowany dzień tygodnia i ostatni dzień tygodnia miesiąca.

- **Piąty poniedziałek** tworzy wystąpienie tylko w miesiącach zawierających pięć poniedziałków.
- **Ostatni poniedziałek** wykorzystuje czwarty poniedziałek, podczas gdy miesiąc ma tylko cztery.

To samo rozróżnienie dotyczy liczenia wstecz od końca miesiąca.

## Konflikty i ograniczenia

Każde wygenerowane wystąpienie jest sprawdzane. Seria może zakończyć się niepowodzeniem, gdy:

- jeden lub więcej terminów koliduje z istniejącą rezerwacją;
- zdarzenie narusza politykę lokalną;
- seria przekracza skonfigurowaną maksymalną liczbę wpisów; Lub
- żądana data końcowa wypada poza dozwolonym oknem rezerwacji.

MRBS 1.12.2 domyślnie ustawia maksymalnie 366 wygenerowanych wpisów. Administratorzy mogą zmienić `$max_rep_entrys`, ale powinni zachować praktyczny limit, aby zapobiec przypadkowym dużym seriom.

## Zmień lub usuń serię

Podczas edycji lub usuwania powtarzającej się rezerwacji MRBS rozróżnia pojedyncze wystąpienie od serii.

Użyj zmiany jednorazowej w przypadku wyjątku, takiego jak przeniesione spotkanie. Zmień serię, gdy zmieni się sam harmonogram.

!!! warning

    Przed usunięciem lub istotną zmianą długotrwałej serii sprawdź, czy poszczególne wystąpienia nie zostały już zmodyfikowane. Działanie obejmujące całą serię może wpłynąć na większą liczbę rezerwacji, niż było to zamierzone.