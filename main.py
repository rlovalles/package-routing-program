import csv
from HashTable import HashTable
from Package import Package
from Truck import Truck

# Loading distance table from the distance_table.csv to a usable structure.
def load_distance_table(filename):
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        rows = list(reader)
    header = rows[0]
    # Skipping the first column
    addresses = header[1:]
    distances = []
    for row in rows[1:]:
        distance_row = [float(value) for value in row[1:]]
        distances.append(distance_row)
    # Returning a list of addresses and a list of their distances.
    return addresses, distances

# Loading package data from package_file.csv to hash table.
def load_packages(filename, hash_table):
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        # Skipping over the header row so a package isn't created from the column names.
        next(reader)
        for row in reader:
            package_id = int(row[0])
            address = row[1]
            city = row[2]
            # Skipping row 3 because it is the State column, which the program does not need.
            zip_code = row[4]
            deadline = row[5]
            weight = row[6]
            special_note = row[7]

            new_package = Package(package_id, address, city, zip_code, deadline, weight, special_note)

            # Package 9 has a wrong address and wrong zip code until 10:20 when the address is known.
            if package_id == 9:
                new_package.wrong_address = address
                new_package.wrong_zip_code = zip_code
                # The correct address:
                new_package.address = "410 S State St"
                new_package.zip_code = "84111"

            hash_table.insert(package_id, new_package)

def normalize_time(t):
    hours, minutes = t.strip().split(":")
    return f"{int(hours):02d}:{int(minutes):02d}"

# Making an intuitive interface that looks up a package ID at any given time
def print_package_status(package_id, query_time):
    pkg = ht.lookup(package_id)
    if pkg is None:
        print(f"Package {package_id} is not found!")
        return
    address = pkg.get_address(query_time)
    zip_code = pkg.get_zip_code(query_time)
    status = pkg.get_status(query_time)
    # Showing the delivery status and including the delivery time at any time
    print(f"Package {pkg.package_id} | Address: {address}, {pkg.city}, {zip_code} | "
          f"Deadline: {pkg.deadline} | Weight: {pkg.weight} | Truck: {pkg.truck_number} | "
          f"Status: {status} | Checked at: {query_time}")

# Showing the status of all 40 packages at any given time
def print_all_packages(query_time):
    print(f"\n Package Status at: {query_time}")
    for package_id in range(1, 41):
        print_package_status(package_id, query_time)

# Showing the total mileage traveled by all trucks combined
def print_total_mileage():
    total = truck1.mileage + truck2.mileage + truck3.mileage
    print(f"\nTruck 1's Mileage: {truck1.mileage}")
    print(f"Truck 2's Mileage: {truck2.mileage}")
    print(f"Truck 3's Mileage: {truck3.mileage}")
    print(f"Total Mileage of all 3 trucks: {total}")

# Making an interactive interface menu.
def run_interface():
    while True:
        print("\n::::::::Package Delivery Intuitive Interface:::::::::::")
        print("1. Single package lookup")
        print("2. Check all package statuses at any given time")
        print("3. View combined truck mileage")
        print("4. Exit")
        choice = input("Enter your choice (1-4):")
        if choice == "1":
            package_id = int(input("Enter a package ID (1-40): "))
            query_time = normalize_time(input("Enter a time to check (HH:MM): "))
            print_package_status(package_id, query_time)
        elif choice == "2":
            query_time = normalize_time(input("Enter a time to check (HH:MM): "))
            print_all_packages(query_time)
        elif choice == "3":
            print_total_mileage()
        elif choice == "4":
            print("Goodbye! Leaving the program now!")
            break
        else:
            print("Oops! Invalid choice. Please enter a number from 1 to 4.")

ht = HashTable()
load_packages("package_file.csv", ht)
addresses, distances = load_distance_table('distance_table.csv')

# Assigning packages to trucks
truck1_ids = [1, 4, 7, 13, 14, 15, 16, 19, 20, 21, 29, 30, 34, 37, 39, 40]
truck2_ids = [3, 6, 11, 12, 17, 18, 23, 25, 26, 27, 28, 31, 32, 35, 36, 38]

truck1_packages = [ht.lookup(pid) for pid in truck1_ids]
truck2_packages = [ht.lookup(pid) for pid in truck2_ids]

for pkg in truck1_packages:
    pkg.departure_time = "08:00"
    pkg.truck_number = 1

for pkg in truck2_packages:
    pkg.departure_time = "09:05"
    pkg.truck_number = 2

truck1 = Truck(1, "08:00", truck1_packages)
truck2 = Truck(2, "09:05", truck2_packages)

truck1.run_route(addresses, distances)
truck2.run_route(addresses, distances)

# Commenting this out because it's just for verification output and not part of the final interactive menu
# print("Truck 1's mileage:", truck1.mileage)
# print("Truck 2's mileage:", truck2.mileage)
# print("The time that Truck 1 finished at:", truck1.current_time)
# print("The time that Truck 2 finished at:", truck2.current_time)

# Assigning packages to Truck 3. There are only two drivers, so Truck 3 can't leave
# until Truck 1's driver is back at the hub. truck1.current_time is the time Truck 1 returns.
truck3_ids = [2, 5, 8, 9, 10, 22, 24, 33]
truck3_packages = [ht.lookup(pid) for pid in truck3_ids]

for pkg in truck3_packages:
    pkg.departure_time = truck1.current_time
    pkg.truck_number = 3

truck3 = Truck(3, truck1.current_time, truck3_packages)
truck3.run_route(addresses, distances)

# Commenting this out because it's also just for verification output and want a cleaner output when running the interactive menu
# print("Truck 3's mileage:", truck3.mileage)
# print("The time that Truck 3 finished at:", truck3.current_time)
# for pkg in truck3_packages:
#    print(f"Package {pkg.package_id} was delivered at {pkg.delivery_time}!")

# Verifying all 40 package meet deadlines.
# print("\n::::::::::::::::::::Deadline check::::::::::::::::::::")
# any_late = False
# for pid in range(1, 41):
#    pkg = ht.lookup(pid)
#    deadline = pkg.deadline if pkg.deadline != "EOD" else "17:00"
#    delivered = pkg.delivery_time

#    if delivered is None:
#        print(f"Package {pid}: Oops! Not Delivered!")
#        any_late = True
#    elif delivered > deadline:
#        print(f"Package {pid}: Ouch! Delivered late at {delivered}, deadline {pkg.deadline}")
#        any_late = True
#    else:
#        print(f"Package {pid}: Good :) Delivered at {delivered}, deadline {pkg.deadline}")

# if not any_late:
#    print("\nYay! All packages were delivered on time! :)")

# Running the interactive interface:
run_interface()