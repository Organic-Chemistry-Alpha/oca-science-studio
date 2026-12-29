# OCA Science Studio 1.2 • Koszt odtworzenia

29 grudnia 2026 · model budżetowy dla zamawiającego · kwoty netto w walucie wykonawcy

[English](Estimate-EN.md) · [Kalkulator PL/EN](OCA-Web-Costs.html) • Pobierz i otwórz plik w przeglądarce.

**Bazowo 391 000 PLN** za wszystkie pakiety z wdrożeniami przy dostarczonym rdzeniu. W tej kwocie 176 000 PLN przypada na nową część WWW. Odtworzenie całej platformy od podstaw razem ze wszystkimi pakietami i wdrożeniami to **3 643 500 PLN**.

## Porównanie budżetów netto

Każdy wiersz obejmuje pracę zespołu w jednym kraju. Zakresy są zagnieżdżone. Wariant A zawiera siedem wcześniejszych formatów oraz dodatek WWW. B zawiera A.

### A · Wszystkie pakiety i wdrożenia

| Kraj i waluta | Niski | Bazowy | Wysoki |
|---|---:|---:|---:|
| Polska · PLN | 180 000 | 391 000 | 774 000 |
| Niemcy · EUR | 117 000 | 211 140 | 464 400 |
| USA · USD | 126 000 | 273 700 | 541 800 |

### B · Cała platforma wraz z A

| Kraj i waluta | Niski | Bazowy | Wysoki |
|---|---:|---:|---:|
| Polska · PLN | 1 534 000 | 3 643 500 | 7 548 000 |
| Niemcy · EUR | 997 100 | 1 967 490 | 4 528 800 |
| USA · USD | 1 073 800 | 2 550 450 | 5 283 600 |

### W tym tylko nowe prace WWW

| Kraj i waluta | Niski | Bazowy | Wysoki |
|---|---:|---:|---:|
| Polska · PLN | 80 000 | 176 000 | 360 000 |
| Niemcy · EUR | 52 000 | 95 040 | 216 000 |
| USA · USD | 56 000 | 123 200 | 252 000 |

### W tym poprzednie siedem formatów

| Kraj i waluta | Niski | Bazowy | Wysoki |
|---|---:|---:|---:|
| Polska · PLN | 100 000 | 215 000 | 414 000 |
| Niemcy · EUR | 65 000 | 116 100 | 248 400 |
| USA · USD | 70 000 | 150 500 | 289 800 |

## Co obejmuje koszt

Zakres A zakłada sprawny rdzeń aplikacji, udostępnione dane, materiały i prawa do dystrybucji. Wykonawca buduje wspólny proces wydawniczy od zera. Powstają cztery pakiety komputerowe, APK na Androida, PWA dla iOS oraz archiwum do czytnika Kiwix. Łącznie to siedem formatów dla pięciu rodzin systemów. Na iOS wycena obejmuje uruchomienie PWA na HTTPS. Publikacja natywnej aplikacji w App Store wymagałaby oddzielnej wyceny. W 1.2 dodano integracje WordPress i forum, wspólny instalator danych, jeden serwis WordPress, jedno forum oraz publikację materiałów PL/EN i dwóch kafelków. To łącznie dziewięć pakietów. Model dotyczy OCA Science Studio. Nie obejmuje budowy sklepów ani pozostałych repozytoriów.

Zakres B obejmuje opracowanie porównywalnego oprogramowania i publikacji od podstaw przy wykorzystaniu dostępnych bibliotek oraz legalnie pozyskanych danych referencyjnych. Zakładamy 36 928 kart, trzy atlasy po ok. 38 tys. stron w każdym języku, katalog wielojęzyczny, modele interaktywne, pracownie naukowe oraz około 110 plików wideo z wersjami językowymi. Skład stron i część produkcji filmów są zautomatyzowane. Liczba kart nie przesądza o liczbie unikatowych substancji ani zweryfikowanych geometrii.

