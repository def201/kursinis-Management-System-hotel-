import csv
from abc import ABC, abstractmethod
from datetime import datetime


class Person:
    def __init__(self, name, person_id):
        self._name = name
        self._id = person_id

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Vardas negali būti tuščias")
        self._name = value.strip()

    @property
    def person_id(self):
        return self._id

    @person_id.setter
    def person_id(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("ID negali būti tuščias")
        self._id = value.strip()

    def display_info(self):
        print(f"Vardas: {self._name}")
        print(f"ID: {self._id}")


class Guest(Person):
    def __init__(self, name, guest_id, phone):
        super().__init__(name, guest_id)
        self._phone = phone
        self._reservations = []

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        value = str(value).strip()
        if len(value) < 5:
            raise ValueError("Telefono numeris per trumpas")
        self._phone = value

    def add_reservation(self, reservation):
        self._reservations.append(reservation)

    def display_info(self):
        super().display_info()
        print(f"Telefonas: {self._phone}")
        print(f"Rezervacijų kiekis: {len(self._reservations)}")


class Employee(Person):
    def __init__(self, name, employee_id, role):
        super().__init__(name, employee_id)
        self._role = role

    def display_info(self):
        super().display_info()
        print(f"Pareigos: {self._role}")


class Room(ABC):
    def __init__(self, room_number, price_per_night):
        self._room_number = room_number
        self._price_per_night = price_per_night
        self._is_available = True

    @property
    def room_number(self):
        return self._room_number

    @property
    def price_per_night(self):
        return self._price_per_night

    @property
    def is_available(self):
        return self._is_available

    def book(self):
        if not self._is_available:
            raise ValueError("Kambarys jau užimtas")
        self._is_available = False

    def release(self):
        self._is_available = True

    @abstractmethod
    def get_type(self):
        pass

    def display_info(self):
        status = "Laisvas" if self._is_available else "Užimtas"
        print(
            f"Kambarys {self._room_number} | Tipas: {self.get_type()} | "
            f"Kaina: {self._price_per_night} EUR | Būsena: {status}"
        )


class StandardRoom(Room):
    def get_type(self):
        return "Standard"


class DeluxeRoom(Room):
    def get_type(self):
        return "Deluxe"


class SuiteRoom(Room):
    def get_type(self):
        return "Suite"


class RoomFactory:
    @staticmethod
    def create_room(room_type, room_number, price_per_night):
        room_type = room_type.lower().strip()
        if room_type == "standard":
            return StandardRoom(room_number, price_per_night)
        if room_type == "deluxe":
            return DeluxeRoom(room_number, price_per_night)
        if room_type == "suite":
            return SuiteRoom(room_number, price_per_night)
        raise ValueError("Nežinomas kambario tipas")


class PriceStrategy(ABC):
    @abstractmethod
    def calculate(self, room, nights):
        pass

    @abstractmethod
    def get_name(self):
        pass


class StandardPrice(PriceStrategy):
    def calculate(self, room, nights):
        return room.price_per_night * nights

    def get_name(self):
        return "Standartinė kaina"


class LongStayDiscount(PriceStrategy):
    def calculate(self, room, nights):
        total = room.price_per_night * nights
        if nights >= 5:
            total = total * 0.9
        return total

    def get_name(self):
        return "Ilgo apsistojimo nuolaida"


class Reservation:
    def __init__(self, reservation_id, guest, room, nights, price_strategy):
        if not isinstance(guest, Guest):
            raise TypeError("guest turi būti Guest objektas")
        if not isinstance(room, Room):
            raise TypeError("room turi būti Room objektas")
        if nights <= 0:
            raise ValueError("Naktų skaičius turi būti didesnis už 0")
        if not isinstance(price_strategy, PriceStrategy):
            raise TypeError("price_strategy turi būti PriceStrategy objektas")

        self.reservation_id = reservation_id
        self.guest = guest
        self.room = room
        self.nights = nights
        self.price_strategy = price_strategy
        self.total_price = self.price_strategy.calculate(room, nights)

    def confirm(self):
        self.room.book()
        self.guest.add_reservation(self)

    def finish(self):
        self.room.release()

    def to_row(self):
        return [
            self.reservation_id,
            self.guest.name,
            self.guest.person_id,
            self.guest.phone,
            self.room.room_number,
            self.room.get_type(),
            self.nights,
            f"{self.total_price:.2f}",
            self.price_strategy.get_name(),
        ]

    def display_info(self):
        print(
            f"Rezervacija {self.reservation_id}: {self.guest.name} | "
            f"Kambarys {self.room.room_number} ({self.room.get_type()}) | "
            f"Naktys: {self.nights} | Suma: {self.total_price:.2f} EUR"
        )


class ReservationHistoryManager:
    def __init__(self, filename="hotel_history.csv"):
        self.__filename = filename
        self.__history = []

    def add_record(self, reservation):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.__history.append([timestamp] + reservation.to_row())

    def get_history(self):
        return list(self.__history)

    def save(self):
        with open(self.__filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                "Laikas",
                "Rezervacijos ID",
                "Svečias",
                "Svečio ID",
                "Telefonas",
                "Kambario numeris",
                "Kambario tipas",
                "Naktys",
                "Suma",
                "Kainos tipas",
            ])
            writer.writerows(self.__history)
        print("Istorija sėkmingai išsaugota!")

    def load(self):
        try:
            with open(self.__filename, "r", encoding="utf-8") as file:
                reader = csv.reader(file)
                next(reader)
                self.__history = [row for row in reader]
            print("Istorija sėkmingai įkelta!")
        except FileNotFoundError:
            print("Failas nerastas.")

    def show(self):
        if not self.__history:
            print("Istorija tuščia.")
            return

        for row in self.__history:
            print(
                f"[{row[0]}] {row[1]} | {row[2]} | kambarys {row[5]} "
                f"({row[6]}) | {row[7]} n. | {row[8]} EUR"
            )


