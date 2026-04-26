import os
import unittest

from main import (
    Guest,
    Hotel,
    LongStayDiscount,
    Reservation,
    ReservationHistoryManager,
    RoomFactory,
    StandardPrice,
)


class TestHotelManagementSystem(unittest.TestCase):
    def setUp(self):
        self.hotel = Hotel("Test Hotel")
        self.room1 = RoomFactory.create_room("standard", 101, 50)
        self.room2 = RoomFactory.create_room("deluxe", 201, 90)
        self.hotel.add_room(self.room1)
        self.hotel.add_room(self.room2)
        self.guest = Guest("Tomas", "G001", "+37060000000")

    def test_room_factory_creates_standard_room(self):
        room = RoomFactory.create_room("standard", 111, 60)
        self.assertEqual(room.get_type(), "Standard")
        self.assertEqual(room.room_number, 111)

    def test_standard_price_strategy(self):
        strategy = StandardPrice()
        self.assertEqual(strategy.calculate(self.room1, 3), 150)

    def test_long_stay_discount_strategy(self):
        strategy = LongStayDiscount()
        self.assertEqual(strategy.calculate(self.room1, 5), 225)

    def test_create_reservation(self):
        reservation = self.hotel.create_reservation("R001", self.guest, "standard", 2)
        self.assertEqual(reservation.total_price, 100)
        self.assertFalse(reservation.room.is_available)

    def test_create_reservation_with_discount(self):
        reservation = self.hotel.create_reservation("R002", self.guest, "standard", 5)
        self.assertEqual(reservation.total_price, 225)

    def test_checkout_releases_room(self):
        self.hotel.create_reservation("R003", self.guest, "standard", 2)
        self.hotel.checkout("R003")
        self.assertTrue(self.room1.is_available)

    def test_no_available_room_raises_error(self):
        self.hotel.create_reservation("R004", self.guest, "standard", 1)
        with self.assertRaises(ValueError):
            self.hotel.create_reservation("R005", self.guest, "standard", 1)

    def test_history_save_and_load(self):
        history = ReservationHistoryManager("test_history.csv")
        reservation = Reservation("R006", self.guest, self.room1, 2, StandardPrice())
        history.add_record(reservation)
        history.save()

        loaded_history = ReservationHistoryManager("test_history.csv")
        loaded_history.load()

        self.assertEqual(len(loaded_history.get_history()), 1)
        os.remove("test_history.csv")


if __name__ == "__main__":
    unittest.main()
