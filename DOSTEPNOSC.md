# Dostępność – CappySlides

Cel: WCAG 2.2, poziom AA. Wzorzec: cappy-a11y v1.
Ostatni przegląd: 2026-12-27 (axe-core w Chrome, klawiatura sprawdzona skryptem, szerokość 320 px czyli powiększenie 400%, zwiększone odstępy tekstu, ograniczony ruch, czytanie kodu).
Czytnik ekranu (NVDA) i test ręczny: jeszcze nie wykonane.

Błędy WCAG w axe przed i po poprawkach: 128 → 18. Liczone łącznie na wszystkich sprawdzonych ekranach, po polsku i angielsku, przy 1280 i 320 px. Test automatyczny wykrywa tylko część problemów.

## Spełnione

- [x] Język strony zmienia się razem z przełącznikiem PL/EN (3.1.1)
- [x] Link „Przejdź do treści”, `<main>`, nagłówek główny i tytuł strony z nazwą ekranu (1.3.1, 2.4.1, 2.4.2)
- [x] Po przerysowaniu ekranu fokus klawiatury zostaje na miejscu, a po zmianie ekranu przechodzi na treść (2.4.3)
- [x] Kontrast tekstu co najmniej 4,5 : 1 na sprawdzonych ekranach (1.4.3)
- [x] Szerokość 320 px (powiększenie 400%) i zwiększone odstępy tekstu bez przewijania strony w bok (1.4.10, 1.4.12)
- [x] Pasek poleceń, okna i panele działają z klawiatury (2.1.1)
- [x] Wyszukiwarka poleceń pozwala uruchomić wszystko po nazwie (2.1.1)
- [x] Okna mają nazwę i oddają fokus (2.4.3, 4.1.2)
- [x] Nie ma limitów czasu ani skrótów z samej litery (2.2.1, 2.1.4)
- [x] Położenie, rozmiar i obrót obiektu można wpisać liczbami, bez przeciągania (2.5.7)

## Do zrobienia

- [ ] Test z NVDA i ręczny test klawiaturą.

## Znane ograniczenia

- Axe zgłasza 18 razy miniaturę slajdu, bo jej tekst różni się od nazwy. To fałszywy alarm: miniatura jest obrazkiem, a czytnik słyszy numer i tytuł slajdu.
- Pasek poleceń leży poza głównymi obszarami strony (dobra praktyka, nie błąd WCAG). Ma nazwę i rolę paska narzędzi.

## Zgłaszanie problemów

Problemy z dostępnością: zakładka Issues w tym repozytorium albo kontakt przez cappysoft.pl.
