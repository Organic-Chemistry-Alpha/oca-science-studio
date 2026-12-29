# OCA Science Studio • WordPress + Forum

[1.2.0-rc.1](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/releases/tag/v1.2.0-rc.1) · [PL](#polski) · [EN](#english) · [QA](Tests.md) · [SHA-256](SHA256SUMS.txt) · [GPL / CC / dane • data](../../LICENSE.md)

| Pakiet / Package | Zastosowanie / Use |
|---|---|
| [OCA-Science-WordPress.zip](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/releases/download/v1.2.0-rc.1/OCA-Science-WordPress.zip) | Wtyczka instalacyjna / WordPress installer |
| [OCA-Science-Forums.zip](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/releases/download/v1.2.0-rc.1/OCA-Science-Forums.zip) | phpBB, Discourse, JavaScript, Node.js, Python, PHP |
| [OCA-Science-Web-Full.zip](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/releases/download/v1.2.0-rc.1/OCA-Science-Web-Full.zip) | Oba instalatory i lokalne dane / Both installers and local data |
| [OCA-Studio-PWA.zip](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/releases/download/v1.1.0-rc.1/OCA-Studio-PWA.zip) | Wspólne dane z wersji 1.1 / Shared 1.1 data |
| [OCA-Web-Costs.html](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/releases/download/v1.2.0-rc.1/OCA-Web-Costs.html) | Kalkulator PL/EN z eksportem CSV / PL/EN calculator with CSV export |
| [Źródła i testy / Source and tests](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/releases/download/v1.2.0-rc.1/OCA-Web-Source.zip) | Kod instalatorów i kafelka / Installer and tile code |

## Polski

Wybierz mały instalator, jeśli serwer może pobrać plik danych o rozmiarze 694 309 645 bajtów. Przy instalacji lokalnej rozpakuj najpierw **OCA-Science-Web-Full.zip**. Nie wysyłaj tego dużego archiwum jako wtyczki. Zaplanuj 2 GB wolnej przestrzeni na świeżą instalację i dodatkowy 1 GB na zachowanie poprzedniej kopii. Oddzielny serwer HTTPS ułatwia izolację od kont i ciasteczek portalu. Przed aktualizacją wykonaj kopię zapasową.

### WordPress

1. Wybierz **Wtyczki → Dodaj wtyczkę → Wyślij wtyczkę na serwer**, wybierz mały ZIP WordPress i aktywuj. Wymagania obejmują WordPress 6.4+ i PHP 8.1+. Do lokalnej instalacji potrzebny jest moduł ZipArchive.
2. Przejdź do **Narzędzia → OCA Science**. Wybierz instalację lub podaj adres własnej wdrożonej instancji HTTPS. Na hostingu z krótkim limitem czasu użyj WP-CLI i archiwum lokalnego.
3. Umieść blok OCA lub kod <code>[oca_science_web lang="pl" card="REG-5635" height="780"]</code> na stronie testowej. Sprawdź widok mobilny, pliki i działanie linków przed publikacją. [Pełna instrukcja](WordPress.md)

### Fora naukowe

Po rozpakowaniu pakietu forum przejdź do katalogu z plikiem <code>runtime/install.py</code>. Zainstaluj zasoby poniższymi poleceniami. Jako katalog publiczny ustaw wyłącznie <code>/srv/oca/current/</code> z HTTPS i plikiem startowym <code>index.html</code>. Zachowaj oryginalne bajty plików .bin. Nie oznaczaj ich jako Content-Encoding gzip. Przetestuj odsyłacz do <code>?oca_lang=pl#REG-5635</code>.

* Na phpBB wybierz istniejący dział i zainstaluj rozszerzenie. Dla Discourse sprawdź plan utworzenia publicznej kategorii i przypiętego wątku. Tryb domyślny nie zapisuje zmian.
* Dla innych forów użyj komponentu WWW lub jednego z adapterów. Dopuść osadzanie tylko z zaufanego forum. Jeśli polityka przeglądarki blokuje ramkę, pozostaje bezpośredni odsyłacz. [Instrukcja forum](Forums.md)

## English

Choose a small installer if your server can fetch the 694,309,645-byte data archive. For local setup, first unpack **OCA-Science-Web-Full.zip**. Upload only the small WordPress plugin to WordPress. Plan for 2 GB free for a new installation and another 1 GB when keeping the previous copy. Dedicated HTTPS hosting helps isolate the application from portal accounts and cookies. Back up your site before upgrading.

### WordPress setup

1. Go to **Plugins → Add Plugin → Upload Plugin**, select the small WordPress ZIP and activate it. Requirements include WordPress 6.4+ and PHP 8.1+. Local setup needs ZipArchive.
2. Open **Tools → OCA Science** to install or connect an existing HTTPS deployment. Use WP-CLI with a local archive on hosts with short timeouts.
3. Insert the OCA block or <code>[oca_science_web lang="en" card="REG-5635" height="780"]</code> on a test page. Check mobile layout, file integrity and links before publishing. [Full instructions](WordPress.md)

### Science forums

Unpack the forum suite and enter the directory containing <code>runtime/install.py</code>. Run the commands below. Serve only <code>/srv/oca/current/</code> via HTTPS with <code>index.html</code> as the default. Keep .bin files intact without Content-Encoding gzip. Test <code>?oca_lang=en#REG-5635</code>.

* For phpBB, select an existing board and install the extension. For Discourse, review the plan for a public category and pinned topic. Default mode makes no changes.
* Other platforms can use the web component or server adapters. Restrict embedding to trusted forums. A direct link remains available when browsers block framing. [Forum instructions](Forums.md)

## Polecenia / Commands

**WordPress** · WP-CLI
```sh
wp oca-science install --file=/path/OCA-Studio-PWA.zip
wp oca-science verify
```

**Forum** · Python 3.10+ · Linux / POSIX
```sh
python3 runtime/install.py install --target /srv/oca --archive /path/OCA-Studio-PWA.zip
python3 runtime/install.py verify --target /srv/oca
```

Przywrócenie poprzedniej sprawdzonej wersji / Restore a verified previous deployment
```sh
wp oca-science rollback
# OR
python3 runtime/install.py rollback --target /srv/oca
```

## Zasoby / Assets

**PL** • Wspólny pakiet zawiera [zasoby 51 modułów](modules.json), indeksy, modele, mapy, filmy, pakiety replikacyjne i adapter odczytu danych. Obie integracje uruchamiają oryginalne mechanizmy 2D, 3D, MEP i ESP w osobnym widoku. Pozwala to zachować istniejące wtyczki PHP witryny. Stare panele administracyjne, zaplecze sklepu i edycja źródłowych danych nie są częścią tego czytnika. Pełne [atlasy PL/DE/EN](../rc1/Atlasy.md) pobiera się oddzielnie. Część źródeł wymaga internetu. Wbudowany widok nie rejestruje service workera na stronie gospodarza. Do pracy bez sieci na urządzeniu użyj [pakietów 1.1](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/releases/tag/v1.1.0-rc.1). W przypadku własnego hostingu sprawdź prawa do materiałów zewnętrznych oraz nagłówki CSP, MIME i dostępność ramki. 

**EN** • Shared data include [assets from 51 modules](modules.json), indexes, models, maps, videos, replication packs and a read adapter. Both integrations run the original 2D, 3D, MEP and ESP engines in a separate view, leaving host PHP plugins in place. Legacy admin tools, store backends and source data editing are outside this reader. Download full [PL/DE/EN atlases](../rc1/Atlasy.md) separately. Some references require the internet. The embed registers no service worker on the host. For offline use on devices see the [1.1 packages](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/releases/tag/v1.1.0-rc.1). Self-hosters should review third-party rights, CSP and MIME headers and frame access.

[Wycena PL](Wycena-PL.md) · [Estimate EN](Estimate-EN.md) · [Partnerstwa i inwestorzy / Partnerships and investors](Partners.md)

[Oba sklepy / Both stores](Tiles.md) · [Pliki źródłowe w repozytorium / Source archive in this repository](OCA-Web-Source.zip)

![Przykładowa karta na forum / Example forum card](forum.png)
