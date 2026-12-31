# CappySlides

🌐 **Opis, zrzuty ekranu i wskazówki dla nauczycieli:** [CappySlides na CappySoft.pl](https://cappysoft.pl/2026/12/26/cappyslides/)

Prezentacje na lekcję: otwierasz `index.html` albo jeden plik `dist/CappySlides.html` i pracujesz bez instalacji, konta i internetu. Część serii CappyOffice.

**Aplikacja:** https://app.cappysoft.pl/CappySlides/ · **Cały zbiór:** https://app.cappysoft.pl/CappyOffice/

## Co potrafi

- 8 motywów, 10 układów slajdu, tekst z listami, 17 kształtów, obrazy, tabele i 4 rodzaje wykresów.
- Odczyt i zapis PPTX (wykresy i tabele zostają edytowalne), własny format `.cslides`, PNG, PDF i wydruk z miejscem na notatki.
- Pokaz na cały ekran, punkty po kolei, widok prowadzącego z notatkami i zegarem w drugim oknie.
- „Sprawdź slajdy”: brak tytułu, małe litery, słaby kontrast, za dużo tekstu, brak opisu obrazu – z przyciskiem poprawki.
- Cztery układy ekranu, tryb jasny i ciemny, obsługa klawiaturą, polski i angielski, autozapis w przeglądarce.

## Czego nie zachowa

Animacji elementów z obcych plików PPTX, dźwięku i filmów. Aplikacja mówi o tym po otwarciu pliku.

## Testy

`python tools/test_przegladarka.py`, `python tools/test_uklady.py`, `python tools/test_pptx.py` (potrzebne: Playwright i Edge, python-pptx, openpyxl, lxml, LibreOffice). Plików PPTX **nie sprawdzono w prawdziwym programie PowerPoint** – tylko w LibreOffice i python-pptx.

Pliki wspólne z innymi aplikacjami (`uklady`, `rama`, `tekst`, `paczka`, `ikony`) zmienia się w folderze `CappyWspolne` i kopiuje skryptem.

## In English

Offline slide editor for lessons: no install, no account. Reads and writes PPTX, presenter view, accessibility checks. PPTX files were not tested in real PowerPoint.

Licencja / licence: MIT. © 2026 [CappySoft.pl](https://cappysoft.pl)

## Program na Windows, macOS i Linux

Gotowe wersje, które działają bez internetu i przeglądarki, są w [wydaniach](https://github.com/thecappiestsoft/CappySlides/releases/latest). Nie mają płatnego podpisu, więc przy pierwszym uruchomieniu system pokaże ostrzeżenie.

Buduje je GitHub Actions z folderu [`desktop/`](desktop): podnieś wersję w `desktop/package.json`, scal zmianę i dodaj tag z tym samym numerem, np. `v1.0.1`. Paczki trafią do szkicu wydania.
