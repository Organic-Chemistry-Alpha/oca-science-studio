# OCA Science Studio · Forum 1.2.0-rc.1

**Polski** · Otwórz tę samą kartę w pracowni i w dyskusji. Zainstaluj wspólny katalog, następnie wybierz jeden sposób integracji. Dla Discourse instalator zakłada dział z dwujęzycznym wątkiem. Dla phpBB rozszerzenie otwiera modele w wybranym dziale. Na pozostałych platformach użyj komponentu WWW z opcjonalnym adapterem serwera.

**English** · Open the same record in the lab and the discussion. Install the shared catalogue, then choose one integration. The Discourse installer creates a category with a bilingual topic. The phpBB extension opens models within a selected forum. Other platforms can use the web component with an optional server adapter.

**PL** · Wydanie testowe. Nowe integracje korzystają z 36 928 kart i oryginalnych modułów OCA 1.1.0-rc.1. Instalator pobiera zweryfikowane archiwum lub przyjmuje jego lokalną kopię. Sam mały pakiet nie zawiera całych danych. Kody oznaczają karty, a ich liczba nie określa liczby odrębnych cząsteczek. Dostępność geometrii i metod zależy od karty. Wyniki modeli, w tym mapy potencjału, wymagają sprawdzenia metodą źródłową. Niektóre materiały zachowują język źródłowy. Odnośniki do zewnętrznych baz i książek mogą wymagać sieci.

**EN** · Release candidate. The integrations use all 36,928 records and original OCA 1.1.0-rc.1 modules. The installer downloads and verifies an archive or accepts a local copy. The small integration package alone does not include all data. Record count does not establish a unique molecule count. Geometry and methods vary by record. Check model outputs, including potential maps, against the underlying methods. Some material remains in its source language. External databases and books may require connectivity.

## 1 · Wspólny katalog / Shared catalogue

**PL** · Użyj POSIX, Pythona 3.10+ i osobnego hosta HTTPS. Uruchom polecenia z katalogu paczki. Zachowaj co najmniej 2 GB wolnej przestrzeni na pierwsze wdrożenie i dodatkowe miejsce na wcześniejsze wersje. Pierwsze polecenie pobierze [oryginalne archiwum](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/releases/download/v1.1.0-rc.1/OCA-Studio-PWA.zip). Przy lokalnym pliku dodaj do polecenia instalacji opcję `--archive /ścieżka/OCA-Studio-PWA.zip`.

**EN** · Use POSIX, Python 3.10+ and a dedicated HTTPS host. Run commands from the package directory. Allow at least 2 GB free for the first deployment, plus room for previous releases. The first command downloads the [original archive](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/releases/download/v1.1.0-rc.1/OCA-Studio-PWA.zip). To use a local copy, append `--archive /path/OCA-Studio-PWA.zip` to the install command.

```sh
python3 runtime/install.py install --target /srv/oca
python3 runtime/install.py verify --target /srv/oca
```

**PL** · Udostępnij wyłącznie `/srv/oca/current/` z domyślnym `index.html`. Pliki `.bin` przesyłaj w oryginalnej postaci bez nagłówka `Content-Encoding: gzip`. Sprawdź `https://studio.example.org/?oca_lang=pl#REG-5635` po zastąpieniu przykładowej domeny. Przykład powinien otworzyć kartę „Woda destylowana”. Przy aktualizacji ponów instalację i weryfikację. Jeśli istnieje poprzednia wersja, przywrócisz ją poleceniem `python3 runtime/install.py rollback --target /srv/oca`. Sprawdź po przywróceniu także pamięć podręczną przeglądarki i CDN.

**EN** · Serve only `/srv/oca/current/` with default document `index.html`. Deliver original `.bin` bytes without the `Content-Encoding: gzip` header. Check `https://studio.example.org/?oca_lang=en#REG-5635` after substituting your actual host. The example should open the distilled water record. Repeat installation and verification for an update. Where a previous release exists, run `python3 runtime/install.py rollback --target /srv/oca` to restore it. Check browser and CDN caches after restoring.

## 2A · Discourse

**PL** · Uruchom bez przełączników zapisu, aby przeczytać plan i treść. Ten tryb działa całkowicie lokalnie. Poniższe domeny są przykładowe. Zastąp je własnymi przed kontaktem z API.

**EN** · Run without write flags to read the plan and the topic text. This mode is fully local. Replace the example domains with sites you control before contacting the API.

```sh
FORUM=https://forum.example.org
STUDIO=https://studio.example.org
python3 discourse/install.py --forum "$FORUM" --studio "$STUDIO"
```

**PL** · Zapis utworzy publiczny dział najwyższego poziomu `oca-science-studio` z uprawnieniem `everyone: 1` do odczytu, odpowiedzi i zakładania wątków w ramach zasad Twojej witryny. Globalne ograniczenia logowania, zaufania i moderacji pozostają aktywne. Do prywatnego projektu załóż dział ręcznie i zamieść odsyłacz. Skrypt nie obsługuje działów z ograniczonym odczytem. Wątek powitalny zawiera linki do obu wersji językowych i przykładowej karty. Jest przypinany tylko w tym dziale. Posty użytkowników pozostają bez możliwości wstawiania skryptów przez tę integrację.

