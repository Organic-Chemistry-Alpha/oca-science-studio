# Jak pomóc w OCA Science Studio

Masz pytanie, pomysł albo wynik, który nie zgadza się z naszym? Każdy z tych głosów pomaga w innym miejscu. Wsparcie finansowe nie jest warunkiem udziału.

## Wybierz drogę

1. Wyszukaj w Issues numer karty lub filmu. Jeżeli problem już istnieje, dopisz odtwarzalny przykład. Po włączeniu formularzy na GitHubie wybierz **Issues → New issue**.
2. Do usterki ekranu użyj [formularza modelu](.github/ISSUE_TEMPLATE/01-model.yml). Opisz pierwsze otwarcie osobno od odświeżenia.
3. Dla kontroli obliczenia wybierz [formularz niezależnej próby](.github/ISSUE_TEMPLATE/02-replikacja.yml). Przyjmujemy zgodność, rozbieżność i brak rozstrzygnięcia.
4. Dla napisów, dostępności i scenariuszy jest [formularz lekcji](.github/ISSUE_TEMPLATE/03-lekcja.yml). Wskaż oczekiwany efekt dydaktyczny.
5. Pomysł bez konkretnego błędu można omówić w [Discussions](https://github.com/Organic-Chemistry-Alpha/oca-science-studio/discussions). Przy braku konta GitHub możesz skorzystać z kontaktu podanego w [sekcji naukowej OCA](https://organicchemistryalpha.com/sekcja-naukowa/?oca_lang=pl).

**Prywatność.** Zgłoszenia są publiczne. Nie zamieszczaj danych uczniów i pacjentów, danych płatniczych, identyfikatorów sesji ani zrzutów paneli administracyjnych. Materiały innych twórców opisuj przez publiczne źródło i fragment potrzebny do sprawdzenia wniosku.

## Przygotowanie zmiany

Zacznij od jednego zagadnienia. Uzgodnij zakres i [zasady wykorzystania pliku](docs/prawa.md) przed przekazaniem kodu lub ilustracji. Opisz różnicę między poprzednią a proponowaną wersją, wskaż źródło, metodę oraz wynik testu. Dla kodu wykonaj z głównego katalogu:

```sh
python -m unittest discover -s tests -v
```

Dla zmian wizualnych opisz działanie na telefonie, na komputerze i przy nawigacji klawiaturą. Przed połączeniem zmiany osoba sprawdzająca weryfikuje źródło oraz powtarza próbę. Autorstwo publikuj zgodnie z uzgodnieniem z osobą wnoszącą wkład.

## Kiedy zamknąć zgłoszenie

Dołącz odsyłacz do różnicy w plikach, opis wyniku po zmianie i wersję. Jeżeli nie udało się potwierdzić błędu, zaznacz brak rozstrzygnięcia. Wycofanie wniosku naukowego powinno pozostawić czytelną historię korekty.
