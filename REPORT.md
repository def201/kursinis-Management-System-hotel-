# Hotel Management System ataskaita

## 1. Įvadas

Šio darbo tikslas – sukurti Python programą, skirtą viešbučio kambarių ir rezervacijų valdymui. Programa leidžia peržiūrėti kambarius, sukurti rezervacijas, atlikti checkout, saugoti rezervacijų istoriją faile ir ją vėliau įkelti.

Programa paleidžiama komanda `python main.py`. Testai paleidžiami komanda `python -m unittest tests -v`.

Naudotojas programoje dirba per tekstinį meniu.

## 2. Body / Analysis

### Funkciniai reikalavimai

Programa įgyvendina šiuos funkcinius reikalavimus:
- kambarių peržiūra;
- rezervacijos sukūrimas;
- rezervacijų peržiūra;
- checkout funkcija;
- duomenų išsaugojimas į CSV failą;
- duomenų įkėlimas iš CSV failo.

### 4 OOP principai

#### Encapsulation
Naudojami privatūs atributai, pvz. `_name`, `_id`, `_phone`, `_is_available`. Prieiga prie jų valdoma per metodus ir properties.

#### Inheritance
Klasės `Guest` ir `Employee` paveldi iš klasės `Person`. Klasės `StandardRoom`, `DeluxeRoom` ir `SuiteRoom` paveldi iš klasės `Room`.

#### Polymorphism
Skirtingi kambarių tipai realizuoja metodą `get_type()`. Taip pat `display_info()` metodas veikia skirtingai priklausomai nuo objekto tipo.

#### Abstraction
Klasės `Room` ir `PriceStrategy` yra abstrakčios. Jos apibrėžia bendrą elgesį, kurį įgyvendina konkrečios klasės.

### Design pattern
Programoje naudojamas **Factory Method** principas per klasę `RoomFactory`. Ji sukuria skirtingų tipų kambarius pagal naudotojo pasirinktą kambario tipą. Šis sprendimas patogus, nes kambarių kūrimo logika laikoma vienoje vietoje.

### Composition / Aggregation
Klasė `Hotel` savo sudėtyje turi kambarius, darbuotojus ir rezervacijas. Tai parodo kompozicijos ir agregacijos naudojimą.

### Darbas su failais
Rezervacijų istorija išsaugoma į CSV failą per `ReservationHistoryManager` klasę. Taip pat galima duomenis iš failo nuskaityti atgal į programą.

### Testavimas
Programa turi `unittest` testus, kurie tikrina:
- kambarių kūrimą;
- kainos skaičiavimą;
- rezervacijos sukūrimą;
- nuolaidos taikymą;
- checkout veikimą;
- išsaugojimą ir įkėlimą iš failo.

## 3. Results

- Sukurta veikianti viešbučio valdymo sistema su tekstiniu meniu.
- Įgyvendinti pagrindiniai OOP principai.
- Pridėtas dizaino šablonas kambarių kūrimui.
- Realizuotas darbas su CSV failais.
- Parašyti vienetiniai testai pagrindinėms funkcijoms patikrinti.

## 4. Conclusions

Šis darbas parodė, kaip naudojant objektinį programavimą galima kurti aiškios struktūros sistemą. Programa leidžia valdyti kambarius ir rezervacijas, o jos struktūra lengvai plečiama. Ateityje būtų galima pridėti datas, kelių svečių kambarius, kambario paiešką pagal kainą, prisijungimo sistemą ir grafinę sąsają.