**EN** · Applying creates a public top-level `oca-science-studio` category with `everyone: 1`, granting category-level reading, replies and new topics subject to site-wide login, trust and moderation rules. For a private project, create your own restricted category and post a link manually. The script refuses read-restricted categories. The welcome topic links to both languages and a sample card. It is pinned only within the category. This integration does not grant users permission to insert scripts in posts.

**PL** · Przygotuj kopię forum. Użyj klucza API dla właściwej instancji i konta z uprawnieniami do odczytu działów, wątków i surowej treści postów, tworzenia działów i wątków oraz przypinania. Podaj nazwę konta. Skrypt poprosi o klucz w terminalu. W automatyzacji można przekazać go z magazynu sekretów przez `DISCOURSE_API_KEY`. Nie wpisuj klucza do plików witryny ani do repozytorium. Klucz po wdrożeniu unieważnij. Pierwsze polecenie po eksporcie korzysta wyłącznie z odczytu. Drugie wykonuje zapis. Przed zapisem potwierdź dokładny adres z prefiksem ścieżki, jeśli występuje.

**EN** · Back up the forum. Use an API key for the target site and an account permitted to read categories, topics and raw posts, create categories and topics, and pin topics. Set the username. The terminal prompts for the API key. Automation can inject `DISCOURSE_API_KEY` from a secret store. Keep keys out of web files and repositories. Revoke the temporary key after deployment. The first command after export reads state. The second writes. Confirm the full forum URL including any path prefix before writing.

```sh
export DISCOURSE_API_USERNAME=your_admin
python3 discourse/install.py --forum "$FORUM" --studio "$STUDIO" --check
python3 discourse/install.py --forum "$FORUM" --studio "$STUDIO" --apply --confirm "$FORUM"
```

**PL** · Powtórzenie używa identyfikatora zewnętrznego wątku i sprawdza jego dział, tytuł i treść przed przypięciem. Zmiany moderatora zatrzymują działanie. Jeśli instalacja przerwała się po utworzeniu działu, sprawdź stan przez `--check` i ręcznie obejrzyj dział oraz kolejkę moderacji. Gdy wątku brakuje, a numer działu i zasady są poprawne, dodaj `--reuse-category 12` do polecenia zapisu, zastępując 12 właściwym numerem. Instalator nie zmienia istniejących uprawnień. Nie uruchamiaj go równolegle. Wycofując wdrożenie, odepnij wątek i zarchiwizuj materiały po przeglądzie odpowiedzi. Skrypt nie usuwa postów.

**EN** · A repeat run locates the topic by external ID and verifies category, title and content before pinning. Moderator edits stop the operation. After a partial install, run `--check`, inspect the category and review the moderation queue. Only if the topic is absent and the category ID and permissions are correct, append `--reuse-category 12` to the write command with the actual ID. The installer preserves existing permissions. Run one instance at a time. To roll back, unpin the topic and archive material after checking for replies. The script never deletes posts.

## 2B · phpBB 3.3

**PL** · W panelu administratora wybierz lub utwórz forum, ustaw uprawnienia i odczytaj jego numer z `viewforum.php?f=2`. Zastąp przykładowe wartości. Użyj zgodnej wersji PHP 8.0+ oraz stylu obsługującego zdarzenie `viewforum_forum_title_after`. Pierwszy krok wyświetla plan. Drugi instaluje pliki rozszerzenia i ustawienia. Trzeci aktywuje je z katalogu instalacji phpBB. Możesz też aktywować „OCA Science Studio” w panelu. Pominięcie `--card` uruchamia katalog.

**EN** · In the administrator panel, create or select a forum, set access permissions and read its ID from `viewforum.php?f=2`. Replace the sample values. Use a compatible PHP 8.0+ release and a style supporting the `viewforum_forum_title_after` event. The first command previews changes. The second installs extension files and settings. The third enables the extension from the phpBB root. Alternatively enable “OCA Science Studio” in the admin panel. Leave out `--card` to start at the catalogue.

```sh
ROOT=/srv/phpbb
STUDIO=https://studio.example.org
python3 phpbb/install.py --root "$ROOT" --forum-id 2 --studio "$STUDIO" --card REG-5635
python3 phpbb/install.py --root "$ROOT" --forum-id 2 --studio "$STUDIO" --card REG-5635 --apply
(cd "$ROOT" && php bin/phpbbcli.php extension:enable oca/studio && php bin/phpbbcli.php cache:purge)
```

**PL** · Panel pojawi się na pierwszej stronie wybranego forum. Język początkowy zależy od konta. Rozszerzenie nie modyfikuje praw dostępu ani wpisów. Po każdej zmianie aktywacji wyczyść pamięć podręczną phpBB, aby uniknąć błędu nieaktualnego szablonu Twig. Przy ponownej instalacji zmienione pliki zatrzymują zapis. Aby wycofać integrację, wyłącz rozszerzenie w panelu albo wykonaj poniższe polecenie. Do aktualizacji przenieś wyłączony katalog `ext/oca/studio` do kopii poza serwerem WWW i ponów instalację. Zachowaj ustawienia i wyczyść pamięć podręczną phpBB.

