# OCA Science Studio · Jak sprawdzić każdą z dziewięciu pracowni

**Plan badań i kontroli jakości · 29 grudnia 2026 r.**  
Adresaci to osoby rozwijające Studio, nauczyciele, recenzenci i przyszli partnerzy badawczy. Wartości graniczne dla interfejsu zaproponowano na potrzeby pilotażu. Nie stanowią deklaracji dokładności fizycznej ani certyfikacji narzędzia.

## Co można sprawdzić dziś

Pliki `kontrola.py` i `sprawdzenie.json` zawierają dziewięć lokalnych przykładów. Program korzysta z biblioteki standardowej Pythona 3.9 lub nowszego, nie pobiera danych i nie wymaga konta. Uruchom w katalogu zawierającym pliki.

```bash
python3 kontrola.py > moj-wynik.json
```

Porównaj sekcję `wyniki` z dołączonym plikiem. Każda niezgodność z warunkiem kontrolnym przerywa program. Liczba zakończonych przykładów powinna wynosić dziewięć. To wynik próby na syntetycznych danych. Nie obejmuje produkcyjnego interfejsu, niezależnej replikacji, obliczeń DFT, analizy rzeczywistych skanów ani trenowania modelu ML.

W następnym kroku należy przekazać te same dane do rzeczywistej pracowni lub jej funkcji obliczeniowej. Dopiero wtedy powstanie test integracyjny. Dla każdej próby zapisujemy wersje kodu i danych, surowe wejście, oczekiwany wynik, tolerancję ustaloną przed próbą, wynik uzyskany i rozbieżności.

### Cztery odrębne pytania o wiarygodność

| Pytanie | Potrzebny dowód | Czego sam test nie potwierdza |
|---|---|---|
| Czy reguła jest spójna? | Analityczny przykład o znanej odpowiedzi i przypadek graniczny | Działania strony |
| Czy aplikacja wykonuje tę regułę? | Identyczne wejście w produkcyjnym silniku i zgodność według ustalonego kryterium | Trafności modelu fizycznego |
| Czy wynik odpowiada odniesieniu? | Odpowiedni eksperyment lub niezależna metoda, wspólne warunki, skala i niepewność | Przeniesienia wyniku na każde inne zastosowanie |
| Czy ktoś niezależny otrzymał zgodny rezultat? | Własny dziennik drugiego zespołu, wersja środowiska, metodologia i spis rozbieżności | Pełnego potwierdzenia hipotezy poza zakresem walidacji |

### Metryka wyniku

Każdy wynik powinien mieć osobne pola **pochodzenie**, **sposób przetworzenia**, **przeznaczenie** i **stan kontroli**. Ten podział pozwala oznaczyć symulację opartą na danych eksperymentalnych oraz odróżnić metodę od stopnia jej sprawdzenia.

- **Pochodzenie.** Pomiar bezpośredni, obliczenie, model przybliżony, hipoteza, symulacja dydaktyczna albo brak danych. Etykiecie towarzyszy słowny opis. Kolor pełni rolę pomocniczą.
- **Przetworzenie.** Źródło surowych danych, wersja, procedura, metoda obliczeniowa, parametry, przeliczenie jednostek i ewentualne wykluczenia.
- **Przeznaczenie.** Pokaz edukacyjny, ćwiczenie, porównanie metodyczne lub badanie. Na zrzucie ekranu i w eksporcie zachowaj tę informację.
- **Kontrola.** Nie sprawdzono, test wewnętrzny, recenzja człowieka, niezależne odtworzenie, rozbieżność lub wycofanie. Przy statusie podaj link do konkretnego raportu i jego datę.

Dla przykładu na kartach REG-5635 obu witryn przybliżenie potencjału z ładunków Gasteigera należy przypisać do modelu przybliżonego. Przy porównaniu dwóch map wymagane są informacje o metodzie, jednostce, definicji powierzchni oraz skali. Rozkład czerwieni na dwóch automatycznie skalowanych obrazach nie daje ilościowego porównania.

