# Student ID: 002913438

# Part A: Hash Table
class HashTable:
    def __init__(self, initial_capacity=40):
        # Making a list of empty lists so each bucket can handle collisions.
        self.table = []
        for i in range(initial_capacity):
            self.table.append([])

    # Part A: Hash function to figure which bucket a package belongs to.
    def hash_function(self, package_id):
        return package_id % len(self.table)

    # Part A: Insertion function takes a package ID and it's data and hashes the ID to find the correct bucket.
    def insert(self, package_id, package_data):
        bucket_index = self.hash_function(package_id)
        bucket = self.table[bucket_index]
        bucket.append((package_id, package_data))

    # Part B: Look up function to search a bucket when it holds more than one package.
    # Need to be able to search the bucket for the right ID.
    def lookup(self, package_id):
        bucket_index = self.hash_function(package_id)
        bucket = self.table[bucket_index]
        for stored_id, package_data in bucket:
            if stored_id == package_id:
                return package_data
        # If the whole bucket list doesn't have the package ID then none will be returned to show that it's not found.
        return None