## Jak powstał szacunek

Budżet kraju = suma osobogodzin × założona stawka zespołu w tym samym wariancie. Przyjęto identyczny nakład pracy we wszystkich krajach. Kwoty są wynikiem mnożenia, a ich dokładność do jednostki waluty służy wyłącznie kontroli obliczeń. Brak przeliczania walut oraz osobnej marży lub rezerwy.

- **Niski** zakłada czyste źródła, sprawdzone biblioteki i jeden cykl poprawek.
- **Bazowy** uwzględnia typowe wyjątki w danych oraz dwie rundy testów i poprawek.
- **Wysoki** zakłada więcej rozbieżności, większy udział specjalistów i dodatkowe konfiguracje urządzeń. Rzeczywisty koszt może przekroczyć ten poziom.

### Założone stawki wykonawcy za godzinę

| Kraj i waluta | Niski | Bazowy | Wysoki |
|---|---:|---:|---:|
| Polska · PLN/h | 200 | 250 | 300 |
| Niemcy · EUR/h | 130 | 135 | 180 |
| USA · USD/h | 140 | 175 | 210 |

Cenniki dotyczą usług firm. Na ich podstawie wybrano orientacyjne stawki dla całego zespołu, w tym pracy eksperckiej. Dostawcy wyceniają różne role i zakresy. Godziny to założenia projektowe o ograniczonej pewności. Nie uzyskano ofert wiążących ani reprezentatywnej średniej rynkowej. To koszt odtworzenia. Nie określa wartości praw, spółki, kwoty poszukiwanego finansowania ani poniesionych wydatków. W USA skrajne warianty są testem wrażliwości ±20% wobec 175 USD/h.

## Nakład według zadań

### A · Wszystkie pakiety i wdrożenia

| Praca w osobogodzinach | Niski | Bazowy | Wysoki |
|---|---:|---:|---:|
| Audyt aplikacji, praw do plików i wymagań | 40 | 64 | 96 |
| Wspólny proces budowania, kontrola danych i integralności | 56 | 96 | 160 |
| Windows EXE, podpis i deinstalacja | 32 | 56 | 88 |
| macOS PKG, Developer ID i notaryzacja | 48 | 72 | 112 |
| Linux DEB i RUN, zależności i deinstalacja | 32 | 48 | 80 |
| Android APK, WebView, obsługa klucza wydawcy | 48 | 80 | 120 |
| iOS PWA, konfiguracja HTTPS i pamięć offline | 48 | 80 | 128 |
| Archiwum Kiwix ZIM, indeks i test otwarcia | 32 | 56 | 88 |
| Testy na urządzeniach, aktualizacje i awarie sieci | 80 | 152 | 240 |
| Poprawki, testy regresji, instrukcje PL i EN | 48 | 96 | 168 |
| Koordynacja, odbiór i przekazanie wydania | 36 | 60 | 100 |
| **7 formatów** | 500 | 860 | 1 380 |
| Wspólna warstwa osadzania, odsyłacze, cytowanie i integralność | 64 | 112 | 192 |
| WordPress, blok, panel, WP-CLI i przywracanie | 96 | 168 | 280 |
| Fora, dział Discourse, phpBB, komponent WWW i adaptery | 128 | 224 | 384 |
| Testy integracji, dostępność, bezpieczeństwo i poprawki | 56 | 96 | 168 |
| Wdrożenie i odbiór jednej witryny WordPress i jednego forum | 32 | 64 | 112 |
| Dwa kafelki sklepowe oraz aktualizacja GitHub i Patronite PL/EN | 24 | 40 | 64 |
| **Nowe prace WWW** | 400 | 704 | 1 200 |
| **Razem A** | 900 | 1 564 | 2 580 |

### Prace nad produktem przed dystrybucją