[Woda w OCA](https://organicchemistryalpha.com/sekcja-naukowa/?oca_lang=pl#REG-5635) · [Woda w LIDO](https://lidocaineshop.com/sekcja-naukowa/?oca_lang=pl#REG-5635) · [Seria filmowa](https://organicchemistryalpha.com/oca-science-films/?l=pl)

---

## 01 · Cząsteczka

**Teza do sprawdzenia.** Obrót sztywny zachowuje kąt między wiązaniami. Zmiana projekcji może zmienić jego pozorną wartość. W zadaniu oznacz wyraźnie trzy atomy A–B–C i środkowy atom B.

Oblicz wektory u = A − B i v = C − B. Dla niezerowych wektorów oblicz kąt jako atan2(‖u × v‖, u · v). Wynik wyraź w stopniach. Gdy ramię ma zerową długość, odmów pomiaru. Dla obrotu kamery przeliczaj wyłącznie obraz. Przy tworzeniu konformera zapisz nowy identyfikator geometrii.

**Próba.** Wygeneruj dydaktyczne kąty 104,5° i 180°. Odczytaj każdy po 12 obrotach. Błąd bezwzględny odczytu po zmianie kamery powinien być mniejszy niż 0,01°. W osobnym teście wczytaj ten sam link na drugiej domenie. Sprawdź identyfikatory trzech atomów, tryb, wersję danych i kąt. Różne identyfikatory REF-WATER oraz REG-5635 wymagają jawnego wyboru wersji dydaktycznej lub rejestrowej.

**Dowód dla wspierających.** Dwa zdjęcia tego samego modelu w różnych perspektywach i tabela pomiarów. Jako kontrolę pokaż zmianę kąta skręcenia w dwóch różnych konformerach wraz z identyfikatorem geometrii.

## 02 · Energia

**Teza do sprawdzenia.** Ostatnia zarejestrowana energia może pochodzić z nieukończonego zadania. Zapis zakończenia procesu, zbieżność elektronowa i geometryczna to trzy niezależne informacje w kontroli optymalizacji kwantowochemicznej z SCF.

Dla każdej struktury zapisz skład, kolejność i łączność atomów, ładunek, multipletowość, środowisko, ograniczenia optymalizacji, poziom teorii, bazę, wersję programu, tolerancje i typ energii. Wykres oznacz „numer kroku optymalizacji”. Ten numer nie określa czasu fizycznego.

- Dla każdej metody m licz ΔE(m,i) = E(m,i) − E(m,ref). Konformer odniesienia musi mieć ten sam identyfikator w zestawieniu metod. Podaj, czy geometrie były dla każdej metody ponownie optymalizowane.
- Nie mieszaj w jednej kolumnie energii elektronowej, energii z poprawką drgań zerowych i energii swobodnej. Dla wartości termodynamicznych podaj temperaturę, stan standardowy i założenia.
- Po zakończeniu pełnej optymalizacji zbadaj właściwe mody drgań. Dla nieograniczonej cząsteczki nieliniowej oczekuje się 3N−6 modów wewnętrznych, dla liniowej 3N−5. Bardzo małe urojone częstości wymagają kontroli numerycznej i obejrzenia przemieszczeń. Zapisz wykluczenia i sposób postępowania z ruchami zewnętrznymi.

**Próba.** Wprowadź ukończone obliczenie, przerwane działanie, brak flagi geometrycznej i niepowodzenie SCF. Porównanie pomiędzy metodami wykonuj na wspólnym zbiorze poprawnie skończonych obliczeń. Osobno pokaż wykluczone identyfikatory. Wynik bez analizy drgań nie otrzymuje etykiety potwierdzonego minimum.

**Dowód dla wspierających.** Dla planu 20 struktur prowadź osobne liczniki przygotowanych wejść, uruchomionych prac, zbieżnych wyników, wykonanych analiz drgań i niezależnych powtórzeń. Nie sumuj tych zbiorów jako liczby unikatowych struktur.

## 03 · Geometria

**Teza do sprawdzenia.** Identyczna liczba ostrzeżeń może skrywać zmianę przynależności rekordów. Zdefiniuj tożsamość elementu jako zestaw identyfikatora struktury, wariantu i pary atomów. Pokaż też osobny raport na poziomie kart.

W przykładzie jednowymiarowym pozycje 0,0006 i 1,6714 Å dzieli 1,6708 Å. Po zaokrągleniu obu pozycji do kroku 0,001 Å otrzymujemy 0,001 i 1,671 Å. Różnica wynosi 1,670 Å i przy kryterium ściśle większym od 1,67 Å ostrzeżenie znika. Zaokrąglenie samej odległości do trzech miejsc dałoby 1,671 Å. Kolejność operacji ma znaczenie.

Dla dwóch punktów 3D i kroku zapisu h, jeśli każdą współrzędną zaokrąglono do najbliższej wielokrotności h, przesunięcie różnicy na jednej osi wynosi najwyżej h. Z nierówności trójkąta błąd długości jest więc nie większy niż √3 h. Przy h = 0,001 Å daje to górne ograniczenie około 0,00173 Å dla samego zaokrąglania. Nie jest to odchylenie standardowe ani przedział ufności.

**Próba.** Sprawdź wartości poniżej, na granicy i powyżej progu z ustaloną regułą zapisu. Dla zbiorów A i B zwróć A∩B, A∖B, B∖A oraz brakujące dane. Jeśli przy powtórzeniu zmienia się równocześnie metoda i precyzja, dodaj dwa osobne ramiona porównania, w każdym zmieniając tylko jeden czynnik.

**Dowód dla wspierających.** Pokaż wykaz zmian identyfikatorów oraz odnośnik do definicji każdego zbioru. Liczniki 483 i 125 widoczne na witrynach dotyczą kryterium OCA i jego zestawów. Samo pokrycie zbiorów nie stanowi replikacji zewnętrznej.

## 04 · Atlas mózgu

**Teza do sprawdzenia.** Ten sam indeks w dwóch tomach obrazowania nie musi oznaczać tej samej lokalizacji anatomicznej. Przekształcenie współrzędnych indeksowych do wspólnej przestrzeni wymaga znanej orientacji oraz rozmiaru wokseli. Zestawienie różnych przestrzeni wymaga dodatkowo jawnej rejestracji obrazów.

**Próba.** Do testu użyj sztucznego fantomu z asymetrycznymi punktami. W skrypcie pozycję RAS w milimetrach wyznacza (10−2j, 20+i, −5+3k). Dla indeksu (3,1,1) oczekujemy (8,23,−2) w RAS i (−8,−23,−2) w LPS. Oprócz równania odwrotnego sprawdź niezależnie zapisane kotwice. Ta sama pomyłka w przejściu i powrocie może dać pozornie poprawny wynik.

Przy przejściu do najbliższego wokselu na fantomie dopuść do 0,5 woksela na każdej osi. Dla rzeczywistych obrazów przedstaw błędy względem niezależnie opisanych punktów w milimetrach i zdefiniuj tolerancję w zależności od zadania. Interpolację dla dyskretnych etykiet dobierz tak, by nie wprowadzać nowych klas.

**Dowód dla wspierających.** Zestaw trzech ekranów z jednym celem oraz liczbą poprawnie odnalezionych punktów na fantomie. Zgodność anatomiczna i wartość kliniczna pozostają odrębnymi pytaniami.

## 05 · Neuron

**Teza do sprawdzenia.** W najprostszym modelu całkującym z upływem suma dwóch skoków napięcia zależy od odstępu. W umownych jednostkach spoczynek wynosi 0, a próg 1. Stan początkowy jest spoczynkowy. Oba idealne skoki wynoszą 0,6. Pomiędzy nimi napięcie zanika wykładniczo ze stałą czasową τ.

Tuż po drugim skoku, przed resetem, wartość wynosi 0,6 × (1 + exp(−Δt/τ)). Dla Δt = 0,2τ otrzymujemy około 1,091, dla Δt = τ około 0,821. Granica to Δt = τ ln(1,5), czyli około 0,405τ. Wskaż jawnie, czy wyładowanie następuje przy osiągnięciu, czy dopiero po przekroczeniu progu.

**Próba.** Zamiast oceniać płynność animacji porównaj z powyższym wynikiem liczbowym. W obliczeniu numerycznym powtórz zadanie przy kroku o połowę mniejszym. Zapisz sposób obsługi bodźca między punktami siatki czasu. Gdy zmienia się decyzja o wyładowaniu, wyświetl ostrzeżenie o wrażliwości wyniku.

**Dowód dla wspierających.** Dwa wykresy na tej samej skali z zaznaczoną chwilą drugiego impulsu i przewidzianym progiem. To przykład działania modelu, bez interpretacji zdrowotnej.

## 06 · Receptory

**Teza do sprawdzenia.** Różne dane o tym samym celu biologicznym odpowiadają na odmienne pytania.

| Warstwa | Informacja wymagana przy odczycie | Ostrożny wniosek |
|---|---|---|
| Mapa PET | Znacznik, miara obrazu, populacja, przestrzeń, skala | Przestrzenny rozkład sygnału danej miary |
| Ilość białka | Gatunek, tkanka, test i normalizacja | Zawartość białka w próbce w warunkach pomiaru |
| Wiązanie | Cel, typ testu, jednostka, warunki | Cecha wiązania zmierzona w tym teście |
| Odpowiedź funkcjonalna | Odczyt, badany układ, próba odniesienia i warunki | Efekt dla badanego układu i zdefiniowanego odczytu |

**Próba.** Ukryj pomiar funkcjonalny. Sprawdź, czy podsumowanie, eksport, opis alternatywny i odpowiedź asystenta zachowują informację o braku tej warstwy. W zestawie testowym umieść także dwa różne gatunki i dwie różne metody. Każde łączenie wymaga wskazania zgodności lub opisania ograniczeń.

**Dowód dla wspierających.** Karta z czterema pytaniami i opcją „te dane nie pozwalają rozstrzygnąć”. Publikacja Hansen i wsp. przedstawia atlas grupowy 19 receptorów i transporterów łącznie. Nie daje samodzielnej podstawy do stwierdzenia działania związku na konkretną osobę.

## 07 · Pomiary

**Teza do sprawdzenia.** [Etanol](https://organicchemistryalpha.com/oca-science-films/?l=pl#21) i [eter dimetylowy](https://organicchemistryalpha.com/oca-science-films/?l=pl#22) mają ten sam wzór sumaryczny. Ćwiczenie polega na uzasadnieniu wyboru spośród dwóch znanych możliwości. Oba wskazane w źródłach widma IR dotyczą fazy gazowej.

Przed zestawieniem sprawdź źródło, fazę, zakres, rozdzielczość, jednostki i kierunek osi oraz znaczenie osi pionowej. Jeżeli potrzebne jest przeliczenie transmitancji T na absorbancję, użyj A = −log₁₀(T) dla dodatniej bezwymiarowej transmitancji. Wartość procentową najpierw podziel przez 100. Wartości zerowych i ujemnych nie zastępuj dowolną stałą bez opisu.

**Próba.** Na syntetycznym wykresie wyklucz fragment potrzebny do udzielenia odpowiedzi, odwróć kierunek osi i sprawdź przypadek z inną fazą. Dla realnego zadania wybierz obszary przed oceną odpowiedzi. Porównaj przypisanie O–H z dopasowaniem pozostałych pasm i alternatywną interpretacją. Bez danych o kalibracji lub replikatach nie podawaj wymyślonej niepewności.

**Dowód dla wspierających.** Dwa odsyłacze do danych, publiczne kryteria rozwiązania i ślepa próba. Zanim udostępnisz cudze grafiki lub dane do pobrania, potwierdź dopuszczalne warunki ich wykorzystania.

## 08 · Uczenie ML

**Teza do sprawdzenia.** Znajomość bliskich analogów w zbiorze treningowym może ułatwiać prognozę. W pilotażu estymujemy temperaturę wrzenia w kelwinach przy jednym ciśnieniu odniesienia. Wyłącz rekordy bez zgodnej definicji, zachowując rejestr wykluczeń. Oddziel eksperymentalną wartość docelową od przewidywań innych modeli.

1. Przed podziałem połącz rekordy powtarzające tę samą tożsamość. Zapisz sposób obsługi izomerów, mieszanin, soli i braków. Każdej substancji przypisz grupę według ustalonej reguły.
2. Przeprowadź osobno podział losowy po tożsamości i podział według grup. Zbiór zewnętrzny zachowaj do końca. Usuń z niego duplikaty danych treningowych lub jawnie oznacz brak niezależności.
3. Imputację, skalowanie, wybór zmiennych i strojenie przeprowadzaj wyłącznie w treningowej części każdego podziału. Porównuj model z medianą tej części. Raportuj średni błąd bezwzględny MAE, liczebność, odsetek odmów prognozy i największe odchylenia według rodzin.
4. Ustal regułę odległości od przykładów treningowych i próg ostrzeżenia przed testem. Gdy model odmawia prognozy, pokaż także wyniki modelu odniesienia na tej samej puli dopuszczonych obiektów. Pokaż pokrycie całej puli.

**Próba.** Wstaw celowo ten sam identyfikator po obu stronach podziału oraz osobno tę samą rodzinę pod nowym identyfikatorem. Test rozłączności powinien zatrzymać raport w obu przypadkach dla wariantu grupowego. Dla syntetycznego treningu 300, 325 i 350 K mediana wynosi 325 K. Dla testu 315 i 355 K średni błąd tej stałej prognozy wynosi 20 K. Te wartości sprawdzają rachunek, nie opisują jakości rzeczywistego modelu.

**Dowód dla wspierających.** Opublikuj też wynik, jeżeli model przegrał z prostą medianą. Zmiana modelu po zobaczeniu zewnętrznego testu wymaga kolejnej niezależnej próby do potwierdzenia uogólnienia.

## 09 · Publikacje

**Teza do sprawdzenia.** Poprawne metadane mogą prowadzić do artykułu, który tylko częściowo wspiera podane twierdzenie. Rozdziel identyfikację pracy, sprawdzenie aktualności i ocenę treści.

Zapisz dosłowne brzmienie ocenianego zdania OCA, źródło, wersję, lokalizację dowodu, zakres danych, ocenę recenzenta oraz datę. W pracach bez DOI zachowaj alternatywny trwały identyfikator. Przy braku dostępu do pełnego tekstu wyraźnie zaznacz ocenę na podstawie abstraktu.

**Próba.** Przygotuj trzy kontrolne przypadki. Pierwszy ma poprawny DOI bez ocenionego fragmentu. Drugi zawiera wynik dla grupy i zbyt szeroką tezę o osobie. W trzecim do syntetycznej publikacji przypisano komunikat o wycofaniu. Oczekuj odpowiednio „do oceny”, „częściowe poparcie” albo „brak poparcia” zgodnie z brzmieniem tezy oraz „wycofana, sprawdź powiązane treści”. Wersje skorygowane odróżniaj od wycofanych. Brak wyniku przy awarii usługi ma pozostać stanem nieznanym.

**Dowód dla wspierających.** Porównaj wskazania dwóch osób oceniających te same zdania niezależnie. Podaj liczbę zgodnych ocen, całkowitą liczebność i przyczyny rozbieżności. Zostaw odsyłacz do wersji przed korektą oraz po niej.

---

## Minimum raportu miesięcznego dla wspierających

> W tej iteracji sprawdzaliśmy **[jedno pytanie]**. Zakres obejmował **[zbiór i wersję]**. Z **[N prób]** zgodnych z kryterium było **[n]**, a **[m]** dało odmienny wynik. W **[k]** przypadkach zabrakło danych. Pełny wykaz **[link]**. Taki wynik pozwala stwierdzić **[wniosek]**. Nadal nie wiadomo **[ograniczenie]**. Kolejną próbę zmieni **[konkretna obserwacja]**.

Sprawdź, czy n + m + k = N dla rozłącznych kategorii przy jednej próbie na jednostkę analizy. Prób ponowionych nie dodawaj do liczby unikatowych kart. W osobnej rubryce wskaż koszty udokumentowane i proponowane. Przy braku potwierdzonego finansowania pracę oznacz jako własną lub planowaną.

## Źródła i materiały odniesienia

Materiały poniżej stanowią podstawę metod i przykładów. Konkretne tolerancje testów są propozycją projektu. Odsyłacz do wpisu OCA dokumentuje własny opis audytu.

**01 · Cząsteczka**  
[NIST CCCBDB · dane eksperymentalne H₂O](https://cccbdb.nist.gov/exp2x.asp?casno=7732185) · [RDKit · kąty i przekształcenia modeli](https://rdkit.org/docs/source/rdkit.Chem.rdMolTransforms.html)

**02 · Energia**  
[ORCA 6.1 · optymalizacja geometrii](https://www.faccts.de/docs/orca/6.1/manual/contents/structurereactivity/optimizations.html) · [ORCA 6.1 · analiza drgań](https://www.faccts.de/docs/orca/6.1/manual/contents/structurereactivity/frequencies.html) · [QCArchive · zapis kroków optymalizacji](https://docs.qcarchive.molssi.org/user_guide/records/optimization.html)

**03 · Geometria**  
[BIPM · przewodnik JCGM 100 o niepewności pomiaru](https://www.bipm.org/en/doi/10.59161/JCGM100-2008E) · [OCA · publiczny opis audytu modeli](https://patronite.pl/post/109052/audyt-32-458-modeli-ten-sam-licznik-szesc-innych-wynikow)

**04 · Atlas mózgu**  
[3D Slicer · układy współrzędnych LPS i RAS](https://slicer.readthedocs.io/en/5.10/user_guide/coordinate_systems.html) · [NiBabel · współrzędne obrazu i przestrzeni](https://nipy.org/nibabel/coordinate_systems.html)

**05 · Neuron**  
[EPFL · Neuronal Dynamics, modele integrujące sygnał](https://neuronaldynamics.epfl.ch/online/Ch1.S3.html)

**06 · Receptory**  
[Hansen i wsp. · atlas PET receptorów i transporterów](https://pmc.ncbi.nlm.nih.gov/articles/PMC9630096/) · [IUPHAR · słownik powinowactwa i skuteczności](https://pharmacologyeducation.org/glossary/)

**07 · Pomiary**  
[NIST Chemistry WebBook · etanol, IR w fazie gazowej](https://webbook.nist.gov/cgi/cbook.cgi?ID=C64175&Index=0&Type=IR-SPEC&Units=SI) · [NIST Chemistry WebBook · eter dimetylowy, IR w fazie gazowej](https://webbook.nist.gov/cgi/cbook.cgi?ID=C115106&Index=0&Type=IR-SPEC)

**08 · Uczenie ML**  
[scikit-learn · podział grupowy GroupKFold](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html) · [scikit-learn · unikanie wycieku danych](https://scikit-learn.org/stable/common_pitfalls.html)

**09 · Publikacje**  
[Crossref · metadane prac naukowych](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) · [Crossref · dane Retraction Watch](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/) · [Hansen i wsp. · przykład artykułu do weryfikacji](https://pmc.ncbi.nlm.nih.gov/articles/PMC9630096/)
