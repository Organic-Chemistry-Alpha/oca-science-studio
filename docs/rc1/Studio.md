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
| iOS / WWW | Pobierz OCA-Studio-PWA.zip z RC1. [Instalator HTTPS](https://oca-science-studio-offline.lxlewy.chatgpt.site/) dodaj w Safari do ekranu początkowego. Uruchom z nowej ikony, wybierz ZIP bez rozpakowania i poczekaj na zakończenie kontroli. Po zapisaniu sprawdź działanie bez sieci. Test na iPhonie pozostaje otwarty. |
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
| iOS / Web | Download OCA-Studio-PWA.zip from RC1. In Safari, add the [HTTPS installer](https://oca-science-studio-offline.lxlewy.chatgpt.site/) to your Home Screen. Launch from the icon, select the intact ZIP and wait for verification. Check offline use after saving all files. iPhone tests pending. |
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

## Instalacja i odbiór / Installation and checks

* [SHA-256](SHA256SUMS.txt) · [Raport wszystkich pakietów / All packages](build-results.json) · [Architektury / Architectures](native.json) · [Narzędzia / Toolchain](toolchain.json)
* [Kontrola ZIM / ZIM checks](zim.json) · [Symulacja czytnika / Reader simulation](zim-smoke.json)
* [PWA / HTTPS](https://oca-science-studio-offline.lxlewy.chatgpt.site/) · [Ponowny import / Import again](https://oca-science-studio-offline.lxlewy.chatgpt.site/install/)

**PL** • Pobierz wybrany plik z sekcji Assets w wydaniu 1.1.0 RC1. Do odtworzenia kompilacji potrzebne są OCA-Studio-Source-1.1.0.zip, OCA-Studio-PWA.zip i OCA-Studio.zim. Kod importera HTTPS znajduje się w OCA-PWA-Host-1.1.0.zip. Pakiet oca-studio-repository-1.1.0.zip zawiera rozszerzenie witryn. Pliki źródłowe generowane automatycznie przez GitHub zawierają migawkę repozytorium i dokumentację.

Test instalatora RUN w czystym katalogu użytkownika Linux x86-64 objął wyszukanie REG-5635, widok MEP, odczyt części filmu i odinstalowanie z zachowaniem pliku użytkownika. W Chromium kontrola z menu aplikacji potwierdziła 2 510 z 2 510 pozycji spisu. Pełny pakiet obejmuje także sam spis, manifest pamięci i kod usługi offline. Indeks ZIM zawiera każdą kartę raz. Sprawdzono 374 548 odnośników. Odczyt symulowano przy użyciu libzim i Chromium.

Import ZIP wymaga około 780 MB przestrzeni przyznanej witrynie. Pozostaw co najmniej 1 GB poza pobranym archiwum. W teście opublikowanej strony profil przeglądarki zgłosił za mało miejsca. W oddzielnym profilu z wystarczającym limitem lokalna kopia instalatora zapisała 2 511 plików. Tryb prywatny może ograniczyć miejsce. Jeżeli import nie kończy się powodzeniem, zachowaj archiwum, sprawdź dostępną przestrzeń i ponów import. Unikaj usuwania danych witryny bez wyeksportowania własnych projektów.

**EN** • Download the selected file under Assets for 1.1.0 RC1. Rebuilding requires OCA-Studio-Source-1.1.0.zip, OCA-Studio-PWA.zip and OCA-Studio.zim. The HTTPS importer source is in OCA-PWA-Host-1.1.0.zip. The website extension is oca-studio-repository-1.1.0.zip. GitHub’s automatically generated archives contain a snapshot of the repository and documentation.

The per-user Linux x86-64 RUN test used a clean home folder and covered REG-5635 search, MEP display, a video range request and removal while preserving a user file. The in-app check verified 2,510 of 2,510 listed files in Chromium. The full package also includes the list itself, cache manifest and service worker. The ZIM index includes each card once. We checked 374,548 links and simulated the reader with libzim and Chromium.

The ZIP import needs about 780 MB of site storage. Allow at least 1 GB in addition to the download. The live site reported insufficient storage in one browser profile. A separate profile with sufficient quota stored all 2,511 files using a local copy of the installer. Private browsing may reduce the quota. If import fails, keep the ZIP, check storage and retry. Export projects before clearing site data.
