"""Lokalny sprawdzian założeń dydaktycznych OCA. Wymaga Pythona 3.9 lub nowszego.

Uruchomienie: python3 kontrola.py
Zapis do nowego pliku: python3 kontrola.py > moj-wynik.json
Bez połączeń z siecią. Wszystkie dane są syntetyczne. Skrypt nie testuje witryn.
"""
from decimal import Decimal as D, ROUND_HALF_EVEN
from math import atan2, cos, sin, sqrt, degrees, radians, exp, log, isclose
from statistics import median, mean
import json


def wymagaj(warunek, opis):
    if not warunek:
        raise ValueError(opis)


def kat(a, b, c):
    u = [x - y for x, y in zip(a, b)]
    v = [x - y for x, y in zip(c, b)]
    if not any(u) or not any(v):
        raise ValueError('Brak ramienia kąta')
    iloczyn = sum(x * y for x, y in zip(u, v))
    wektor = [u[i-2] * v[i-1] - u[i-1] * v[i-2] for i in range(3)]
    return degrees(atan2(sqrt(sum(x*x for x in wektor)), iloczyn))


def obrot(p, t):
    x, y, z = p
    a, b = cos(t), sin(t)
    y, z = a*y - b*z, b*y + a*z
    return (a*x + b*z, y, -b*x + a*z)


def czasteczka():
    bledy = []
    for wartosc in [104.5, 180.0]:
        w = radians(wartosc)
        wektory = [(1., 0., 0.), (0., 0., 0.), (cos(w), sin(w), 0.)]
        for k in range(12):
            pomiar = kat(*(obrot(p, k * radians(30)) for p in wektory))
            bledy.append(abs(pomiar - wartosc))
    wymagaj(max(bledy) < 0.01, 'Kąt zależy od obrotu')
    try:
        kat((1, 0, 0), (1, 0, 0), (0, 1, 0))
    except ValueError:
        pass
    else:
        raise ValueError('Nie odrzucono zerowego wektora')
    return {'liczba_katow_sprawdzonych_po_obrocie': len(bledy), 'maksymalny_blad_stopnie_zaokraglony': round(max(bledy), 10)}


def energia():
    def klasyfikacja(scf, geometria, zakonczono):
        if False in (scf, geometria, zakonczono):
            return 'nieukończone lub niezbieżne'
        if None in (scf, geometria, zakonczono):
            return 'brak danych'
        return 'zbieżne'
    testy = [(True, True, True), (True, True, False), (True, None, True), (False, True, True)]
    wyniki = [klasyfikacja(*x) for x in testy]
    wymagaj(wyniki == ['zbieżne', 'nieukończone lub niezbieżne', 'brak danych', 'nieukończone lub niezbieżne'], 'Błąd interpretacji zbieżności')
    return {'stany': wyniki, 'przyklad_dotyczy': 'pełnej optymalizacji kwantowochemicznej z SCF'}


def geometria():
    p, q = D('0.0006'), D('1.6714')
    prog, krok = D('1.67'), D('0.001')
    surowa = abs(q - p)
    po = abs(q.quantize(krok, rounding=ROUND_HALF_EVEN) - p.quantize(krok, rounding=ROUND_HALF_EVEN))
    wymagaj(surowa > prog and po == prog and not po > prog, 'Błąd na granicy progu')
    a = {'A', 'B', 'C'}
    b = {'B', 'C', 'D'}
    wymagaj(len(a) == len(b) and a != b and a ^ b == {'A', 'D'}, 'Błąd porównania zbiorów')
    return {'odleglosc_A': str(surowa), 'po_zaokragleniu_pozycji_A': str(po), 'zniknely': sorted(a-b), 'dodano': sorted(b-a)}


def atlas():
    # Obrót układu osi i różne rozmiary wokseli. Transformacja odwrotna
    # jest zapisana oddzielnie. Trzy kotwice mają też znane punkty świata.
    def ras(p):
        i, j, k = p
        return (10-2*j, 20+i, -5+3*k)
    def indeks(p):
        x, y, z = p
        return (y-20, (10-x)/2, (z+5)/3)
    def ras_na_lps(p):
        x, y, z = p
        return (-x, -y, z)
    punkty = [(0, 0, 0), (3, 1, 1), (2, 8, 2), (0, 1, 3), (2, 2, 1)]
    wymagaj([ras(x) for x in punkty[:3]] == [(10, 20, -5), (8, 23, -2), (-6, 22, 1)], 'Przemieszczenie kotwic')
    wymagaj([ras_na_lps(ras(x)) for x in punkty[1:3]] == [(-8, -23, -2), (6, -22, 1)], 'Błąd orientacji')
    wymagaj(all(indeks(ras(x)) == x for x in punkty), 'Niespójność przeliczeń')
    return {'liczba_punktow_fantomu': len(punkty), 'punkty_RAS_mm': [ras(x) for x in punkty]}


