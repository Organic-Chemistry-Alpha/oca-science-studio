# OCA Science Studio · WordPress + Forum · 1.2.0 RC1

[Organic Chemistry Alpha](https://organicchemistryalpha.com/produkt/oca-science-studio-1-2-0-rc1-wordpress-forum/) · [LidocaineShop](https://lidocaineshop.com/produkt/oca-science-studio-1-2-0-rc1-wordpress-forum/) · [GitHub Releases](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/releases)

## Polski

![Kafelek na szerokim ekranie](preview-pl.png)

Kafelek w sekcji „Bezpłatne repozytoria GitHub” kieruje do karty z opisem integracji. Przycisk **GitHub Releases** otwiera listę wydań. Właściwe instalatory pracowni to `OCA-Science-WordPress.zip` i `OCA-Science-Forums.zip`. Moduł w tym katalogu służy wyłącznie do prezentacji projektu w obu sklepach.

Wtyczka korzysta z istniejącego, opublikowanego produktu zewnętrznego WooCommerce o SKU `OCA-GH-SCIENCE-CONNECT`. Jego treść zawiera `product.json`. Kategorię `bezplatne-repozytoria-github` i grafikę `oca-science-connect-card-120.png` przypisuje się według identyfikatorów lokalnej witryny. Moduł nie zmienia cen, stanów magazynowych, wpisów ani ustawień sklepu. Na stronie głównej wymaga kontenera `#oca-free-repositories` albo `#lido-free-repositories`. Po wyłączeniu wtyczki pozostaje zwykła karta produktu ze statycznym obrazem.

W obu sklepach sprawdzono publiczne odpowiedzi HTTP stron głównych, kategorii i kart produktu oraz zgodność plików SVG, JS i CSS ze źródłami. Testy lokalne w Chromium wykorzystały fragmenty opublikowanego HTML i style sekcji. Objęły szerokości 320, 390, 641 i 1120 px, PL/EN, starszy kafelek, tryb ograniczonego ruchu i zmianę grafiki na stronach produktów. Podglądy pochodzą z tych testów. Zakres kontroli nie obejmuje wszystkich motywów ani przeglądarek.

## English

![Tile on a narrow screen](preview-en.png)

The Free GitHub Repositories tile opens a listing describing both integrations. **GitHub Releases** opens the release list. To install the science workspace, use `OCA-Science-WordPress.zip` or `OCA-Science-Forums.zip`. This directory provides the storefront showcase only.

The plugin reads a published external WooCommerce product with SKU `OCA-GH-SCIENCE-CONNECT`. See `product.json` for the listing text. Assign category `bezplatne-repozytoria-github` and poster `oca-science-connect-card-120.png` using site-specific IDs. The plugin leaves prices, stock, posts and store settings untouched. It uses either `#oca-free-repositories` or `#lido-free-repositories` as its homepage container. Deactivating it keeps the standard WooCommerce listing and static image.

Public HTTP checks covered the two homepages, categories and listings. The deployed SVG, JS and CSS matched the bundled files byte for byte. Local Chromium tests used published HTML fragments and section styles at widths of 320, 390, 641 and 1120 px. They covered PL/EN, coexistence with the previous tile, reduced motion and product image switching. Previews come from those tests. Coverage does not extend to every theme or browser.

### Licencja kodu / Code licence

[GPL-3.0-or-later](../../LICENSES/GPL-3.0.txt) · Organic Chemistry Alpha

`OCA-Web-Tile.zip` SHA-256  
`992ddea93f2bb435b611e79a754deac630e5bcc7123a0c345705f990329b2c58`
