# Student ID: 002913438

# Part A, B, C: Supporting class to represent a single package's data.
# Used by the HashTable to store and retrieve package details and by routing algorithm to track status and delivery time.
class Package:
    def __init__(self, package_id, address, city, zip_code, deadline, weight, special_note):
        self.package_id = package_id
        self.address = address
        # Adding a wrong address for package 9
        self.wrong_address = None
        self.city = city
        self.zip_code = zip_code
        # Adding a wrong zip code for package 9
        self.wrong_zip_code = None
        self.deadline = deadline
        self.weight = weight
        self.special_note = special_note
        self.truck_number = None
        # Added departure_time to track when the package's truck actually leaves the hub.
        # Since Truck 2 leaves at 9:05 instead of 8 am, I need status checks to compare against the truck's departure times.
        self.departure_time = None
        self.delivery_time = None

    def __str__(self):
        return f"Package {self.package_id}: {self.address}, {self.city} {self.zip_code} - Deadline: {self.deadline} - Truck: {self.truck_number}"

    # Part D: Supports the interface to show correct package info at any time.
    def get_address(self, query_time):
        # Package 9 has a wrong address until 10:20 am.
        if self.package_id == 9 and query_time < "10:20":
            return self.wrong_address
        return self.address
    # Adding this to also show the wrong zip code for package 9 when running through the interactive menu
    def get_zip_code(self, query_time):
        if self.package_id == 9 and query_time < "10:20":
            return self.wrong_zip_code
        return self.zip_code

    # Part D: Supports the interface to show devliery status at any time.
    def get_status(self, query_time):
        if self.package_id in [6, 25, 28, 32] and query_time < "09:05":
            # Includes the DELAYED status for packages 6, 25, 28, 32 since they won't arrive at the hub until 9:05 am
            return "DELAYED"
        # Commenting this out because it only checks if time is before 8 am and so if the truck does not leave until 9:05 then the status will incorrectly say EN ROUTE when it is really at the HUB
        # elif query_time < "08:00":
        #    return "AT THE HUB"
        # Adding a check that query_time < self.departure_time to show that a package on Truck 2 shows AT THE HUB all the way up until 9:05 not just 8
        elif self.departure_time is None or query_time < self.departure_time:
            return "AT THE HUB"
        elif self.delivery_time is None or query_time < self.delivery_time:
            return "EN ROUTE"
        else:
            return f"DELIVERED at {self.delivery_time}"