def neuron():
    # Model idealnych skoków bez szumu, od resetu do progu znormalizowane 0–1.
    dt = [0.2, 1.0]
    u = [0.6 * (1 + exp(-t)) for t in dt]
    wymagaj(u[0] > 1 and u[1] < 1, 'Nieoczekiwany wynik sumowania impulsów')
    granica = log(1.5)
    wymagaj(isclose(0.6 * (1 + exp(-granica)), 1.0), 'Błędna granica odstępu')
    return {'odstep_w_jednostkach_tau': dt, 'przed_resetem': [round(x, 6) for x in u], 'odstep_graniczny_tau': round(granica, 6)}


def receptory():
    # Klasyfikacja zakresu źródła, bez predykcji fizjologicznej.
    zakres = {'PET': 'rozkład sygnału znacznika', 'białko': 'ilość białka w próbce',
              'wiązanie': 'wiązanie w układzie testowym', 'funkcja': 'odpowiedź w układzie testowym'}
    def udokumentowane(warstwy):
        return {zakres[k] for k in warstwy}
    wymagaj(zakres['funkcja'] not in udokumentowane(['PET', 'białko', 'wiązanie']), 'Brak testu funkcji')
    wymagaj(len(udokumentowane(zakres)) == 4, 'Brakuje rozróżnienia warstw')
    return {'pytanie_o_funkcje_przy_samym_PET': 'brak bezpośredniego pomiaru odpowiedzi', 'liczba_warstw': len(zakres)}


def pomiary():
    # Wyłącznie przykład ochrony zakresu wyświetlania. Nie identyfikuje widm.
    def status(faza, zakres, wymagany):
        if faza != 'gaz':
            return 'inna faza'
        lo, hi = sorted(zakres)
        return 'dostępne' if lo <= min(wymagany) and hi >= max(wymagany) else 'brak pełnego zakresu'
    wyniki = [status(f, z, (3500, 3750)) for f, z in [('gaz', (4000, 600)), ('gaz', (3100, 600)), ('ciecz', (600, 4000))]]
    wymagaj(wyniki == ['dostępne', 'brak pełnego zakresu', 'inna faza'], 'Błąd kontroli wykresu')
    return {'stany_zakresu_osci': wyniki, 'jednostka': 'cm⁻¹'}


def ml():
    # Umowne etykiety, temperatury i grupy. Identyfikator substancji ma być
    # wspólny dla wszystkich jej rekordów. Zbiór testowy nie uczy mediany.
    trening = [('a', 'G1', 300), ('b', 'G2', 325), ('c', 'G2', 350)]
    test = [('d', 'G3', 315), ('e', 'G3', 355)]
    def rozlaczne(t1, t2):
        return all({r[i] for r in t1}.isdisjoint(r[i] for r in t2) for i in [0, 1])
    wymagaj(rozlaczne(trening, test), 'Wyciek grup')
    wymagaj(not rozlaczne(trening, test+[('a', 'G4', 360)]), 'Przeoczony duplikat')
    wymagaj(not rozlaczne(trening, test+[('f', 'G2', 360)]), 'Przeciek grupy treningowej')
    stala = median(x[2] for x in trening)
    mae = mean(abs(x[2] - stala) for x in test)
    wymagaj(stala == 325 and mae == 20, 'Niepoprawny model odniesienia')
    return {'mediana_treningowa_K': stala, 'MAE_odniesienia_K': mae, 'zewnetrzny_test_wykonany': False}


def publikacje():
    def stan(czy_ma_fragment, recenzja, wycofana):
        if wycofana:
            return 'wycofana, sprawdź zależne tezy'
        if not czy_ma_fragment or not recenzja:
            return 'do oceny'
        return recenzja
    wyniki = [stan(False, None, False), stan(True, 'częściowe poparcie', False), stan(True, 'poparcie', True)]
    wymagaj(wyniki == ['do oceny', 'częściowe poparcie', 'wycofana, sprawdź zależne tezy'], 'Zła kolejność kontroli źródeł')
    return {'syntetyczne_stany_rekordu': wyniki}


if __name__ == '__main__':
    testy = (czasteczka, energia, geometria, atlas, neuron, receptory, pomiary, ml, publikacje)
    wynik = {f.__name__: f() for f in testy}
    print(json.dumps({'zakres': 'Lokalne przypadki syntetyczne. Bez połączenia ze Studio i bez walidacji danych produkcyjnych.',
                      'liczba_ukonczonych_przykladow': len(wynik), 'wyniki': wynik}, indent=2, ensure_ascii=False))