**EN** · The panel appears on the first page of the selected forum. Its initial language follows user preferences. The extension leaves permissions and posts untouched. Purge the phpBB cache after each activation change to avoid stale Twig template errors. Modified files block replacement. To roll back, disable the extension in the control panel or use the following command. To upgrade, back up the disabled `ext/oca/studio` folder outside the web root, move the old folder out of the installation and reinstall. Preserve your settings and purge the phpBB cache.

```sh
(cd "$ROOT" && php bin/phpbbcli.php extension:disable oca/studio && php bin/phpbbcli.php cache:purge)
```

## 2C · HTML, JavaScript, PHP, Python, Node.js

**PL** · Udostępnij parę `web/oca-studio.js` i `web/oca-studio.css` razem na serwerze forum. Załaduj moduł raz w zaufanym szablonie administratora. Dodaj znacznik poniżej lub wygeneruj go jednym z adapterów. Działający przykład znajduje się w `web/index.html` po zmianie adresu Studio. Używaj wyłącznie hosta ustalonego przez administratora. Parametr karty z postu sprawdź dodatkowo w indeksie katalogu. Adaptery sprawdzają składnię. Nie zezwalaj na dowolny HTML w postach.

**EN** · Serve `web/oca-studio.js` and `web/oca-studio.css` together on the forum host. Load the module once in a trusted admin-controlled template. Insert the element below or generate it with one server adapter. Set the Studio origin in `web/index.html` for a working example. Only use an administrator-defined host. Validate card IDs from posts against the catalogue index as well. Adapters check syntax. Keep arbitrary HTML disabled in user posts.

```html
<script type="module" src="/oca/oca-studio.js"></script>
<oca-studio lang="en" data-studio="https://studio.example.org/" data-card="REG-5635">
  <a href="https://studio.example.org/?oca_lang=en#REG-5635"
     target="_blank" rel="noopener noreferrer">OCA Science Studio ↗</a>
</oca-studio>
```

```php
<?php
require_once 'integrations/oca-studio.php';
echo OCA\Studio\render('https://studio.example.org/', 'REG-5635', 'pl');
```

```python
from integrations.oca_studio import render
panel_html = render('https://studio.example.org/', 'REG-5635', 'pl')
```

```js
import { render } from './integrations/oca-studio.mjs';
const panelHTML = render('https://studio.example.org/', 'REG-5635', 'en');
```

**PL** · Panel pobiera Studio dopiero po otwarciu podglądu. Przy osadzaniu zezwól po stronie forum na dokładny adres Studio w dyrektywie CSP `frame-src`. Po stronie Studio dopuść konkretne forum w `frame-ancestors`. Zachowaj inne ograniczenia bezpieczeństwa. Przy niezgodnych zasadach lub tym samym pochodzeniu skorzystaj z nowej karty. Publiczny adres Studio można otworzyć niezależnie od uprawnień forum. Dla danych niepublicznych zabezpiecz osobno host Studio.

**EN** · The panel loads Studio only when the preview opens. Allow the exact Studio origin in the forum’s CSP `frame-src` and the specific forum in Studio’s `frame-ancestors`. Preserve the other security controls. Use the new-tab link if policies conflict or both applications share an origin. Forum permissions do not restrict access to a public Studio URL. Protect the Studio host separately for non-public data.

## 3 · Odbiór i licencje / Acceptance and licensing

**PL** · Sprawdź dostęp jako gość i jako użytkownik. Otwórz kartę, zmień język, skopiuj odsyłacz, sprawdź pobranie cytowania JSON i zamknięcie podglądu. Zweryfikuj źródła i prawa do udostępnianych materiałów. Test lokalny objął phpBB 3.3.15, PHP 8.4.29, SQLite i Chromium z lokalnymi danymi. Testy adapterów porównały wyniki zwracane przez trzy języki. Dla Discourse sprawdzono symulację API. Przed wdrożeniem produkcyjnym wykonaj próbę na kopii docelowego forum.

**EN** · Check guest and signed-in access. Open a card, change language, copy its link, test JSON citation download and close the preview. Check sources and rights to the published material. Local testing covered phpBB 3.3.15, PHP 8.4.29, SQLite and Chromium with local Studio data. Adapter tests compared output across three languages. Discourse was tested using a simulated API. Run a staging trial with a copy of the intended forum before production.

**Organic Chemistry Alpha** · Kod / Code GPL-3.0-or-later · Dokumentacja / Documentation CC BY 4.0 · Warunki w paczce / Package terms `TERMS-WEB.md`, `TERMS-RUNTIME.md`, `LICENSES/`. [Discourse API](https://docs.discourse.org/) · [phpBB events](https://area51.phpbb.com/docs/dev/3.3.x/extensions/tutorial_events.html) · [OCA](https://github.com/Organic-Chemistry-Alpha/oca-science-studio)
