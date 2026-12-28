# Atlas lekarzy

Interaktywna mapa lekarzy i dentystów w Polsce: województwa i izby lekarskie, wiek i płeć, uprawnienia, zaświadczenia oraz 83 specjalizacje na mapie w latach 2019–2025.

Aplikacja to jeden plik `index.html`. Nie wymaga serwera, instalacji ani kluczy. Dane są w środku, a z internetu pobiera się tylko krój pisma.

## Uruchomienie

- **Lokalnie:** otwórz `index.html` w przeglądarce.
- **GitHub Pages:** Settings → Pages → Deploy from a branch → `main`, folder `/ (root)`.

## Zawartość

- `index.html`: gotowa aplikacja
- `dane/`: te same dane w CSV (UTF-8, przecinek)
- `ZRODLA_I_METODA.md`: źródła, metoda i ograniczenia
- `zrodla/szablon.html`, `zrodla/granice.json`, `zrodla/zbuduj.py`: budowanie `index.html`
- `zrodla/wyciag_nfz.py`: wyciąg z pliku BASiW

Pliki CSV są kopią danych. Ich zmiana nie zmienia aplikacji: liczby trzeba poprawić w `zrodla/szablon.html`, a potem uruchomić `python zrodla/zbuduj.py`.

## Źródła danych

Centralny Rejestr Lekarzy RP (Naczelna Rada Lekarska), Ministerstwo Zdrowia (BASiW), GUS. Szczegóły w `ZRODLA_I_METODA.md`. To nieoficjalne opracowanie, niezwiązane z tymi instytucjami.
