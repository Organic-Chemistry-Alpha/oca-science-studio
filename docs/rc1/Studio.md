# OCA Science Studio • 1.1.0 RC1

[Wydania / Releases](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/releases) · [Licencje / Licences](../../LICENSE.md) · [Inwestorzy / Investors](Partners.md)

## Polski

Wyszukaj kartę przez Ctrl+K lub ⌘K. Zacznij od REG-5635. Porównaj strukturę 2D i widok przestrzenny, a przed interpretacją kolorów MEP sprawdź źródło ładunków i skalę. Do zapisu próby użyj dziennika. Przed aktualizacją wyeksportuj projekt i zachowaj własne pliki. Dane przeglądarki są powiązane z adresem i profilem. Projekt nie jest szyfrowany.

W menu **Dane i licencje** pobierzesz indeks CSV i pakiety replikacyjne, sprawdzisz zasoby i otworzysz czytniki. Pobierz pełny atlas w wybranym języku osobno, otwórz plik w odpowiednim czytniku i wybierz **Zachowaj offline**. Przechowuj też oryginalny PDF. Pamięć lokalna może zostać zwolniona przez system. Zewnętrzne źródła wymagają połączenia. Część nazw i starszych modułów zachowuje język źródłowy.

### Wybór pakietu

| System | Pakiet i status |
|---|---|
| Windows x64 | EXE. Bez podpisu wydawcy i testu na Windows. |
| macOS Intel i Apple Silicon | PKG. Brak Developer ID, notaryzacji i testu na Macu. System może zablokować instalację. |
| Linux x86-64 | DEB dla systemów zgodnych z Debianem lub RUN dla pojedynczego użytkownika. Wybierz jeden wariant. |
| Android | APK podpisany kluczem testowym. Wymaga współczesnego WebView. Brak testu na telefonie. |
| iOS / WWW | ZIP zawiera PWA do wdrożenia w katalogu głównym osobnego hosta HTTPS. Po pełnym zapisie sprawdź działanie bez sieci. Test na iPhonie pozostaje otwarty. |
| Kiwix | ZIM zawiera czytelnię i indeks kart. Pełne pracownie interaktywne wymagają aplikacji. |

Porównaj SHA-256 z opublikowaną sumą. Nie wyłączaj zabezpieczeń systemowych. Dla komputerów potrzebna jest aktualna przeglądarka z obsługą WebAssembly i dekompresji gzip. Aplikacja używa lokalnego serwera. Dostępność niektórych widoków zależy od danych źródłowych. Filtr treści w pakiecie offline nie stanowi zabezpieczenia przed odczytem zawartości archiwum.

## English

Find a card with Ctrl+K or ⌘K. Start with REG-5635. Compare the 2D structure with the spatial view. Check charge source and scale before interpreting MEP colours. Record a trial in the journal. Export the project and keep original files before updating. Local storage depends on the address and browser profile. Project files are unencrypted.

In **Data & licences**, download the CSV index and replication materials, check assets and open the readers. Download the matching full PDF separately, select it in the reader, then choose **Keep offline**. Keep the original file too. The system can evict local data. External sources need a connection. Some names and older modules retain their original language.

### Choose a package

| System | Package and status |
|---|---|
| Windows x64 | EXE. No publisher signature or Windows test yet. |
| macOS Intel and Apple Silicon | PKG. Developer ID signing, notarisation and Mac tests pending. macOS may block installation. |
| Linux x86-64 | DEB for Debian-compatible systems or a per-user RUN installer. Choose one. |
| Android | Test-signed APK. Requires a modern WebView. Physical phone test pending. |
| iOS / Web | ZIP contains the PWA for deployment at the root of a dedicated HTTPS host. Check offline use after saving all files. iPhone tests pending. |
| Kiwix | ZIM provides indexed reading copies. Use the app for interactive labs. |

Compare the SHA-256 digest against the published value. Keep OS protections enabled. Desktop packages use a local server with a current browser supporting WebAssembly and gzip decompression. Views depend on available source data. The offline content filter cannot prevent reading files in the archive.

## Kontrola / Checks

| PL / EN | Wynik / Result |
|---|---|
| Karty główne i wpisy rejestru / Main cards and register entries | 33 598 + 3 330 = 36 928 |
| Karty główne z geometrią / Main cards with geometry | 33 578 |
| Jednoznaczne klucze / Unique keys | 33 240 |
| Bez klucza i współdzielone / Missing and shared | 354 missing · 4 shared |
| Powiązania / Links | 1 464 cards · 1 580 component models · 4 032 links |
| ESP | 99 |
| Języki i warianty / Languages and views | 25 × 4 |
| Testy obliczeniowe / Engine tests | 16 / 16 |
| Pliki aplikacji / App files | 2 513 |

[Kontrola kart / Card checks](cards.json) · [Silnik / Engine](engine.json) · [Pakiety / Payloads](payloads.json) · [Replikacja / Replication](reproducibility.json)

20 kart bez odrębnej geometrii w zbiorze głównym i 20 struktur w projekcie DFT to odrębne grupy. 732 sumy kontrolne pakietu badawczego odpowiadają plikom. 240 par wejść do optymalizacji i analizy drgań nie jest dowodem zakończenia tych obliczeń. Brakuje pełnych wyników DFT oraz niezależnej replikacji. Kontrola wszystkich identyfikatorów nie obejmuje ręcznego testu każdej karty na każdym urządzeniu.

The 20 main cards without standalone geometry and the 20 structures selected for DFT are separate groups. All 732 research file checksums match. The 240 pairs of optimisation and frequency inputs do not establish that the calculations have been completed. Full DFT results and independent replication remain outstanding. Checking all identifiers does not establish that every card was tested manually on every device.
