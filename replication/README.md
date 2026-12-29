# GEO-01 · Co zmienia obrót modelu?

**Pytanie.** Czy z liniowego rzutu trzech atomów wynika, że leżą w przestrzeni na jednej prostej?

**Typ dowodu.** To symulacja dydaktyczna i sprawdzenie algorytmu na jawnych danych. Kąty są zakodowane w modelach. Odtworzenie wartości nie jest eksperymentalnym potwierdzeniem geometrii cząsteczki. W tym zadaniu nie wykonujemy DFT ani analizy PET.

## Dane i granice modelu

W [coordinates.json](coordinates.json) zapisano trzy punkty w kolejności H–O–H oraz O–C–O. Środkowy atom jest wierzchołkiem. Długości ramion znormalizowano do jedności. Nie wolno ich interpretować jako odległości w angstremach.

- Dla H₂O przyjęto położenia skrajnych atomów (±sin 52,25°, cos 52,25°, 0).
- Dla CO₂ przyjęto (±1, 0, 0). W tej orientacji oś cząsteczki pokrywa się z osią obrotu.
- W obu przypadkach wierzchołek jest w początku układu współrzędnych.

Punkty odniesienia to [NIST CCCBDB, H₂O, wiersz aHOH](https://cccbdb.nist.gov/listgeomexpx.asp?casno=7732185) i [NIST CCCBDB, CO₂, wiersz aOCO](https://cccbdb.nist.gov/exp2x.asp?casno=124389). Współrzędne w tym pakiecie zostały wyprowadzone z modelu idealizowanego.

## Wykonanie

Przejdź do katalogu głównego projektu. Potrzebny jest Python 3.10 lub nowszy i jego standardowa biblioteka. Możesz użyć polecenia `python3` zamiast `python`, jeśli tak nazywa się interpreter.

```sh
python replication/geometry.py --tilt 0
python replication/geometry.py --tilt 45
python replication/geometry.py --tilt 90
python -m unittest discover -s tests -v
```

Skrypt wypisuje JSON. Trzy liczby w każdym wierszu [wzorca](reference.json) oznaczają kolejno kąt w przestrzeni przed obrotem, po obrocie i kąt po rzucie na płaszczyznę XY. Wszystkie wartości wyrażono w stopniach.

| Obrót wokół X | H₂O w 3D | H₂O w rzucie | CO₂ w 3D | CO₂ w rzucie |
|---:|---:|---:|---:|---:|
| 0° | 104,5° | 104,5° | 180° | 180° |
| 45° | 104,5° | 122,598540° | 180° | 180° |
| 90° | 104,5° | 180° | 180° | 180° |

## Niezależne sprawdzenie

1. Odczytaj współrzędne. Wykonaj sztywny obrót wokół osi X. X pozostaje bez zmian. Dla kąta obrotu t nowe wartości wynoszą y′ = y cos t − z sin t i z′ = y sin t + z cos t.
2. Oblicz kąt między ramionami w 3D, a następnie pomiń z′ i powtórz obliczenie. Jeśli rzut ramienia ma normę poniżej 10⁻¹², kąt rzutu jest nieokreślony. Skrypt zwraca wtedy `null`.
3. Dla symetrycznego układu H₂O sprawdź wynik inną drogą. Połowa kąta w rzucie to atan2(sin 52,25°, |cos 52,25° · cos t|). Zwróć uwagę na kolejność argumentów atan2 w swoim narzędziu.
4. Porównaj liczby z plikiem wzorcowym przed zaokrągleniem. Dopuszczalna bezwzględna różnica wynosi 10⁻⁶ stopnia na każdą wartość. Jest to tolerancja numeryczna testu algorytmu. Nie określa dokładności danych fizycznych.
5. Udokumentuj wersję plików, program, środowisko, parametry, wyniki i największą różnicę. Rozróżnij ponowne wykonanie skryptu, niezależną implementację i analizę nowych danych. Opisz też próby nieudane.

**Warunek podważający poprawność demonstracji.** Jeśli po sztywnym obrocie kąt w 3D zmienia się ponad tolerancję, sprawdź kolejność atomów, przeliczenie stopni na radiany i sposób rzutowania. Dla obrotu o 90° oba rzuty powinny być liniowe. Inna oś obrotu daje inne rzuty.

[Wróć do przewodnika](../README.md) · [Zasady zgłaszania wyników](../CONTRIBUTING.md)
