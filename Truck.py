# Delivering all packages and meeting requirements.
class Truck:
    # Tracking each truck's current location, mileage, departure time, and the package's its carrying.
    def __init__(self, truck_id, departure_time, packages):
        self.truck_id = truck_id
        self.current_location = "HUB"
        self.departure_time = departure_time
        self.current_time = departure_time
        # Listing the package's assigned to the truck
        self.packages = packages
        self.mileage = 0.0

    # Looking up the distance between two addresses using the address list and distances.
    def get_distance(self, address_a, address_b, addresses, distances):
        index_a = addresses.index(address_a)
        index_b = addresses.index(address_b)
        return distances[index_a][index_b]

    # Using the nearest neighbor routing algorithm to find the closest undelivered package from the truck's current location.
    def run_route(self, addresses, distances):
        # Using a copy of the package list so that packages can be removed but not mess up the original list for later status checks.
        undelivered = self.packages.copy()
        while len(undelivered) > 0:
            nearest_package = None
            shortest_distance = None
            for package in undelivered:
               # Skipping package 9 in the nearest neighbor comparisons since the truck shouldn't go toward an address that is wrong
                if package.package_id == 9 and self.current_time < "10:20":
                   continue
                # Calling package.get_address(self.current_time) so if package 9 is on the list the wrong or correct address will be for the current time.
                package_address = package.get_address(self.current_time)
                distance = self.get_distance(self.current_location, package_address, addresses, distances)
                if shortest_distance is None or distance < shortest_distance:
                    shortest_distance = distance
                    nearest_package = package

            # If package 9 is the only one left and its correct address isn't known yet, wait until 10:20
            if nearest_package is None:
                self.current_time = "10:20"
                continue

            # Driving to the nearest package's address
            self.mileage += shortest_distance
            # Truck speed is averaged at 18mph:
            travel_time_hours = shortest_distance / 18
            self.current_time = self.add_time(self.current_time, travel_time_hours)
            self.current_location = nearest_package.get_address(self.current_time)

            # Updating status and marking package as delivered
            nearest_package.delivery_time = self.current_time
            undelivered.remove(nearest_package)

        # Returning the truck to the hub after all the packages are delivered
        distance_to_hub = self.get_distance(self.current_location, "HUB", addresses, distances)
        self.mileage += distance_to_hub
        # Adding the drive time back to the hub so we know when the driver is free for another truck
        travel_time_hours = distance_to_hub / 18
        self.current_time = self.add_time(self.current_time, travel_time_hours)
        self.current_location = "HUB"

    # Converting a time string and a number of hours to travel.
    def add_time(self, time_string, hours_to_add):
        current_hours, current_minutes = time_string.split(":")
        total_minutes = int(current_hours) * 60 + int(current_minutes)
        minutes_to_add = hours_to_add * 60
        total_minutes += minutes_to_add
        new_hours = int(total_minutes // 60)
        new_minutes = int(total_minutes % 60)
        return f"{new_hours:02d}:{new_minutes:02d}"