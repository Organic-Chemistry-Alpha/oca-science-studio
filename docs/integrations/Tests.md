# OCA Science Studio 1.2 RC1 • Wyniki testów / Test results

29.12.2026 · [Instalacja / Setup](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/blob/main/docs/integrations/Guide.md) · [Źródła i testy / Source and tests](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/releases/download/v1.2.0-rc.1/OCA-Web-Source.zip)

[22 kontrole WordPress / 22 WordPress checks](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/blob/main/docs/integrations/wp-checks.txt) · [Dane / Data](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/blob/main/docs/integrations/cards.json)

## Polski

| Obszar | Zakres i wynik |
|---|---|
| Katalog | Zgodne identyfikatory w wyszukiwarce, CSV i zbiorze kart. Łącznie 36 928, w tym 33 598 kart głównych i 3 330 wpisów rejestru. W głównym zbiorze 33 578 kart ma przypisaną geometrię. 20 wymaga osobnego opisu. 354 nie mają klucza InChIKey, a 4 współdzielą klucz. |
| Wizualizacje | Kontrola danych wykazała 99 przypadków ESP, 1 464 karty składników, 1 580 modeli składników i 4 032 relacje. W rejestrze 1 884 wpisy MEP, 319 płaskich, 918 grup i 209 do przeglądu. |
| Pakiet WWW | Po instalacji sprawdzono 2 514 plików. 25 języków × 4 widoki przeszły kontrolę struktury i indeksów. Dwie kolejne instalacje lokalne, odrzucenie błędnego archiwum, wykrycie zmiany w index.html oraz przywrócenie poprzedniej kopii zakończyły się zgodnie z oczekiwaniem. |
| WordPress | WordPress 7.2, WP-CLI 3.0.1, PHP 8.4.29, SQLite. Instalacja z ZIP i lokalnego pakietu danych. 22 kontrole, w tym uprawnienia, blok, kod osadzania, szkic strony, wszystkie identyfikatory, blokada równoległej operacji, nieoczekiwany plik i powrót do zweryfikowanej kopii. |
| Forum | Rozszerzenie phpBB 3.3.15 aktywowane lokalnie. Podgląd w Chromium na szerokościach 320, 390 i 1 280 px. Sprawdzono adres właściwego działu, otwarcie REG-5635 i pobieranie po kliknięciu. Testy adapterów oraz symulowanego API Discourse objęły także obsługę konfliktów i ponowne wykonanie. |
| Przeglądarka | Chromium pod ścieżką odpowiadającą uploads WordPressa, wejście do kart z czterech rodzin, osadzenie z osobnego adresu i eksport JSON dla REG-5635. Sprawdzono kalkulator w PL i EN oraz zmianę stawki. |
| Sklepy | Publiczne odpowiedzi HTTP i porównanie zasobów. Sprawdzono tryb ograniczonego ruchu i cztery szerokości ekranu na fragmentach stron. |

**Granice odbioru** • Użyto lokalnego ZIP. Nie potwierdzono automatycznego pobrania przez hosting klienta, obsługi edytora na każdym motywie, działania zapisu do rzeczywistego Discourse ani każdej karty na każdym urządzeniu. Część nazw ma język źródłowy. Zweryfikowano integralność programu i danych. Model może być przybliżony, wieloskładnikowy lub niejednoznaczny. Brakuje pełnych obliczeń DFT i niezależnej replikacji. Podpisy i testy urządzeń wydania 1.1 pozostają odrębnymi zadaniami.

## English

| Area | Coverage and result |
|---|---|
| Catalogue | The CSV, search and card sets agree on all 36,928 IDs. Of the 33,598 main cards, 33,578 have assigned geometry and 20 need separate interpretation. 354 lack an InChIKey and 4 share one. The register adds 3,330 entries. |
| Visualisations | Data checks found 99 ESP cases, 1,464 component cards, 1,580 component models and 4,032 relationships. The register has 1,884 MEP entries, 319 flat views, 918 groups and 209 records for review. |
| Web deployment | All 2,514 files passed post-installation checks. Index and structure checks passed across 25 languages and 4 views. A local repeat installation, rejection of a bad archive, detection of a changed index.html and restoration of the previous copy behaved as intended. |
| WordPress | WordPress 7.2, WP-CLI 3.0.1, PHP 8.4.29 and SQLite. Installed plugin and local data ZIP. 22 checks included permissions, block, shortcode, draft, all IDs, lock contention, unexpected file and restoration of a verified deployment. |
| Forums | Enabled the extension on local phpBB 3.3.15. Chromium at 320, 390 and 1,280 px tested board targeting, opening REG-5635 and loading on demand. Adapter and mocked Discourse API tests included conflicts and repeat runs. |
| Browser | Chromium under a nested WordPress-style uploads path, deep links from four record families, cross-origin forum embed and JSON export for REG-5635. PL and EN calculator and rate editing checked. |
| Stores | Public HTTP responses and deployed asset comparisons. Local tests on page fragments covered reduced motion and four viewport widths. |

**Limits** • Local ZIP used. Automatic downloads on customer hosts, editor workflows across themes, live Discourse writes and every record on every device remain unverified. Some names retain the source language. These tests cover software and data integrity. Models may be approximate, multi-component or ambiguous. Full DFT calculations and independent replication remain open. The 1.1 publisher signing and device tests are separate tasks.
