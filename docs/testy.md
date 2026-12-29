# Próba pierwszego wejścia i powtarzalność obliczeń

## Test A · od filmu do karty

Wybierz odcinek 01 z [galerii](filmy.md). Na potrzeby próby użyj bezpośrednio odsyłaczy do [REG-5635 w OCA](https://organicchemistryalpha.com/sekcja-naukowa/?oca_lang=pl#REG-5635) i [REG-5635 w LIDO](https://lidocaineshop.com/sekcja-naukowa/?oca_lang=pl#REG-5635). Osobno sprawdź, dokąd prowadzi przycisk Studio dostępny w filmie. Jeśli prowadzi do katalogu ogólnego, odnotuj to.

1. W każdej domenie otwórz stronę na telefonie oraz komputerze, bez logowania. Opisz przeglądarkę i rodzaj połączenia. Nie ujawniaj adresów urządzeń.
2. Dla każdej konfiguracji wykonaj trzy pierwsze otwarcia w nowych sesjach przeglądarki. Zanotuj, czy pokazana jest właściwa karta i czy model reaguje na obrót. Sprawdź zmianę między 2D, 3D i MEP.
3. Przy błędzie zachowaj wynik i osobno zanotuj skutek odświeżenia. Nie zastępuj nieudanej próby wynikiem z ponowienia.
4. Odmierz czas od wybrania odsyłacza do pierwszego świadomego obrotu modelu. Po 30 sekundach oznacz przekroczenie limitu testowego. Jest to założenie testu użytkowego, a nie norma wydajności.

| Data i wersja | Domena | Urządzenie i przeglądarka | Kod | Próba | Gotowy w 30 s? | Czas [s] | Wynik po odświeżeniu | Błąd |
|---|---|---|---|---:|---|---:|---|---|
| | | | REG-5635 | 1 | | | | |

Raportuj udane pierwsze wejścia względem wszystkich prób, medianę czasu udanych prób i liczbę przekroczeń. Rozdziel konfiguracje. Dla dwóch domen, dwóch klas urządzeń i trzech powtórzeń otrzymasz 12 prób. **Proponowany warunek promocji** to 12 poprawnych pierwszych wejść. Mała próba nie wystarcza do wyznaczenia niezawodności dla wszystkich urządzeń.

## Test B · obliczenia

Uruchom [GEO-01](../replication/README.md) i sprawdź każde pole względem wzorca. Zapisz wersję Python, wersję pakietu i największą różnicę. Powtórzenie programu projektu i niezależną implementację raportuj oddzielnie. Pomyślny test B nie zastępuje testu A.

[Zgłoś obserwację](../CONTRIBUTING.md) · [Plan rozwoju](plan.md)
