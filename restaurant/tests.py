from django.test import TestCase
from .models import Menu, Booking
import datetime


class MenuTest(TestCase):
    def test_get_item(self):
        item = Menu.objects.create(name="IceCream", price=80, menu_item_description="Cold and sweet")
        self.assertEqual(str(item), "IceCream")


class BookingTest(TestCase):
    def test_booking_creation(self):
        booking = Booking.objects.create(
            first_name="John Doe",
            reservation_date=datetime.date(2026, 10, 5),
            reservation_slot=12
        )
        self.assertEqual(booking.first_name, "John Doe")
        self.assertEqual(booking.reservation_slot, 12)
