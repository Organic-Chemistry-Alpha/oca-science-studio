# OCA Science Studio · WordPress Web 1.2.0-rc.1

[Polski](#pl) · [English](#en) · [GitHub](https://github.com/Organic-Chemistry-Alpha/oca-science-studio) · [GPL / CC BY](../../LICENSE.md) · [Warunki materiałów / Content terms](../../LICENSE.md)

## PL

**Jedna wtyczka zawiera instalator, panel, blok Gutenberga, krótki kod i polecenia WP-CLI.** Po uruchomieniu instalatora serwer umieszcza pełny pakiet danych 1.1.0-rc.1 w osobnym katalogu. Warstwa Web 1.2 dodaje obsługę podkatalogu i cytowania. [Wykaz 51 katalogów](modules.json) opisuje statyczne zasoby modułów OCA w archiwum. Wtyczka nie zastępuje źródłowych wtyczek PHP ani ich zaplecza administracyjnego. Aktywacja sama nie pobiera plików, nie zmienia motywu i nie publikuje stron.

### Instalacja

1. Na kopii testowej wykonaj kopię bazy i plików. Założenia wdrożenia to WordPress 6.4+, PHP 8.1+ i lokalny, zapisywalny katalog mediów. Przy instalacji lokalnej użyj 64-bitowego PHP z ZIP i zlib, zaplanuj 128 MB lub więcej pamięci PHP oraz 2 GB wolnej przestrzeni na rozpakowanie i plik tymczasowy. Publikacja zasobów wymaga uprawnień wynikających z warunków materiałów. Katalog jest dostępny przez WWW **od chwili instalacji**, nawet przed opublikowaniem strony.
2. Wybierz **Wtyczki → Dodaj wtyczkę → Wyślij wtyczkę na serwer**, wskaż mały ZIP z wtyczką i aktywuj go. Duży plik danych pobiera osobny instalator.
3. Wejdź w **Narzędzia → OCA Science** i kliknij **Pobierz i zainstaluj**. Potrzebujesz uprawnień do zarządzania witryną i instalacji wtyczek oraz możliwości modyfikacji plików. Serwer pobierze z GitHub 694 309 645 bajtów. Przy limitach czasu użyj [WP-CLI](#wp-cli) z lokalnym ZIP. Nie przesyłaj pliku ZIP danych przez bibliotekę mediów.
4. Wybierz **Utwórz szkic strony** lub dodaj blok **OCA Science Studio** w edytorze. W panelu bloku wybierz język, widok, wysokość i ewentualnie kod karty. Wyświetl podgląd strony. Przetestuj wyszukiwanie, model i cytowanie na komputerze i telefonie. Publikację wykonaj po odbiorze.
5. Alternatywnie wybierz **Własny serwer HTTPS** i podaj katalog działającej wersji Web bez nazwy pliku, np. `https://science.example.org/studio/`. Używaj wyłącznie zaufanego hosta. Wtyczka nie pobiera ani nie audytuje treści z tego adresu. Przeglądarka odwiedzającego łączy się bezpośrednio z hostem. Do połączenia nadal potrzebny jest lokalny katalog mediów na blokadę instalatora.

### Odbiór i utrzymanie

- Zapisz SHA-256 pobranego archiwum. Instalator sprawdza jego długość i skrót, rozpakowuje do nowego katalogu, nakłada cztery pliki Web oraz kontroluje SHA-256 wszystkich 2 514 plików i zgodność 36 928 kodów w CSV, wyszukiwarce i bloku. Dopiero potem zmienia adres. Nie potwierdza w ten sposób poprawności naukowej modeli.
- Wymagaj HTTPS. Dla oddzielnego hosta zezwól w polityce strony na odpowiedni `frame-src`, a po stronie Studio na właściwy `frame-ancestors`. Usuń konflikt z nagłówkiem X-Frame-Options tylko dla tego osadzenia. Wysyłaj pliki `.bin` bez modyfikacji bajtów i bez automatycznego oznaczania ich jako `Content-Encoding: gzip`. Przeglądarka musi obsługiwać JavaScript i DecompressionStream. Aktualna warstwa Web nie rejestruje service workera.
- Katalog lokalny działa pod `uploads/oca-science-web/oca-<id>/`. Wyłącz tam wykonywanie PHP i indeksowanie katalogów. Materiały lokalne korzystają z pochodzenia witryny. Przy wymaganej izolacji lub zewnętrznym magazynie mediów użyj osobnego hosta. Pełne atlasy PDF, publikacje i część usług wymagają połączenia. Niektóre materiały zachowują język źródłowy. Połączenia z GitHub i wybranymi źródłami uwzględnij w informacji o prywatności.
- **Przywróć poprzednie źródło** przełącza między ostatnimi dwoma celami. Przed przywróceniem lokalnej kopii wtyczka wykonuje pełną kontrolę. Po zmianie opróżnij pamięć podręczną strony. Starsze katalogi pozostają na dysku. Przed ich ręcznym usunięciem sprawdź oba adresy w panelu, dawne linki, kopię zapasową oraz czy instalacja się zakończyła. Po przerwaniu przez limit serwera może pozostać katalog `.stage-*`. Dezaktywacja ani usunięcie wtyczki nie usuwają stron, ustawień ani publicznych plików. Aby wycofać materiały, wycofaj też stronę i zablokuj lub usuń zweryfikowany katalog wdrożenia.

## EN

**One plugin bundles the installer, dashboard, Gutenberg block, shortcode and WP-CLI commands.** Once invoked, the installer provisions the complete 1.1.0-rc.1 data package in a separate directory. Web 1.2 adds subdirectory support and citations. The [51-directory inventory](modules.json) describes the static OCA module assets in the archive. This plugin leaves existing PHP plugins and their administration features in place. Activation alone downloads nothing, leaves the theme intact and publishes no pages.

### Installation

1. Use a staging site and back up the database and files. Target WordPress 6.4+, PHP 8.1+ and writable local uploads. For local installation use 64-bit PHP with ZIP and zlib, plan for at least 128 MB of PHP memory and allow 2 GB free for extraction and temporary storage. Confirm your right to host the materials. Files are publicly accessible **as soon as they are installed**, even before a page is published.
2. Choose **Plugins → Add Plugin → Upload Plugin**, upload the small plugin ZIP and activate it. A separate installer handles the large data archive.
3. Go to **Tools → OCA Science → Download and install**. Site management, plugin installation and file modification permissions are required. The server downloads 694,309,645 bytes from GitHub. On time-limited hosts use [WP-CLI](#wp-cli) with a local ZIP. Do not upload the data ZIP through the media library.
4. Select **Create page draft** or insert the **OCA Science Studio** block. Set language, view, height and optionally a card ID in the block inspector. Preview the page. Test search, a model and citations on desktop and mobile before publishing.
5. Alternatively, under **Your own HTTPS server**, enter the directory URL of a deployed Web edition without a filename, e.g. `https://science.example.org/studio/`. Use only trusted hosts. The plugin does not fetch or audit that address. The visitor's browser connects to the host directly. This mode still uses a local uploads directory for the installer lock.

### Verification and maintenance

- Record the archive SHA-256. The installer checks the size and hash, extracts into a new directory, applies four Web files and verifies all 2,514 file hashes. It matches 36,928 distinct IDs across the CSV, search index and block before switching the URL. This check does not validate scientific claims.
- Require HTTPS. For a separate host, allow the Studio origin in the parent page's `frame-src` and the site in Studio's `frame-ancestors`. Resolve conflicting X-Frame-Options only for the intended embed. Serve `.bin` files byte-for-byte, without auto-labelling them `Content-Encoding: gzip`. The browser must support JavaScript and DecompressionStream. The current Web layer registers no service worker.
- Local deployments live under `uploads/oca-science-web/oca-<id>/`. Disable PHP execution and directory listings there. Local materials share the website's origin. Use a dedicated host for stronger isolation or externally managed media storage. Full atlas PDFs, papers and some services require a connection. Some materials retain their original language. Document GitHub and external requests in your privacy notice.
- **Restore previous source** swaps the last two targets. Local files must pass verification before rollback. Purge page caches after a switch. Older directories stay on disk. Check both active and previous URLs, historic links, backups and installer status before manually removing old copies. A server timeout may leave a `.stage-*` directory. Deactivation and uninstallation retain pages, settings and public files. To withdraw materials, also unpublish the page and restrict or remove the verified deployment directory.

## WP-CLI

[Archiwum danych / Data archive](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/releases/download/v1.1.0-rc.1/OCA-Studio-PWA.zip) · SHA-256 `300c3f916e9dcf4dfcb0f6416a08a06d9a255319fb3238c8332551a6fdbb8e9c`

```sh
wp oca-science install --file=/srv/OCA-Studio-PWA.zip
wp oca-science verify
wp oca-science status
```

Alternatywy i przywracanie / Alternatives and rollback

```sh
wp oca-science install
wp oca-science remote https://science.example.org/studio/
wp oca-science rollback
```

## Krótkie kody / Shortcodes

```text
[oca_science_web]
[oca_science_web lang="pl" card="REG-5635" height="780"]
[oca_science_web lang="en" view="library" height="920"]
```

| Pole / Field | Wartości / Values |
|---|---|
| lang | auto, bg, cs, da, de, el, en, es, et, fi, fr, ga, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, sk, sl, sv, uk |
| view | all, library, legal, both |
| height | 420–1400 px |
| card | Kod z CSV otwiera pełny widok. / A CSV card ID opens the full view. |

© Organic Chemistry Alpha · [Dokumentacja / Documentation CC BY 4.0](../../LICENSES/CC-BY-4.0.txt) · [Kod / Code GPL-3.0-or-later](../../LICENSES/GPL-3.0.txt)
