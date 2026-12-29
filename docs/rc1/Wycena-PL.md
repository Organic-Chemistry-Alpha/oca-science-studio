# Koszt odtworzenia OCA Science Studio

29 grudnia 2026 · model budżetowy dla zamawiającego · kwoty netto w walucie wykonawcy

[English](Estimate-EN.md) · [Kalkulator PL/EN](OCA-Costs.html) — pobierz plik HTML i otwórz go w przeglądarce.

Przy gotowej aplikacji budżet bazowy na zbudowanie i odbiór dystrybucji od zera wynosi **215 tys. PLN** w Polsce. Stworzenie porównywalnego produktu od podstaw razem z dystrybucją to około **3,47 mln PLN**. Dwa zakresy odpowiadają na różne pytania. Kwota B zawiera A w całości.

## Porównanie budżetów netto

### A · Dystrybucja gotowej aplikacji

| Kraj i waluta | Niski | Bazowy | Wysoki |
|---|---:|---:|---:|
| Polska · PLN | 100 000 | 215 000 | 414 000 |
| Niemcy · EUR | 65 000 | 116 100 | 248 400 |
| USA · USD | 70 000 | 150 500 | 289 800 |

### B · Cała platforma z dystrybucją

| Kraj i waluta | Niski | Bazowy | Wysoki |
|---|---:|---:|---:|
| Polska · PLN | 1 454 000 | 3 467 500 | 7 188 000 |
| Niemcy · EUR | 945 100 | 1 872 450 | 4 312 800 |
| USA · USD | 1 017 800 | 2 427 250 | 5 031 600 |

## Co obejmuje koszt

Zakres A zakłada sprawny rdzeń aplikacji, udostępnione dane, materiały i prawa do dystrybucji. Wykonawca buduje wspólny proces wydawniczy od zera. Powstają cztery pakiety komputerowe, APK na Androida, PWA dla iOS oraz archiwum do czytnika Kiwix. Łącznie to siedem formatów dla pięciu rodzin systemów. Na iOS wycena obejmuje uruchomienie PWA na HTTPS. Publikacja natywnej aplikacji w App Store wymagałaby oddzielnej wyceny.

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

Cenniki dotyczą usług firm. Na ich podstawie wybrano orientacyjne stawki dla całego zespołu, w tym pracy eksperckiej. Dostawcy wyceniają różne role i zakresy. Godziny to założenia projektowe o ograniczonej pewności. Nie uzyskano ofert wiążących ani reprezentatywnej średniej rynkowej. To koszt odtworzenia. Nie określa wartości praw, spółki, kwoty poszukiwanego finansowania ani poniesionych wydatków.

## Nakład według zadań

### A · Dystrybucja gotowej aplikacji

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
| **Razem A** | 500 | 860 | 1 380 |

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
| **Razem B, w tym A** | 7 270 | 13 870 | 23 960 |

## Co najbardziej zmienia wynik

Na przegląd i obsługę wyjątków przewidziano średnio około 2, 5 lub 10 minut na kartę, z zaokrągleniem roboczego budżetu do 1 250, 3 100 lub 6 200 godzin. To wstępna kontrola danych, bez indywidualnej recenzji wyników badań i bez sprawdzania każdej karty na każdym urządzeniu.

Jedna dodatkowa minuta na kartę to 36 928 ÷ 60 ≈ 615,5 godziny. Przy stawkach bazowych zwiększa to koszt B o około 154 tys. PLN, 83 tys. EUR lub 108 tys. USD. Zmiana samej stawki zespołu o 10% zmienia budżet o 10%.

Przed zleceniem warto zmierzyć czas pracy nad próbą łącznie 200 kart, dobranych proporcjonalnie do liczebności grup danych, a osobno zbadać rzadkie błędy identyfikatorów i geometrii. Następnie należy uzgodnić listę urządzeń i zebrać trzy oferty na ten sam zakres. Odbiór powinien uwzględniać porównanie pełnego wykazu zasobów, działanie po odłączeniu sieci, podpisy, aktualizację i odtworzenie przykładowego projektu. To kryteria przyszłego zlecenia.

## Poza budżetem

VAT i podatki od sprzedaży, sprzęt, certyfikaty i konta deweloperskie, hosting i utrzymanie po premierze, licencje i zakup praw, obsługa prawna, kampanie i wdrożenia sklepowe, redakcja ekspercka we wszystkich językach, pozyskanie nowych danych doświadczalnych, pełne obliczenia DFT z kosztem infrastruktury, niezależna replikacja całego katalogu i walidacja kliniczna. Prace konfiguracyjne związane z podpisami uwzględniono pod warunkiem udostępnienia przez wydawcę odpowiednich uprawnień.

## Publiczne cenniki wykorzystane do modelu

- [Wilda Software](https://wildasoftware.pl/cennik) — programowanie 200, analiza 250, zaawansowane prace rozwojowe 300 PLN/h.
- [CodePort](https://codeport.pl/) — programowanie 200 PLN/h.
- [ambarics](https://ambarics.com/wp-content/uploads/2026/02/Preisliste_2026.01_short_Homepage.pdf#page=2) — programista 130, starszy programista 180 EUR/h.
- [Montastec](https://montastec.de/preisliste-dienstleistungen/) — programowanie 135, doradztwo 180 EUR/h.
- [SSW USA](https://www.ssw.com/terms-conditions/) — programista 140, starszy inżynier II 210 USD/h według taryfy standardowej.
- [Taliferro Group](https://taliferro.com/assets/files/taliferro-group-pricing.pdf#page=7) — 175 USD/h za prace obejmujące analizę, programowanie, testy i zarządzanie.
