# Karta badania GEO-01

**Teza do sprawdzenia.** Sztywny obrót zachowuje kąt w przestrzeni. Przy rzucie na płaszczyznę ten sam układ może wyglądać inaczej.

**Konkurencyjne wyjaśnienie.** Jeśli zmieniają się też długości ramion albo kąt w 3D, trzeba sprawdzić, czy program wykonuje wyłącznie obrót, czy modyfikuje współrzędne w innym celu. Powtórz obliczenia na niezmienionym wejściu. [Testy](../tests/test_geometry.py) sprawdzają odległości i kąty osobno.

| Rodzaj informacji | Przykład | Granica wnioskowania |
|---|---|---|
| Dane eksperymentalne | Geometria odniesienia z bazy NIST CCCBDB | Sprawdź tożsamość molekuły, stan i źródło wartości |
| Wynik obliczeń | Kąt wyliczony z trzech współrzędnych | Dotyczy dokładnie tego zestawu punktów |
| Model przybliżony | Mapa MEP z ładunków Gasteigera | Skala, powierzchnia i metoda decydują o porównywalności |
| Hipoteza | Domniemana przyczyna rozbieżności | Zapisz warunek, który ją podważy |
| Symulacja dydaktyczna | Obrót idealizowanego modelu GEO-01 | Nie opisuje dynamiki fizycznej wiązań |
| Brak danych | Źródło nie podaje niepewności | Pozostaw brak jawny, nie wpisuj zera |

## Źródła i metryka

1. **NIST CCCBDB, H₂O**. [Eksperymentalna geometria wody](https://cccbdb.nist.gov/listgeomexpx.asp?casno=7732185). Wiersz aHOH podaje kąt równowagowy 104,5°.
2. **NIST CCCBDB, CO₂**. [Dane eksperymentalne dwutlenku węgla](https://cccbdb.nist.gov/exp2x.asp?casno=124389). Wiersz aOCO wskazuje 180°.
3. **OCA**. [Założenia i współrzędne](../replication/README.md), [algorytm](../replication/geometry.py) i [kryterium zgodności](../replication/reference.json). To przykład dydaktyczny skonstruowany na podstawie przyjętych kątów.
4. **Atlasy**. [OCA](https://organicchemistryalpha.com/sekcja-naukowa/?oca_lang=pl#REG-5635) i [LIDO](https://lidocaineshop.com/sekcja-naukowa/?oca_lang=pl#REG-5635), karta REG-5635. Dwa miejsca dostępu do tego samego materiału nie stanowią dwóch niezależnych potwierdzeń.

W kolejnych pracach zapisuj datę dostępu, wersję, konkretny fragment źródła lub numer tabeli i DOI, jeżeli istnieje. Dla kopii danych sprawdź możliwość ich redystrybucji. Dla własnego wyniku dołącz również środowisko, parametry i niepewność, jeśli da się ją oszacować.

## Osobny temat do weryfikacji

[Opis audytu modeli OCA](https://patronite.pl/post/109052/audyt-32-458-modeli-ten-sam-licznik-szesc-innych-wynikow) pokazuje, dlaczego porównuje się także identyfikatory rekordów. Przy weryfikacji opublikuj oba zbiory identyfikatorów, wersję danych, kryterium oraz liczby kart dodanych i usuniętych. Ostrzeżenie filtra wymaga interpretacji. GEO-01 nie odtwarza tego audytu.

[Początek projektu](../README.md)