class Hotel:
    def __init__(self, name):
        self.name = name
        self.rooms = []
        self.employees = []
        self.reservations = []

    def add_room(self, room):
        if not isinstance(room, Room):
            raise TypeError("Galima pridėti tik Room objektus")
        self.rooms.append(room)

    def add_employee(self, employee):
        if not isinstance(employee, Employee):
            raise TypeError("Galima pridėti tik Employee objektus")
        self.employees.append(employee)

    def find_available_room(self, room_type):
        for room in self.rooms:
            if room.is_available and room.get_type().lower() == room_type.lower():
                return room
        return None

    def create_reservation(self, reservation_id, guest, room_type, nights):
        room = self.find_available_room(room_type)
        if room is None:
            raise ValueError("Laisvų tokio tipo kambarių nėra")

        if nights >= 5:
            strategy = LongStayDiscount()
        else:
            strategy = StandardPrice()

        reservation = Reservation(reservation_id, guest, room, nights, strategy)
        reservation.confirm()
        self.reservations.append(reservation)
        return reservation

    def checkout(self, reservation_id):
        for reservation in self.reservations:
            if reservation.reservation_id == reservation_id:
                reservation.finish()
                return reservation
        raise ValueError("Rezervacija nerasta")

    def show_rooms(self):
        if not self.rooms:
            print("Kambarių nėra.")
            return
        for room in self.rooms:
            room.display_info()

    def show_reservations(self):
        if not self.reservations:
            print("Rezervacijų nėra.")
            return
        for reservation in self.reservations:
            reservation.display_info()


class HotelApp:
    def __init__(self):
        self.hotel = Hotel("Hotel Management System")
        self.history = ReservationHistoryManager()
        self._load_demo_data()

    def _load_demo_data(self):
        self.hotel.add_room(RoomFactory.create_room("standard", 101, 50))
        self.hotel.add_room(RoomFactory.create_room("standard", 102, 55))
        self.hotel.add_room(RoomFactory.create_room("deluxe", 201, 90))
        self.hotel.add_room(RoomFactory.create_room("suite", 301, 150))
        self.hotel.add_employee(Employee("Tomas", "E001", "Administratorius"))

    def run(self):
        while True:
            print("\n--- HOTEL MANAGEMENT SYSTEM ---")
            print("1. Peržiūrėti kambarius")
            print("2. Sukurti rezervaciją")
            print("3. Peržiūrėti rezervacijas")
            print("4. Atlikti checkout")
            print("5. Peržiūrėti istoriją")
            print("6. Išsaugoti istoriją į failą")
            print("7. Įkelti istoriją iš failo")
            print("0. Išeiti")

            choice = input("Pasirinkite: ").strip()

            if choice == "1":
                self.hotel.show_rooms()

            elif choice == "2":
                try:
                    reservation_id = input("Rezervacijos ID: ").strip()
                    guest_name = input("Svečio vardas: ").strip()
                    guest_id = input("Svečio ID: ").strip()
                    phone = input("Telefono numeris: ").strip()
                    room_type = input("Kambario tipas (Standard/Deluxe/Suite): ").strip()
                    nights = int(input("Naktų skaičius: ").strip())

                    guest = Guest(guest_name, guest_id, phone)
                    reservation = self.hotel.create_reservation(
                        reservation_id, guest, room_type, nights
                    )
                    print("Rezervacija sėkmingai sukurta!")
                    reservation.display_info()
                    self.history.add_record(reservation)
                except ValueError as error:
                    print(f"Klaida: {error}")

            elif choice == "3":
                self.hotel.show_reservations()

            elif choice == "4":
                reservation_id = input("Įveskite rezervacijos ID: ").strip()
                try:
                    reservation = self.hotel.checkout(reservation_id)
                    print("Checkout atliktas sėkmingai!")
                    reservation.display_info()
                except ValueError as error:
                    print(f"Klaida: {error}")

            elif choice == "5":
                self.history.show()

            elif choice == "6":
                self.history.save()

            elif choice == "7":
                self.history.load()

            elif choice == "0":
                print("Viso gero!")
                break

            else:
                print("Neteisingas pasirinkimas.")


if __name__ == "__main__":
    app = HotelApp()
    app.run()
