import unittest
import copy
from rules import can_book
from catalog import get_room_catalog
from services import filter_rooms, check_room_availability
from presentation import format_room_search_results
from models import Room

class TestBooking(unittest.TestCase):
    
    def test_valid_request(self):
        self.assertTrue(can_book(550, 600, 540, False, [(600, 660)]))

    def test_start_before_now(self):
        self.assertFalse(can_book(530, 580, 540, False, []))

    def test_start_equal_to_now(self):
        self.assertFalse(can_book(540, 600, 540, False, []))

    def test_invalid_and_reversed_intervals(self):
        self.assertFalse(can_book(600, 550, 540, False, []))
        self.assertFalse(can_book(-10, 50, 540, False, []))
        self.assertFalse(can_book(100, 1500, 540, False, []))

    def test_duration_exactly_120_minutes(self):
        self.assertTrue(can_book(550, 670, 540, False, []))

    def test_duration_121_minutes(self):
        self.assertFalse(can_book(550, 671, 540, False, []))

    def test_blocked_room(self):
        self.assertFalse(can_book(550, 600, 540, True, []))

    def test_overlapping_bookings(self):
        self.assertFalse(can_book(620, 650, 540, False, [(600, 660)]))

    def test_touching_endpoints(self):
        self.assertTrue(can_book(545, 600, 540, False, [(600, 660)]))
        self.assertTrue(can_book(660, 700, 540, False, [(600, 660)]))

    def test_end_of_day_boundary(self):
        self.assertTrue(can_book(1380, 1440, 1300, False, []))

    def test_multiple_existing_bookings(self):
        existing = [(600, 630), (700, 750)]
        self.assertTrue(can_book(640, 680, 540, False, existing))
        self.assertFalse(can_book(620, 650, 540, False, existing))

    def test_unchanged_existing_booking_data(self):
        existing = [(600, 660)]
        existing_copy = copy.deepcopy(existing)
        can_book(550, 600, 540, False, existing)
        self.assertEqual(existing, existing_copy)


class TestRoomCatalogAndFiltering(unittest.TestCase):

    def test_f1_capacity_filtering(self):
        catalog = get_room_catalog()
        res_50 = filter_rooms(catalog, capacity=50)
        self.assertEqual(len(res_50), 1)
        self.assertEqual(res_50[0].id, "room_404")

        res_40 = filter_rooms(catalog, capacity=40)
        room_ids = {r.id for r in res_40}
        self.assertEqual(room_ids, {"room_202", "room_404"})

    def test_f2_equipment_filtering(self):
        catalog = get_room_catalog()
        res_comp = filter_rooms(catalog, required_equipment=["Computers"])
        self.assertEqual(len(res_comp), 1)
        self.assertEqual(res_comp[0].id, "room_202")

        res_proj_wb = filter_rooms(catalog, required_equipment=["Projector", "Whiteboard"])
        room_ids = {r.id for r in res_proj_wb}
        self.assertEqual(room_ids, {"room_101", "room_202"})

    def test_f3_blocked_rooms(self):
        catalog = get_room_catalog()
        all_rooms = filter_rooms(catalog)
        self.assertNotIn("room_303", {r.id for r in all_rooms})
        
        res_boardroom = filter_rooms(catalog, capacity=10, required_equipment=["Smart TV"])
        self.assertEqual(len(res_boardroom), 0)

    def test_f4_empty_state(self):
        catalog = get_room_catalog()
        res_empty = filter_rooms(catalog, capacity=500)
        self.assertEqual(res_empty, [])
        msg = format_room_search_results(res_empty)
        self.assertEqual(msg, "No rooms match your requirements.")

    def test_f5_room_switching(self):
        catalog = get_room_catalog()
        self.assertFalse(check_room_availability("room_101", 490, 530, 470, catalog))
        self.assertTrue(check_room_availability("room_404", 480, 540, 470, catalog))
        self.assertFalse(check_room_availability("room_999", 480, 540, 470, catalog))

    def test_immutability_and_catalog_independence(self):
        catalog1 = get_room_catalog()
        catalog2 = get_room_catalog()
        
        orig_len = len(catalog1)
        filter_rooms(catalog1, capacity=30)
        self.assertEqual(len(catalog1), orig_len)

        catalog1["room_101"].capacity = 999
        self.assertEqual(catalog2["room_101"].capacity, 25)

        bookings_before = list(catalog1["room_101"].bookings)
        check_room_availability("room_101", 550, 600, 540, catalog1)
        self.assertEqual(catalog1["room_101"].bookings, bookings_before)

    def test_presentation_layer_success(self):
        catalog = get_room_catalog()
        rooms = filter_rooms(catalog, capacity=40, required_equipment=["Computers"])
        output = format_room_search_results(rooms)
        self.assertIn("Computer Lab Beta", output)
        self.assertIn("Capacity: 40", output)

if __name__ == '__main__':
    unittest.main()