| Praca w osobogodzinach | Niski | Bazowy | Wysoki |
|---|---:|---:|---:|
| Projekt architektury, interfejsu i dostępności | 320 | 560 | 880 |
| Import danych, identyfikatory, pochodzenie i wyjątki | 650 | 1 100 | 1 800 |
| Wyszukiwarka, indeksy i obsługa wielu języków | 450 | 850 | 1 400 |
| Modele 2D i 3D, geometria, prezentacja MEP i ESP | 950 | 1 650 | 2 650 |
| Atlasy mózgu, siatki i warstwy referencyjne | 550 | 1 000 | 1 700 |
| Pozostałe pracownie, projekty, dziennik i eksport | 800 | 1 400 | 2 250 |
| Skład automatyczny i kontrola atlasów PDF w PL, DE i EN | 400 | 750 | 1 250 |
| Szablony lekcji i produkcja materiałów audiowizualnych | 450 | 900 | 1 600 |
| Testy logiki naukowej i odtwarzalności na próbie | 500 | 900 | 1 500 |
| Zarządzanie produktem i dokumentacja techniczna | 450 | 800 | 1 350 |
| Przegląd kart i obsługa wykrytych anomalii | 1 250 | 3 100 | 6 200 |
| **Razem prace przed dystrybucją** | 6 770 | 13 010 | 22 580 |
| **Razem B, w tym A** | 7 670 | 14 574 | 25 160 |

## Co najbardziej zmienia wynik

Na przegląd i obsługę wyjątków przewidziano średnio około 2, 5 lub 10 minut na kartę, z zaokrągleniem roboczego budżetu do 1 250, 3 100 lub 6 200 godzin. To wstępna kontrola danych, bez indywidualnej recenzji wyników badań i bez sprawdzania każdej karty na każdym urządzeniu.

Jedna dodatkowa minuta na kartę to 36 928 ÷ 60 ≈ 615,5 godziny. Przy stawkach bazowych zwiększa to koszt B o około 154 tys. PLN, 83 tys. EUR lub 108 tys. USD. Zmiana samej stawki zespołu o 10% zmienia budżet o 10%.

Przed zleceniem warto zmierzyć czas pracy nad próbą łącznie 200 kart, dobranych proporcjonalnie do liczebności grup danych, a osobno zbadać rzadkie błędy identyfikatorów i geometrii. Następnie należy uzgodnić listę urządzeń i zebrać trzy oferty na ten sam zakres. Odbiór powinien uwzględniać porównanie pełnego wykazu zasobów, działanie po odłączeniu sieci, podpisy, aktualizację i odtworzenie przykładowego projektu. To kryteria przyszłego zlecenia.

## Poza budżetem

VAT i podatki od sprzedaży, sprzęt, certyfikaty i konta deweloperskie, hosting i utrzymanie po premierze, licencje i zakup praw, obsługa prawna, kampanie i pozostałe wdrożenia sklepowe, redakcja ekspercka we wszystkich językach, pozyskanie nowych danych doświadczalnych, pełne obliczenia DFT z kosztem infrastruktury, niezależna replikacja całego katalogu i walidacja kliniczna. Prace konfiguracyjne związane z podpisami uwzględniono pod warunkiem udostępnienia przez wydawcę odpowiednich uprawnień.

## Publiczne cenniki wykorzystane do modelu

- [Wilda Software](https://wildasoftware.pl/cennik) — programowanie 200, analiza 250, zaawansowane prace rozwojowe 300 PLN/h
- [ambarics](https://ambarics.com/wp-content/uploads/2026/02/Preisliste_2026.01_short_Homepage.pdf#page=2) — programista 130, starszy programista 180 EUR/h
- [Montastec](https://montastec.de/preisliste-dienstleistungen/) — programowanie 135, doradztwo 180 EUR/h
- [Taliferro Group](https://taliferro.com/support-material/taliferro-group-pricing.html) — 175 USD/h za prace obejmujące analizę, programowanie, testy i zarządzanie
