from datetime import datetime

# Node to represent each parked car
class CarNode:
    def __init__(self, plate_number, slot_number):
        self.plate_number = plate_number
        self.slot_number = slot_number
        self.entry_time = datetime.now()
        self.next = None

# Linked list to manage active parked cars
class ParkingLotLinkedList:
    def __init__(self, capacity):
        self.head = None
        self.capacity = capacity
        self.size = 0
        self.used_slots = set()

    def is_full(self):
        return self.size >= self.capacity

    def is_empty(self):
        return self.head is None

    def _generate_slot(self):
        """Dynamically allocate the first available slot number."""
        for i in range(1, self.capacity + 1):
            if i not in self.used_slots:
                return i
        return None  # Should not happen if checked with is_full()

    def park_car(self, plate_number):
        if self.is_full():
            print("🚫 Parking Lot Full! Cannot park new car.")
            return

        slot = self._generate_slot()
        new_car = CarNode(plate_number, slot)
        new_car.next = self.head
        self.head = new_car
        self.used_slots.add(slot)
        self.size += 1
        print(f"✅ Car [{plate_number}] parked at slot {slot} at {new_car.entry_time.strftime('%H:%M:%S')}")

    def exit_car(self, plate_number):
        if self.is_empty():
            print("🚗 Parking lot is empty.")
            return

        current = self.head
        prev = None
        while current:
            if current.plate_number == plate_number:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                self.used_slots.remove(current.slot_number)
                self.size -= 1
                exit_time = datetime.now()
                parked_duration = (exit_time - current.entry_time).seconds
                print(f"🚗 Car [{plate_number}] exited from slot {current.slot_number}")
                print(f"🕒 Duration parked: {parked_duration // 60} min {parked_duration % 60} sec")
                return
            prev = current
            current = current.next
        print(f"❌ Car with plate number [{plate_number}] not found in the parking lot.")

    def view_active_parking(self):
        if self.is_empty():
            print("🅿️ No cars currently parked.")
            return
        print("\n🚗 Active Parked Cars:")
        current = self.head
        while current:
            parked_since = current.entry_time.strftime('%H:%M:%S')
            print(f"• Plate: {current.plate_number} | Slot: {current.slot_number} | Parked Since: {parked_since}")
            current = current.next

    def get_free_slots(self):
        return self.capacity - self.size

# ========== Menu UI ==========

def main():
    capacity = int(input("Enter total parking lot capacity: "))
    parking_lot = ParkingLotLinkedList(capacity)

    while True:
        print("\n====== Smart Parking Lot Menu ======")
        print("1. Park Car")
        print("2. Exit Car")
        print("3. View Parked Cars")
        print("4. View Available Slots")
        print("5. Exit Program")
        choice = input("Select an option: ")

        if choice == "1":
            plate = input("Enter plate number: ").strip().upper()
            parking_lot.park_car(plate)
        elif choice == "2":
            plate = input("Enter plate number to exit: ").strip().upper()
            parking_lot.exit_car(plate)
        elif choice == "3":
            parking_lot.view_active_parking()
        elif choice == "4":
            print(f"Available Slots: {parking_lot.get_free_slots()} / {parking_lot.capacity}")
        elif choice == "5":
            print("Exiting Smart Parking Lot System.")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()
