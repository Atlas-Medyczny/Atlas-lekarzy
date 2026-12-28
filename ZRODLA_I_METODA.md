# Atlas lekarzy: źródła i metoda

Stan opisu: 28.12.2026.

## Źródła

Dane pobrano 28.12.2026.

| Pliki | Źródło | Stan danych |
|---|---|---|
| 01 (bez ludności) | Centralny Rejestr Lekarzy RP (CRL), Naczelna Rada Lekarska, [zestawienie nr 2](https://nil.org.pl/uploaded_files/1796115636_30112026-zestawienie-nr-2.pdf): województwo miejsca zameldowania | 30.11.2026 |
| 02 | CRL, [zestawienie nr 1](https://nil.org.pl/uploaded_files/1796115636_30112026-zestawienie-nr-1.pdf): okręgowe izby lekarskie | 30.11.2026 |
| 03 | CRL, [zestawienie nr 3](https://nil.org.pl/uploaded_files/1796115636_30112026-zestawienie-nr-3.pdf): wiek i płeć | 30.11.2026 |
| 04 | CRL, [zestawienie nr 4](https://nil.org.pl/uploaded_files/1796115637_30112026-zestawienie-nr-4.pdf): dziedzina i stopień specjalizacji | 30.11.2026 |
| 05 | CRL, [zestawienie nr 7](https://nil.org.pl/uploaded_files/1796115637_30112026-zestawienie-nr-7.pdf): rodzaj prawa wykonywania zawodu | 30.11.2026 |
| 06 | CRL, [zestawienie nr 5](https://nil.org.pl/uploaded_files/1796115637_30112026-zestawienie-nr-5.pdf): wydane zaświadczenia | lata 2019–2023 |
| 07 | Ministerstwo Zdrowia, Baza Analiz Systemowych i Wdrożeniowych (BASiW), [Kadry medyczne](https://basiw.mz.gov.pl/mapy-informacje/mapa-2022-2026/analizy/kadry-medyczne/kadry-medyczne/), paczka `kadra_NFZ.zip`, plik `lekarz_NFZ.xlsx` z 30.10.2026 | lata 2019–2025 |
| ludność w 01 | GUS, Bank Danych Lokalnych, za [naliczbach.pl](https://naliczbach.pl/polska/ludnosc-polski/) | 31.12.2025 |
| ludność w 07 | wyliczona z liczby lekarzy i wskaźnika na 100 tys. z pliku BASiW | lata 2019–2025 |

Strona główna zestawień CRL: <https://nil.org.pl/rejestry/centralny-rejestr-lekarzy/informacje-statystyczne>. Objaśnienia pojęć: [legenda](https://nil.org.pl/uploaded_files/1574855498_legenda-1.pdf).

**Warunki użycia:** izba prosi o podawanie źródła: Centralny Rejestr Lekarzy RP, Naczelna Rada Lekarska. Na jej stronie nie znaleziono formalnej licencji. Warunków użycia danych BASiW i GUS nie sprawdzano. Przed szerszą publikacją warto to zrobić.

## Metoda

1. **CRL:** tabele odczytano automatycznie z plików PDF. Sumy pozycji porównano z sumami w źródle i między zestawieniami.
2. **BASiW:** z arkuszy „Kraj” i „Województwa” wzięto wiersze, w których wiek, rodzaj świadczeń, specjalność komórki i powiat mają wartość „Razem”. Dziedzinę „Razem” pominięto, bo występuje dwa razy z różnymi wartościami. Brak wiersza dla województwa zapisano jako 0.
3. **Kontrola BASiW:** w każdej dziedzinie i roku suma województw jest nie mniejsza niż liczba dla Polski, a żadne województwo jej nie przekracza. Ludność w 2025 r. zgadza się z danymi GUS dla wszystkich województw.
4. **Wskaźniki:** na 10 tys. mieszkańców = wykonujący zawód / ludność × 10 000. Dla specjalizacji: lekarze / ludność w danym roku × 100 000.
5. **Korelacja:** współczynnik rang Spearmana dla województw albo izb.
6. **Granice na mapie** są uproszczone. Powstały z przypisania obszaru do najbliższej z kilkuset miejscowości o znanym województwie. Służą tylko do wyświetlania, a nie do pomiarów.

## Ograniczenia

- **Nie łącz plików 01–06 z plikiem 07.** CRL obejmuje osoby w rejestrze. BASiW obejmuje lekarzy pracujących w ramach umów z NFZ, bez pracujących wyłącznie prywatnie.
- „Wykonujący zawód” oznacza rodzaj uprawnień, a nie potwierdzone zatrudnienie.
- Województwo w pliku 01 to miejsce zameldowania. 847 osób nie ma przypisanego województwa.
- Osoby z podwójnym prawem wykonywania zawodu są w osobnej kolumnie.
- Suma specjalizacji nie jest liczbą osób, bo lekarz może mieć ich kilka.
- W pliku 07 suma województw bywa wyższa niż liczba dla Polski, prawdopodobnie dlatego, że część lekarzy pracuje w kilku województwach. Dla kraju używaj wiersza „Polska”.
- W rzadkich dziedzinach pojedyncze osoby mocno zmieniają wskaźnik.
- Plik 05 sumuje się do 227 772. Źródło podaje 227 799, bo zawiera też 27 wpisów z błędnym formatem numeru.
- Plik 06 kończy się na 2023 r., bo tylko te lata podaje źródło. Zaświadczenie nie oznacza wyjazdu z kraju.
- Przed publikacją naukową porównaj wartości z oryginałami. Dane nie aktualizują się same.
