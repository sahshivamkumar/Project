import heapq
from queue import Queue
from datetime import datetime
import random
import math

# ========== Data Structures ==========

class Driver:
    def __init__(self, driver_id, name, location, rating):
        self.driver_id = driver_id
        self.name = name
        self.location = location  # (x, y)
        self.rating = rating      # 1.0 to 5.0

    def __repr__(self):
        return f"{self.name} (ID: {self.driver_id}, Rating: {self.rating}, Loc: {self.location})"

class Rider:
    def __init__(self, rider_id, name, location, destination):
        self.rider_id = rider_id
        self.name = name
        self.location = location      # (x, y)
        self.destination = destination  # (x, y)

    def __repr__(self):
        return f"{self.name} (ID: {self.rider_id}, From: {self.location} To: {self.destination})"

# ========== Global Stores ==========

available_drivers = []     # priority queue (heapq)
rider_queue = Queue()      # queue of rider requests
ride_history = []          # list of dicts


# ========== Utility Functions ==========

def calculate_distance(loc1, loc2):
    return math.hypot(loc1[0] - loc2[0], loc1[1] - loc2[1])

def add_driver():
    name = input("Driver name: ")
    x, y = map(float, input("Driver location (x y): ").split())
    rating = float(input("Driver rating (1.0 - 5.0): "))
    driver_id = f"D{random.randint(1000, 9999)}"
    driver = Driver(driver_id, name, (x, y), rating)

    # Push to priority queue: closer and higher-rated driver = higher priority (lower value)
    heapq.heappush(available_drivers, (0, -rating, driver))  # distance is 0 for now; updated during matching
    print(f"Driver added: {driver}")

def request_ride():
    name = input("Rider name: ")
    x1, y1 = map(float, input("Pickup location (x y): ").split())
    x2, y2 = map(float, input("Destination location (x y): ").split())
    rider_id = f"R{random.randint(1000, 9999)}"
    rider = Rider(rider_id, name, (x1, y1), (x2, y2))
    rider_queue.put(rider)
    print(f"Ride requested by {rider}")

def match_driver_to_rider():
    if rider_queue.empty():
        print("No riders in queue.")
        return
    if not available_drivers:
        print("No available drivers.")
        return

    rider = rider_queue.get()

    # Create a fresh priority queue with distances calculated from the rider's pickup point
    temp_drivers = []
    for _, _, driver in available_drivers:
        distance = calculate_distance(rider.location, driver.location)
        heapq.heappush(temp_drivers, (distance, -driver.rating, driver))

    if not temp_drivers:
        print("No drivers found.")
        return

    distance, neg_rating, best_driver = heapq.heappop(temp_drivers)
    available_drivers.clear()
    for d in temp_drivers:
        heapq.heappush(available_drivers, d)

    print(f"\n✅ Matched Driver: {best_driver.name} to Rider: {rider.name}")
    print(f"Distance: {distance:.2f} units | Driver Rating: {-neg_rating:.1f}")

    ride = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "rider": rider.name,
        "driver": best_driver.name,
        "pickup": rider.location,
        "destination": rider.destination,
        "distance": distance,
        "rating": -neg_rating
    }
    ride_history.append(ride)

def view_ride_history():
    if not ride_history:
        print("No rides have been completed.")
        return
    print("\n===== Ride History =====")
    for ride in ride_history:
        print(f"{ride['timestamp']}: {ride['driver']} → {ride['rider']}, Distance: {ride['distance']:.2f}, Rating: {ride['rating']}")

def list_available_drivers():
    print("\nAvailable Drivers:")
    for _, _, driver in available_drivers:
        print(f"- {driver.name} | Rating: {driver.rating} | Location: {driver.location}")

def list_rider_queue():
    print("\nRider Queue:")
    temp = []
    while not rider_queue.empty():
        rider = rider_queue.get()
        print(f"- {rider.name} from {rider.location} to {rider.destination}")
        temp.append(rider)
    for rider in temp:
        rider_queue.put(rider)

# ========== Menu ==========

def main():
    while True:
        print("\n====== Ride-Sharing Dispatch Simulator ======")
        print("1. Add Driver")
        print("2. Request Ride")
        print("3. Match Driver to Rider")
        print("4. View Ride History")
        print("5. List Available Drivers")
        print("6. View Rider Queue")
        print("7. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            add_driver()
        elif choice == "2":
            request_ride()
        elif choice == "3":
            match_driver_to_rider()
        elif choice == "4":
            view_ride_history()
        elif choice == "5":
            list_available_drivers()
        elif choice == "6":
            list_rider_queue()
        elif choice == "7":
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
