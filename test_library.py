from staysync_core.booking import BookingManager
from staysync_core.pricing import PricingCalculator
from datetime import date

mgr = BookingManager(existing_bookings=[])
b = mgr.create("Alice", "101", date(2026, 8, 1), date(2026, 8, 3))
print("Nights booked:", b.nights())

price = PricingCalculator(120).total(b.nights(), is_loyalty_member=True)
print("Total price with loyalty discount:", price)