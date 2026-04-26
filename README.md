# Hotel Management System

Programa, skirta paprastam viešbučio kambarių ir rezervacijų valdymui.

## Reikalavimai

- Python 3.10 arba naujesnė versija
- Nereikia papildomų bibliotekų

## Paleidimas

```bash
python main.py
```

## Testų paleidimas

```bash
python -m unittest tests -v
```

## Kaip naudotis

Paleidus programą, ekrane pamatysite meniu:

```text
--- HOTEL MANAGEMENT SYSTEM ---
1. Peržiūrėti kambarius
2. Sukurti rezervaciją
3. Peržiūrėti rezervacijas
4. Atlikti checkout
5. Peržiūrėti istoriją
6. Išsaugoti istoriją į failą
7. Įkelti istoriją iš failo
0. Išeiti
```

## Funkcijos

- kambarių peržiūra
- rezervacijos sukūrimas
- checkout
- rezervacijų istorijos peržiūra
- istorijos išsaugojimas į CSV failą
- istorijos įkėlimas iš CSV failo
- keli kambarių tipai: Standard, Deluxe, Suite
- ilgo apsistojimo nuolaida nuo 5 naktų

## Failų struktūra

```text
hotel_management_system/
├── main.py
├── tests.py
├── README.md
└── REPORT.md
```
